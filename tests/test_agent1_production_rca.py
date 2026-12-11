"""
Production-Grade Test Suite for Agent 1 (Root Cause & Diagnostic Analyzer)
Verifies:
1. Competing hypotheses generation and ranking (Top-1, Top-2, Top-3)
2. Dual-evidence: explicit supporting evidence and contradicting evidence penalties
3. Resolving the 'Timeout Trap' (generic timeout with low pool util is NOT pool starvation)
4. Security attack detection: DDoS traffic surge flood
5. Security attack detection: Credential stuffing / auth brute force
6. Security attack detection: SQL injection signature in call-chain
7. Temporal event sequencing and timeline reconstruction
8. Next safe diagnostic check recommendation
"""

import os
import unittest
from agents.schemas import (
    IncidentContext,
    ErrorEvent,
    TelemetrySnapshot,
    ImpactLevel,
    ActionRiskTier
)
from agents.agent1_rca.analyzer import RootCauseAnalyzer
from agents.agent1_rca.ast_inspector import ASTInspector


class TestAgent1ProductionRCA(unittest.TestCase):

    def setUp(self):
        self.analyzer = RootCauseAnalyzer()

    def test_competing_hypotheses_and_dual_evidence(self):
        """Test that Agent 1 generates ranked competing hypotheses with supporting & contradicting evidence."""
        incident = IncidentContext(
            incident_id="INC-COMPETE-001",
            title="Database concurrency failure under payment load",
            service_name="payment_service",
            telemetry=TelemetrySnapshot(
                service_name="payment_service",
                active_connections=10,
                pool_size=2,
                pool_overflow=0,
                pool_utilization_pct=500.0,
                latency_p99_ms=1450.0,
                error_count_last_5m=8
            ),
            errors=[
                ErrorEvent(
                    event_id="ERR-001",
                    service_name="payment_service",
                    error_type="sqlalchemy.exc.TimeoutError",
                    error_message="QueuePool limit of size 2 overflow 0 reached, connection timed out, timeout 1.00",
                    stack_trace=(
                        'File "target_system/demo_app/server.py", line 65, in book_room\n'
                        '  conn = db.connection()\n'
                        'File "sqlalchemy/pool/base.py", line 700, in get\n'
                        '  raise exc.TimeoutError("QueuePool limit reached")\n'
                    ),
                    target_file="target_system/demo_app/config.py",
                    line_number=12
                )
            ]
        )

        rca = self.analyzer.diagnose(incident)

        # 1. Primary cause assertions
        self.assertGreater(len(rca.primary_causes), 0)
        top_cause = rca.primary_causes[0]
        self.assertEqual(top_cause.hypothesis_rank, 1)
        self.assertEqual(top_cause.hypothesis_id, "HYP-POOL-STARVATION")
        self.assertIn("Database connection pool starvation", top_cause.cause)
        self.assertGreaterEqual(top_cause.confidence, 0.80)

        # 2. Competing hypotheses list
        self.assertGreaterEqual(len(rca.competing_hypotheses), 3)
        ranks = [h.hypothesis_rank for h in rca.competing_hypotheses]
        self.assertEqual(ranks, list(range(1, len(rca.competing_hypotheses) + 1)))

        # 3. Dual-evidence checks on top hypothesis
        self.assertGreater(len(top_cause.supporting_evidence), 0)
        self.assertTrue(any("QueuePool" in s for s in top_cause.supporting_evidence))
        self.assertTrue(any("pool saturation" in s.lower() for s in top_cause.supporting_evidence))

        # 4. Next safe diagnostic check is populated
        self.assertIsNotNone(top_cause.next_safe_diagnostic_check)
        self.assertIn("engine.pool", top_cause.next_safe_diagnostic_check)

    def test_timeout_trap_resolved_not_pool_starvation(self):
        """Test that a generic timeout with LOW pool utilization is NOT misclassified as pool starvation."""
        # Scenario: Outbound socket timeout to external payment gateway, pool utilization is only 10%
        incident = IncidentContext(
            incident_id="INC-TIMEOUT-TRAP",
            title="Gateway timeout calling external payment aggregator",
            service_name="payment_service",
            telemetry=TelemetrySnapshot(
                service_name="payment_service",
                active_connections=1,
                pool_size=10,
                pool_overflow=5,
                pool_utilization_pct=10.0,  # Pool is 90% FREE!
                latency_p99_ms=5200.0,
                error_count_last_5m=2
            ),
            errors=[
                ErrorEvent(
                    event_id="ERR-TIMEOUT-001",
                    service_name="payment_service",
                    error_type="HTTPException",
                    error_message="504 Gateway Timeout: upstream payment aggregator unresponsive",
                    stack_trace=(
                        'File "target_system/payment_service/gateway_client.py", line 42, in process_charge\n'
                        '  res = httpx.post("https://gateway.internal/charge", timeout=5.0)\n'
                    )
                )
            ]
        )

        rca = self.analyzer.diagnose(incident)
        top_cause = rca.primary_causes[0]

        # Must NOT be pool starvation!
        self.assertNotEqual(top_cause.hypothesis_id, "HYP-POOL-STARVATION")
        self.assertEqual(top_cause.hypothesis_id, "HYP-GATEWAY-TIMEOUT")
        self.assertIn("gateway timeout", top_cause.cause.lower())

        # Check that pool starvation received contradicting evidence penalty
        pool_hyp = next(h for h in rca.competing_hypotheses if h.hypothesis_id == "HYP-POOL-STARVATION")
        self.assertGreater(len(pool_hyp.contradicting_evidence), 0)
        self.assertTrue(any("refutes pool exhaustion" in c.lower() for c in pool_hyp.contradicting_evidence))
        self.assertLess(pool_hyp.confidence, 0.40)

    def test_security_attack_ddos_concurrency_surge(self):
        """Test detection of high-concurrency traffic surge exceeding baseline SLA."""
        incident = IncidentContext(
            incident_id="INC-ATTACK-001",
            title="Massive concurrency burst on booking endpoint",
            service_name="demo_booking_service",
            telemetry=TelemetrySnapshot(
                service_name="demo_booking_service",
                active_connections=50,
                pool_size=5,
                pool_utilization_pct=1000.0,
                error_count_last_5m=25
            ),
            errors=[
                ErrorEvent(
                    event_id="ERR-SURGE-001",
                    service_name="demo_booking_service",
                    error_type="TimeoutError",
                    error_message="QueuePool limit reached under sudden connection flood",
                    stack_trace='File "server.py", line 40, in handle_request\n  db.connect()'
                )
            ]
        )

        rca = self.analyzer.diagnose(incident)
        self.assertIn("verdict", rca.security_verdict)
        # Should flag security attack / traffic surge
        self.assertEqual(rca.security_verdict["verdict"], "SECURITY_ATTACK_DETECTED")
        self.assertIn("TRAFFIC_SURGE_FLOOD", rca.security_verdict["attack_types"])

    def test_security_attack_credential_brute_force(self):
        """Test detection of credential stuffing / repeated auth rejections."""
        incident = IncidentContext(
            incident_id="INC-AUTH-ATTACK",
            title="Spike in 401 Unauthorized errors",
            service_name="auth_service",
            telemetry=TelemetrySnapshot(
                service_name="auth_service",
                active_connections=2,
                pool_size=10,
                pool_utilization_pct=20.0,
                error_count_last_5m=15  # Rapid repeated auth failures
            ),
            errors=[
                ErrorEvent(
                    event_id=f"ERR-401-{i}",
                    service_name="auth_service",
                    error_type="HTTPException",
                    error_message="401 Unauthorized: Invalid bearer token signature",
                    stack_trace='File "auth.py", line 55, in verify_jwt\n  raise HTTPException(401)'
                )
                for i in range(5)
            ]
        )

        rca = self.analyzer.diagnose(incident)
        self.assertEqual(rca.security_verdict["verdict"], "SECURITY_ATTACK_DETECTED")
        self.assertIn("CREDENTIAL_BRUTE_FORCE", rca.security_verdict["attack_types"])

    def test_sql_injection_signature_detection(self):
        """Test AST Inspector and RCA detecting SQL injection patterns in traceback code context."""
        injection_trace = (
            'File "target_system/demo_app/database.py", line 55, in raw_query\n'
            '  query = "SELECT * FROM users WHERE id = " + user_input\n'
            '  cursor.execute("SELECT * FROM users WHERE id = \'1\' OR \'1\'=\'1\' --")\n'
            'sqlite3.OperationalError: near "=": syntax error\n'
        )

        frames = ASTInspector.parse_stack_trace(injection_trace)
        analysis = ASTInspector.inspect_call_chain(frames)

        self.assertTrue(analysis.has_sql_signature)
        self.assertGreater(len(analysis.suspicious_injection_patterns), 0)
        self.assertTrue(any("Boolean tautology" in s or "comment" in s for s in analysis.suspicious_injection_patterns))

        incident = IncidentContext(
            incident_id="INC-SQLI-001",
            title="SQL syntax crash in user query",
            service_name="demo_booking_service",
            errors=[
                ErrorEvent(
                    event_id="ERR-SQLI",
                    service_name="demo_booking_service",
                    error_type="OperationalError",
                    error_message="syntax error near =",
                    stack_trace=injection_trace
                )
            ]
        )

        rca = self.analyzer.diagnose(incident)
        # Verify SQL injection hypothesis is evaluated
        sqli_hyp = next((h for h in rca.competing_hypotheses if h.hypothesis_id == "HYP-ATTACK-SQLI"), None)
        self.assertIsNotNone(sqli_hyp)
        self.assertEqual(sqli_hyp.attack_classification, "SQL_INJECTION")
        self.assertEqual(sqli_hyp.impact_level, ImpactLevel.CRITICAL)

    def test_temporal_ordering_analysis(self):
        """Test that temporal ordering reconstructs chronological event progression."""
        incident = IncidentContext(
            incident_id="INC-TIME-001",
            title="Database lock timeout",
            service_name="payment_service",
            telemetry=TelemetrySnapshot(
                service_name="payment_service",
                active_connections=8,
                pool_size=10,
                pool_utilization_pct=80.0
            ),
            errors=[
                ErrorEvent(
                    event_id="E-1",
                    service_name="payment_service",
                    error_type="sqlite3.OperationalError",
                    error_message="database is locked"
                )
            ]
        )

        rca = self.analyzer.diagnose(incident)
        self.assertIn("t0_trigger", rca.temporal_ordering)
        self.assertIn("t1_saturation", rca.temporal_ordering)
        self.assertIn("t2_bottleneck", rca.temporal_ordering)
        self.assertIn("t3_symptom", rca.temporal_ordering)
        self.assertIn("t4_observation", rca.temporal_ordering)


if __name__ == "__main__":
    unittest.main()
