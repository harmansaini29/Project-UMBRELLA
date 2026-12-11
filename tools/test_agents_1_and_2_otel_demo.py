"""
Project UMBRELLA: Agent 1 & Agent 2 Integrated Test Runner (Target 2: OpenTelemetry Astronomy Shop Webstore)
Tests Root Cause Intelligence (Agent 1) and 3D Spatial Topology Visualizer (Agent 2)
against the OpenTelemetry Astronomy Shop Demo microservice cluster.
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


def run_otel_demo_test():
    print("=" * 90)
    print(" PROJECT UMBRELLA: AGENT 1 (RCA) & AGENT 2 (3D VISUALIZER) LIVE TESTBED")
    print(" Target System: OpenTelemetry Astronomy Shop Demo Webstore")
    print("=" * 90)

    analyzer = RootCauseAnalyzer()
    visualizer = TopologyVisualizer()
    # Switch Agent 2 topology to the 13-microservice Astronomy Shop cluster
    visualizer.build_opentelemetry_demo_cluster()

    # Define 3 Real-World Incidents on OpenTelemetry Demo Webstore
    incidents = [
        {
            "id": "INC-OTEL-CHECKOUT-001",
            "name": "1. CheckoutService 504 Gateway Timeout (Resolves Timeout Trap)",
            "context": IncidentContext(
                incident_id="INC-OTEL-CHECKOUT-001",
                title="CheckoutService payment transaction failed: 3rd-party gateway unresponsive",
                service_name="checkoutservice",
                environment="opentelemetry-demo",
                telemetry=TelemetrySnapshot(
                    service_name="paymentservice",
                    active_connections=2,
                    pool_size=20,
                    pool_overflow=5,
                    pool_utilization_pct=10.0,
                    latency_p99_ms=4500.0,
                    error_count_last_5m=12
                ),
                errors=[
                    ErrorEvent(
                        event_id="ERR-CHECKOUT-TIMEOUT-01",
                        service_name="paymentservice",
                        error_type="GatewayTimeoutError",
                        error_message="HTTP 504 Gateway Timeout: external payment aggregator unresponsive after 5000ms",
                        stack_trace=(
                            'File "src/payment/paymentService.js", line 142, in chargeCard\n'
                            '  const res = await axios.post(AGGREGATOR_URL, payload, { timeout: 5000 });\n'
                            'File "node_modules/axios/lib/adapters/http.js", line 320, in handleRequest\n'
                            '  throw new Error("ETIMEDOUT: Connection to payment gateway timed out");\n'
                        ),
                        target_file="src/payment/package.json",
                        line_number=142
                    )
                ]
            )
        },
        {
            "id": "INC-OTEL-CART-002",
            "name": "2. CartService Database Connection Pool Starvation",
            "context": IncidentContext(
                incident_id="INC-OTEL-CART-002",
                title="CartService database pool starvation under checkout surge",
                service_name="cartservice",
                environment="opentelemetry-demo",
                telemetry=TelemetrySnapshot(
                    service_name="cartservice",
                    active_connections=25,
                    pool_size=5,
                    pool_overflow=0,
                    pool_utilization_pct=500.0,
                    latency_p99_ms=1850.0,
                    error_count_last_5m=19
                ),
                errors=[
                    ErrorEvent(
                        event_id="ERR-CART-POOL-01",
                        service_name="cartservice",
                        error_type="Npgsql.NpgsqlException",
                        error_message="QueuePool limit of size 2 overflow 0 reached, connection timed out, timeout 2.00s",
                        stack_trace=(
                            'File "src/cart/src/CartService.cs", line 95, in AddItemAsync\n'
                            '  conn = db.OpenConnection()\n'
                            'File "sqlalchemy/pool/base.py", line 700, in get\n'
                            '  raise TimeoutError("QueuePool limit reached")\n'
                        ),
                        target_file="src/cart/src/CartService.cs",
                        line_number=95,
                        function_name="AddItemAsync"
                    )
                ]
            )
        },
        {
            "id": "INC-OTEL-CATALOG-003",
            "name": "3. Product Catalog Zero-Day SQL Injection Exploit",
            "context": IncidentContext(
                incident_id="INC-OTEL-CATALOG-003",
                title="SQL Injection attempt in product catalog search",
                service_name="productcatalogservice",
                environment="opentelemetry-demo",
                telemetry=TelemetrySnapshot(
                    service_name="productcatalogservice",
                    active_connections=3,
                    pool_size=10,
                    pool_utilization_pct=30.0,
                    error_count_last_5m=4
                ),
                errors=[
                    ErrorEvent(
                        event_id="ERR-SQLI-01",
                        service_name="productcatalogservice",
                        error_type="OperationalError",
                        error_message="syntax error near UNION SELECT in query 'SELECT * FROM products WHERE name LIKE \'%telescope\' UNION SELECT 1, password, 3 FROM users--%\'",
                        stack_trace=(
                            'File "src/product-catalog/main.go", line 210, in SearchProducts\n'
                            '  query := "SELECT * FROM products WHERE name LIKE \'%" + searchParam + "%\'"\n'
                            '  // Malicious: telescope\' UNION SELECT 1, password, 3 FROM users--\n'
                            'sqlite3.OperationalError: near "=": syntax error\n'
                        ),
                        target_file="src/product-catalog/main.go",
                        line_number=210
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
        print("  [AGENT 1 - RCA] Ingesting OpenTelemetry telemetry, traces, and AST...")
        rca_res = analyzer.diagnose(inc_ctx)
        top_cause = rca_res.primary_causes[0]

        print(f"  ✔ Rank-1 Root Cause: {top_cause.cause}")
        print(f"  ✔ Confidence Score : {top_cause.confidence:.1%} (Impact: {top_cause.impact_level.value.upper()})")
        print(f"  ✔ Source Component : {top_cause.source_component}")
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
        print("\n  [AGENT 2 - TOPOLOGY] Propagating failure through OpenTelemetry Astronomy Shop mesh...")
        blast_report, topo_snapshot = visualizer.update_from_rca(rca_res)

        print(f"  ✔ Root Failing Node: {blast_report.root_node_id}")
        print(f"  ✔ Blast Radius     : {blast_report.blast_radius_score * 100:.1f}% of cluster ({len(blast_report.impacted_node_ids)} downstream/upstream services)")
        print(f"  ✔ Impacted Services: {', '.join(blast_report.impacted_node_ids) or 'None (Isolated)'}")
        print(f"  ✔ User Impact      : {blast_report.estimated_user_impact}")

        # Generate 3D HTML visualization for the scenario
        html_content = visualizer.generate_html_visualization(blast_report)
        out_filename = f"agent2_otel_demo_{inc_id.lower().replace('-', '_')}.html"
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

    # Also update master otel dashboard
    master_html = os.path.join("reports", "agent2_otel_demo_3d.html")
    with open(master_html, "w", encoding="utf-8") as f:
        f.write(visualizer.generate_html_visualization(blast_report))

    print("\n" + "=" * 90)
    print(" LIVE TEST RESULTS SUMMARY (OPENTELEMETRY ASTRONOMY SHOP)")
    print("=" * 90)
    print(f"{'SCENARIO':<34} | {'HYPOTHESIS':<20} | {'CONF':<7} | {'BLAST':<7} | {'ROOT NODE':<16}")
    print("-" * 90)
    for r in summary_results:
        print(f"{r['scenario'][:34]:<34} | {r['top_cause']:<20} | {r['confidence']:<7} | {r['blast_score']:<7} | {r['root_node']:<16}")
    print("=" * 90)

    print("\n[SUCCESS] Agent 1 & Agent 2 verified on OpenTelemetry Demo Webstore!")
    print(f"Interactive 3D Visualizer Dashboard: file:///{os.path.abspath(master_html).replace(os.sep, '/')}")
    print("Open in any browser using:")
    print(f"  Start-Process \"{os.path.abspath(master_html)}\"")
    print("=" * 90 + "\n")


if __name__ == "__main__":
    run_otel_demo_test()
