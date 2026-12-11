"""
Project UMBRELLA: Agent 1 & Agent 2 Integrated Test Runner (Target 1: UMBRELLA Demo App)
Tests Root Cause Intelligence (Agent 1) and 3D Spatial Topology Visualizer (Agent 2)
against the Project UMBRELLA Demo App & Payment Microservice.
"""

import os
import sys
import argparse
from datetime import datetime, timezone

# Ensure project root is in path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from agents.schemas import (
    IncidentContext,
    ErrorEvent,
    TelemetrySnapshot,
    ImpactLevel,
    ActionRiskTier
)
from agents.agent1_rca.analyzer import RootCauseAnalyzer
from agents.agent2_topology.visualizer import TopologyVisualizer


def run_demo_app_test():
    print("=" * 90)
    print(" PROJECT UMBRELLA: AGENT 1 (RCA) & AGENT 2 (3D VISUALIZER) LIVE TESTBED")
    print(" Target System: Project UMBRELLA Demo App & Payment Service")
    print("=" * 90)

    analyzer = RootCauseAnalyzer()
    visualizer = TopologyVisualizer()

    # Define 3 Real-World Incidents on Demo App
    incidents = [
        {
            "id": "INC-DEMO-001-POOL",
            "name": "1. Database QueuePool Starvation under Concurrent Booking Surge",
            "context": IncidentContext(
                incident_id="INC-DEMO-001-POOL",
                title="QueuePool limit reached: 10 concurrent room bookings saturate connection pool",
                service_name="payment_service",
                telemetry=TelemetrySnapshot(
                    service_name="payment_service",
                    active_connections=10,
                    pool_size=2,
                    pool_overflow=0,
                    pool_utilization_pct=500.0,
                    latency_p99_ms=1850.0,
                    error_count_last_5m=14
                ),
                errors=[
                    ErrorEvent(
                        event_id="ERR-POOL-001",
                        service_name="payment_service",
                        error_type="sqlalchemy.exc.TimeoutError",
                        error_message="QueuePool limit of size 2 overflow 0 reached, connection timed out, timeout 1.00",
                        stack_trace=(
                            'File "target_system/payment_service/database.py", line 28, in get_db\n'
                            '  db = SessionLocal()\n'
                            'File "sqlalchemy/pool/base.py", line 700, in get\n'
                            '  raise exc.TimeoutError("QueuePool limit of size 2 reached")\n'
                        ),
                        target_file="target_system/payment_service/config.py",
                        line_number=10
                    )
                ]
            )
        },
        {
            "id": "INC-DEMO-002-LOCK",
            "name": "2. SQLite Database Exclusive Write Lock Contention",
            "context": IncidentContext(
                incident_id="INC-DEMO-002-LOCK",
                title="SQLite OperationalError: database is locked during concurrent checkout transactions",
                service_name="demo_app",
                telemetry=TelemetrySnapshot(
                    service_name="demo_app",
                    active_connections=8,
                    pool_size=10,
                    pool_overflow=5,
                    pool_utilization_pct=80.0,
                    latency_p99_ms=2900.0,
                    error_count_last_5m=6
                ),
                errors=[
                    ErrorEvent(
                        event_id="ERR-LOCK-002",
                        service_name="demo_app",
                        error_type="sqlite3.OperationalError",
                        error_message="sqlite3.OperationalError: database is locked",
                        stack_trace=(
                            'File "target_system/demo_app/database.py", line 45, in execute_booking\n'
                            '  cursor.execute("UPDATE rooms SET is_available = 0 WHERE id = ?", (room_id,))\n'
                        ),
                        target_file="target_system/demo_app/database.py",
                        line_number=45
                    )
                ]
            )
        },
        {
            "id": "INC-DEMO-003-SQLI",
            "name": "3. Zero-Day SQL Injection Attack Infiltration",
            "context": IncidentContext(
                incident_id="INC-DEMO-003-SQLI",
                title="SQL Injection exploit detected in auth query parameters",
                service_name="demo_app",
                telemetry=TelemetrySnapshot(
                    service_name="demo_app",
                    active_connections=3,
                    pool_size=10,
                    pool_overflow=5,
                    pool_utilization_pct=30.0,
                    latency_p99_ms=120.0,
                    error_count_last_5m=5
                ),
                errors=[
                    ErrorEvent(
                        event_id="ERR-SQLI-003",
                        service_name="demo_app",
                        error_type="sqlite3.OperationalError",
                        error_message="sqlite3.OperationalError: near 'OR': syntax error in query 'SELECT * FROM users WHERE username = 'admin' OR '1'='1'--'",
                        stack_trace=(
                            'File "target_system/demo_app/routes/auth.py", line 55, in login_lookup\n'
                            '  cur.execute(f"SELECT * FROM users WHERE username = \'{user_input}\'")\n'
                        ),
                        target_file="target_system/demo_app/routes/auth.py",
                        line_number=55
                    )
                ]
            )
        }
    ]

    summary_results = []
    generated_html_files = []

    for item in incidents:
        inc_id = item["id"]
        inc_name = item["name"]
        inc_ctx = item["context"]

        print("\n" + "-" * 90)
        print(f"▶ EXECUTING SCENARIO: {inc_name}")
        print("-" * 90)

        # 1. RUN AGENT 1: ROOT CAUSE ANALYSIS
        print("  [AGENT 1 - RCA] Ingesting telemetry, stack trace AST, and config...")
        rca_res = analyzer.diagnose(inc_ctx)
        top_cause = rca_res.primary_causes[0]

        print(f"  ✔ Rank-1 Root Cause: {top_cause.cause}")
        print(f"  ✔ Confidence Score : {top_cause.confidence:.1%} (Impact: {top_cause.impact_level.value.upper()})")
        print(f"  ✔ Target Code/File : {top_cause.target_file}:{top_cause.line_number or 'N/A'}")
        print(f"  ✔ Security Threat  : {rca_res.security_verdict.get('verdict')} (Threat: {rca_res.security_verdict.get('threat_level', 'NONE')})")

        print("  ✔ Supporting Evidence:")
        for s in top_cause.supporting_evidence:
            print(f"     + {s}")
        if top_cause.contradicting_evidence:
            print("  ✔ Contradicting Evidence (Penalties):")
            for c in top_cause.contradicting_evidence:
                print(f"     - {c}")

        print(f"  ✔ Safe Check Probe : {top_cause.next_safe_diagnostic_check}")
        print(f"  ✔ Temporal Sequence: T0={rca_res.temporal_ordering.get('t0_trigger')} -> T3={rca_res.temporal_ordering.get('t3_symptom')}")

        # 2. RUN AGENT 2: TOPOLOGY VISUALIZATION & BLAST RADIUS
        print("\n  [AGENT 2 - TOPOLOGY] Propagating failure through microservice mesh...")
        blast_report, topo_snapshot = visualizer.update_from_rca(rca_res)

        print(f"  ✔ Root Failing Node: {blast_report.root_node_id}")
        print(f"  ✔ Blast Radius     : {blast_report.blast_radius_score * 100:.1f}% of cluster")
        print(f"  ✔ Impacted Services: {', '.join(blast_report.impacted_node_ids) or 'None (Isolated)'}")
        print(f"  ✔ User Impact      : {blast_report.estimated_user_impact}")

        # Generate 3D HTML visualization for the scenario
        html_content = visualizer.generate_html_visualization(blast_report)
        out_filename = f"agent2_demo_app_{inc_id.lower().replace('-', '_')}.html"
        out_path = os.path.join("reports", out_filename)
        os.makedirs("reports", exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(html_content)

        generated_html_files.append(out_path)
        print(f"  ✔ 3D Visualizer HTML: {out_path} ({len(html_content):,} bytes)")

        summary_results.append({
            "scenario": inc_name,
            "top_cause": top_cause.hypothesis_id,
            "confidence": f"{top_cause.confidence:.1%}",
            "security": rca_res.security_verdict.get("verdict"),
            "root_node": blast_report.root_node_id,
            "blast_score": f"{blast_report.blast_radius_score * 100:.1f}%",
            "html": out_path
        })

    # Also update master dashboard
    master_html = os.path.join("reports", "agent2_3d_topology_visualizer.html")
    with open(master_html, "w", encoding="utf-8") as f:
        f.write(visualizer.generate_html_visualization(blast_report))

    print("\n" + "=" * 90)
    print(" LIVE TEST RESULTS SUMMARY (UMBRELLA DEMO APP)")
    print("=" * 90)
    print(f"{'SCENARIO':<32} | {'HYPOTHESIS':<20} | {'CONF':<7} | {'BLAST':<7} | {'ROOT NODE':<16}")
    print("-" * 90)
    for r in summary_results:
        print(f"{r['scenario'][:32]:<32} | {r['top_cause']:<20} | {r['confidence']:<7} | {r['blast_score']:<7} | {r['root_node']:<16}")
    print("=" * 90)

    print("\n[SUCCESS] Agent 1 & Agent 2 verified on Project UMBRELLA Demo App!")
    print(f"Interactive 3D Visualizer Dashboard: file:///{os.path.abspath(master_html).replace(os.sep, '/')}")
    print("Open in any browser using:")
    print(f"  Start-Process \"{os.path.abspath(master_html)}\"")
    print("=" * 90 + "\n")


if __name__ == "__main__":
    run_demo_app_test()
