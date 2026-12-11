"""
Agent 1 Component: AST & Stack Trace Inspector
Extracts syntactic AST nodes, failing lines, and symbol scopes from runtime tracebacks.
"""

import ast
import os
import re
from typing import Dict, Any, Optional, List
from pydantic import BaseModel, Field


class StackFrameInfo(BaseModel):
    file_path: str
    line_number: int
    function_name: str
    code_context: Optional[str] = None
    frame_type: str = Field(default="unknown", description="'application', 'framework', or 'dependency'")


class CallChainAnalysis(BaseModel):
    total_frames: int = 0
    application_frames: List[StackFrameInfo] = Field(default_factory=list)
    top_application_frame: Optional[StackFrameInfo] = None
    deepest_failing_frame: Optional[StackFrameInfo] = None
    has_sql_signature: bool = False
    suspicious_injection_patterns: List[str] = Field(default_factory=list)


class ASTDiagnosis(BaseModel):
    has_source_code: bool = False
    file_path: Optional[str] = None
    line_number: Optional[int] = None
    enclosing_symbol: Optional[str] = None
    ast_node_type: Optional[str] = None
    extracted_parameters: Dict[str, Any] = Field(default_factory=dict)
    code_snippet: Optional[str] = None
    syntax_valid: bool = True
    call_chain: Optional[CallChainAnalysis] = None


class ASTInspector:
    """Inspects Python source code and tracebacks using Python AST."""

    @staticmethod
    def classify_frame_origin(file_path: str) -> str:
        """Classifies whether a stack frame originates from application code, framework, or dependency."""
        fp = file_path.replace("\\", "/").lower()
        if any(lib in fp for lib in ["site-packages", "dist-packages", "/lib/python", "/lib64/python"]):
            if any(fw in fp for fw in ["fastapi", "starlette", "uvicorn", "pydantic"]):
                return "framework"
            return "dependency"
        
        # Known third-party libraries and standard library modules
        dep_indicators = [
            "sqlalchemy", "fastapi", "starlette", "uvicorn", "pydantic",
            "urllib", "requests", "aiohttp", "httpx", "sqlite3", "psycopg",
            "asyncio", "threading", "socket", "logging"
        ]
        if any(fw in fp for fw in ["fastapi", "starlette", "uvicorn", "pydantic"]):
            return "framework"
        if any(dep in fp for dep in dep_indicators):
            return "dependency"

        if any(app in fp for app in ["target_system", "demo_app", "payment_service", "api/", "server.py", "database.py", "app.py", "models.py"]):
            return "application"
        return "application" if not any(sys_p in fp for sys_p in ["python3", "stdlib"]) else "dependency"

    @classmethod
    def parse_stack_trace(cls, traceback_str: str) -> List[StackFrameInfo]:
        """Parses a standard Python traceback into structured frames."""
        frames: List[StackFrameInfo] = []
        if not traceback_str:
            return frames

        # Regex for File "path", line X, in function
        pattern = re.compile(r'File "([^"]+)", line (\d+), in (\w+)')
        lines = traceback_str.splitlines()

        for i, line in enumerate(lines):
            match = pattern.search(line)
            if match:
                f_path, l_num, func = match.groups()
                ctx_lines = []
                j = i + 1
                while j < len(lines) and not pattern.search(lines[j]) and not lines[j].strip().startswith("File "):
                    line_str = lines[j].strip()
                    if line_str and not line_str.startswith("Traceback"):
                        ctx_lines.append(line_str)
                    j += 1
                code_ctx = "\n".join(ctx_lines) if ctx_lines else None
                frames.append(StackFrameInfo(
                    file_path=f_path,
                    line_number=int(l_num),
                    function_name=func,
                    code_context=code_ctx,
                    frame_type=cls.classify_frame_origin(f_path)
                ))

        return frames

    @classmethod
    def detect_sql_injection_signatures(cls, text: str) -> List[str]:
        """Scans code snippets, tracebacks, and query text for common SQL injection attack signatures."""
        if not text:
            return []
        patterns = [
            (r"(?i)(\bUNION\b\s+\bSELECT\b)", "UNION-based SQL Injection attempt"),
            (r"(?i)(\bOR\b\s+['\"]?1['\"]?\s*=\s*['\"]?1)", "Boolean tautology SQL Injection (' OR '1'='1)"),
            (r"(?i)(;\s*DROP\s+TABLE)", "Stacked query DROP TABLE Injection"),
            (r"(--.*$|/\*.*?\*/)", "SQL comment inline truncation injection"),
            (r"(?i)(\bEXEC\b\s*\(|\bXP_CMDSHELL\b)", "Command execution injection attempt")
        ]
        detected = []
        for pat, desc in patterns:
            if re.search(pat, text, re.MULTILINE):
                detected.append(desc)
        return detected

    @classmethod
    def inspect_call_chain(cls, frames: List[StackFrameInfo], raw_text: Optional[str] = None) -> CallChainAnalysis:
        """Analyzes an entire call chain from entry point down to deepest callee."""
        analysis = CallChainAnalysis(total_frames=len(frames))
        if not frames and not raw_text:
            return analysis

        app_frames = [f for f in frames if f.frame_type == "application"]
        analysis.application_frames = app_frames

        # Top application frame (entry point in application)
        if app_frames:
            analysis.top_application_frame = app_frames[0]
            analysis.deepest_failing_frame = app_frames[-1]
        elif frames:
            analysis.deepest_failing_frame = frames[-1]

        # Scan all frame contexts for SQL injection signatures or DB statements
        for f in frames:
            if f.code_context:
                ctx_lower = f.code_context.lower()
                if any(k in ctx_lower for k in ["select", "insert", "update", "delete", "execute", "session", "cursor"]):
                    analysis.has_sql_signature = True
                injections = cls.detect_sql_injection_signatures(f.code_context)
                analysis.suspicious_injection_patterns.extend(injections)

        if raw_text:
            raw_injections = cls.detect_sql_injection_signatures(raw_text)
            analysis.suspicious_injection_patterns.extend(raw_injections)

        analysis.suspicious_injection_patterns = list(set(analysis.suspicious_injection_patterns))
        return analysis

    @classmethod
    def inspect_file_at_line(cls, file_path: str, line_number: int) -> ASTDiagnosis:
        """Inspects source file at a given line number using AST parsing."""
        if not os.path.isabs(file_path):
            file_path = os.path.abspath(file_path)

        if not os.path.exists(file_path):
            return ASTDiagnosis(has_source_code=False, file_path=file_path, line_number=line_number)

        try:
            with open(file_path, "r", encoding="utf-8", errors="replace") as f:
                content = f.read()
                lines = content.splitlines()

            # AST parse
            tree = ast.parse(content, filename=file_path)

            # Find enclosing function/class
            enclosing = None
            node_type = None
            extracted_params: Dict[str, Any] = {}

            for node in ast.walk(tree):
                if hasattr(node, "lineno") and hasattr(node, "end_lineno"):
                    if node.lineno <= line_number <= (node.end_lineno or node.lineno):
                        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                            enclosing = f"def {node.name}()"
                        elif isinstance(node, ast.ClassDef):
                            enclosing = f"class {node.name}"
                        elif isinstance(node, ast.Assign):
                            node_type = "Assignment"
                            for target in node.targets:
                                if isinstance(target, ast.Name):
                                    val = cls._get_literal_value(node.value)
                                    extracted_params[target.id] = val
                        elif isinstance(node, ast.Call):
                            node_type = f"Call({getattr(node.func, 'id', getattr(node.func, 'attr', 'func'))})"
                            for kw in node.keywords:
                                extracted_params[kw.arg] = cls._get_literal_value(kw.value)

            # Extract window of code snippet (line - 3 to line + 3)
            start_idx = max(0, line_number - 4)
            end_idx = min(len(lines), line_number + 3)
            snippet = "\n".join(lines[start_idx:end_idx])

            return ASTDiagnosis(
                has_source_code=True,
                file_path=file_path,
                line_number=line_number,
                enclosing_symbol=enclosing or "module-level",
                ast_node_type=node_type or "Statement",
                extracted_parameters=extracted_params,
                code_snippet=snippet,
                syntax_valid=True
            )

        except SyntaxError:
            return ASTDiagnosis(
                has_source_code=True,
                file_path=file_path,
                line_number=line_number,
                syntax_valid=False
            )
        except Exception as err:
            return ASTDiagnosis(
                has_source_code=False,
                file_path=file_path,
                line_number=line_number,
                code_snippet=f"Inspection error: {err}"
            )

    @classmethod
    def _get_literal_value(cls, node: ast.AST) -> Any:
        """Safely extracts a literal scalar value from an AST node."""
        if isinstance(node, ast.Constant):
            return node.value
        elif isinstance(node, ast.Call):
            # Handle int(...), float(...), str(...)
            if isinstance(node.func, ast.Name) and node.func.id in ("int", "float", "str"):
                if node.args:
                    inner_val = cls._get_literal_value(node.args[0])
                    try:
                        if node.func.id == "int":
                            return int(inner_val)
                        elif node.func.id == "float":
                            return float(inner_val)
                        elif node.func.id == "str":
                            return str(inner_val)
                    except (ValueError, TypeError):
                        pass
            # Handle os.environ.get("VAR", "default_val")
            if isinstance(node.func, ast.Attribute) and node.func.attr == "get":
                if len(node.args) >= 2:
                    return cls._get_literal_value(node.args[1])
        elif isinstance(node, ast.Name):
            return node.id
        return "<expr>"
