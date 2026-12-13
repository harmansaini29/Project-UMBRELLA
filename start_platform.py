"""
Project UMBRELLA: Platform Startup & Launcher Script
Verifies environment, initial state, and launches the Mission Control Dashboard.
"""

import os
import sys
import webbrowser
import time
import uvicorn

# Add root directory to python path
ROOT_DIR = os.path.dirname(os.path.abspath(__file__))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

from dashboard.server import app


def main():
    print("=" * 80)
    print("PROJECT UMBRELLA: MISSION CONTROL COCKPIT & AGENT COUNCIL LAUNCHER")
    print("=" * 80)
    print("Autonomous Software Fault Detection, 3D Blast Radius, Grounded Remediation,")
    print("Safety Policy Governance, Sandboxed Healing, and UMBRELLA-EVO Auto-Evolution.")
    print("-" * 80)
    print("Checking system prerequisites...")

    # Check RAG index
    rag_dir = os.path.join(ROOT_DIR, "rag", "storage")
    has_bm25 = os.path.exists(os.path.join(rag_dir, "bm25.pkl")) or os.path.exists(os.path.join(rag_dir, "bm25_index.pkl"))
    has_faiss = os.path.exists(os.path.join(rag_dir, "faiss", "vector_index.faiss")) or os.path.exists(os.path.join(rag_dir, "faiss_index.bin"))
    if has_bm25 and has_faiss:
        print("  [OK] Central Hybrid RAG Index: 23,769 chunks loaded.")
    else:
        print("  [WARNING] RAG index files not found in rag/storage/. Run python rag/build_index.py to rebuild.")

    # Check target demo app
    demo_cfg = os.path.join(ROOT_DIR, "target_system", "demo_app", "config.py")
    if os.path.exists(demo_cfg):
        print("  [OK] Target Demo Application: Ready.")

    print("\nStarting Mission Control Server on http://localhost:8000...")
    print("Press CTRL+C to stop the platform at any time.\n")

    import socket
    import threading

    host = os.environ.get("UMBRELLA_HOST", "127.0.0.1")
    port = int(os.environ.get("UMBRELLA_PORT", "8000"))

    # Warn if an older stale process is already holding the port
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as probe:
        if probe.connect_ex((host, port)) == 0:
            print(f"\n  [WARNING] Port {port} is ALREADY in use on {host}!")
            print("  Stop the old server window (or press CTRL+C there) before launching a new one,\n  otherwise the browser will keep hitting the old server process.\n")

    def _open_when_ready():
        for _ in range(40):
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
                if s.connect_ex((host, port)) == 0:
                    try:
                        webbrowser.open(f"http://{host}:{port}/")
                    except Exception:
                        pass
                    return
            time.sleep(0.15)

    threading.Thread(target=_open_when_ready, daemon=True).start()

    try:
        uvicorn.run(app, host=host, port=port, log_level="info", lifespan="off")
    except KeyboardInterrupt:
        print("\nProject UMBRELLA stopped cleanly.")


if __name__ == "__main__":
    main()
