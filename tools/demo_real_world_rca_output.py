"""
Project UMBRELLA: Real-World Agent 1 Production RCA Demonstration & Output Review
Evaluates Agent 1 across 4 complex real-world incident archetypes:
1. The "Timeout Trap" (Ambiguous HTTP 504 with low connection pool utilization)
2. High-Concurrency Database QueuePool Starvation
3. Malicious SQL Injection Attack Infiltration
4. High-Frequency Credential Brute Force & DDoS Surge
"""

import json
import os
import sys
from datetime import datetime, timezone

# Ensure workspace root in path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from agents.schemas import IncidentContext, ErrorEvent, TelemetrySnapshot
from agents.agent1_rca.analyzer import RootCauseAnalyzer


def run_real_world_rca_showcase():
    analyzer = RootCauseAnalyzer()
    print("=" * 80)
    print("PROJECT UMBRELLA: AGENT 1 ROOT CAUSE INTELLIGENCE (PRODUCTION-GRADE ENGINE)")
    print("=" * 80)

    scenarios = [
        {
            "id": "SCENARIO-1-TIMEOUT-TRAP",
            "name": "Scenario 1: The 'Timeout Trap' (504 Gateway Hang vs Pool Exhaustion)",
            "context": IncidentContext(
                incident_id="INC-TIMEOUT-TRAP",
                title="HTTP 504 Gateway Timeout during checkout with 12% pool usage",
                service_name="payment_service",
                telemetry=TelemetrySnapshot(
                    service_name="payment_service",
                    active_connections=1,
                    pool_size=10,
                    pool_overflow=5,
                    pool_utilization_pct=10.0,
                    latency_p99_ms=5800.0,
                    error_count_last_5m=8
                ),
                errors=[
                    ErrorEvent(
                        event_id="ERR-GW-504",
                        service_name="payment_service",
                        error_type="HTTPException",
                        error_message="504 Gateway Timeout: Upstream Razorpay/Stripe aggregator socket hang after 5000ms",
                        stack_trace=(
                            'File "target_system/payment_service/gateway_client.py", line 42, in process_charge\n'
                            '  resp = requests.post(AGGREGATOR_URL, timeout=5.0)\n'
                            'File "urllib3/connectionpool.py", line 450, in urlopen\n'
                            '  raise ReadTimeoutError("Socket read timed out")\n'
                        )
                    )
                ]
            )
        },
        {
            "id": "SCENARIO-2-POOL-STARVATION",
            "name": "Scenario 2: Database QueuePool Starvation under Concurrent Surge",
            "context": IncidentContext(
                incident_id="INC-POOL-STARVATION",
                title="QueuePool limit exhausted under concurrent room reservations",
                service_name="payment_service",
                telemetry=TelemetrySnapshot(
                    service_name="payment_service",
                    active_connections=10,
                    pool_size=2,
                    pool_overflow=0,
                    pool_utilization_pct=500.0,
                    latency_p99_ms=1850.0,
                    error_count_last_5m=12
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
            "id": "SCENARIO-3-SQLI-ATTACK",
            "name": "Scenario 3: Zero-Day SQL Injection Attack Signature Infiltration",
            "context": IncidentContext(
                incident_id="INC-SEC-SQLI",
                title="Database operational error during tenant lookups with tautology payload",
                service_name="demo_app",
                telemetry=TelemetrySnapshot(
                    service_name="demo_app",
                    active_connections=3,
                    pool_size=10,
                    pool_overflow=5,
                    pool_utilization_pct=30.0,
                    latency_p99_ms=120.0,
                    error_count_last_5m=4
                ),
                errors=[
                    ErrorEvent(
                        event_id="ERR-SQLI-001",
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
        },
        {
            "id": "SCENARIO-4-CREDENTIAL-BRUTE-FORCE",
            "name": "Scenario 4: High-Frequency Credential Stuffing & Distributed Attack Surge",
            "context": IncidentContext(
                incident_id="INC-SEC-BRUTE-FORCE",
                title="Cascading 401 Unauthorized exceptions across authentication gateway",
                service_name="demo_app",
                telemetry=TelemetrySnapshot(
                    service_name="demo_app",
                    active_connections=18,
                    pool_size=10,
                    pool_overflow=5,
                    pool_utilization_pct=180.0,
                    latency_p99_ms=450.0,
                    error_count_last_5m=35
                ),
                errors=[
                    ErrorEvent(
                        event_id="ERR-AUTH-STUFF-001",
                        service_name="demo_app",
                        error_type="HTTPException",
                        error_message="HTTPException: 401 Unauthorized - Invalid bearer credentials / signature mismatch",
                        stack_trace=(
                            'File "target_system/demo_app/middleware/auth.py", line 32, in verify_token\n'
                            '  raise HTTPException(status_code=401, detail="Unauthorized")\n'
                        ),
                        target_file="target_system/demo_app/middleware/auth.py",
                        line_number=32
                    )
                ]
            )
        }
    ]

    all_results = []

    for item in scenarios:
        sc_id = item["id"]
        sc_name = item["name"]
        inc = item["context"]

        print(f"\n>>> EVALUATING: {sc_name}")
        rca = analyzer.diagnose(inc)

        primary = rca.primary_causes[0]
        print(f"  [Top-1 Diagnosis]: {primary.cause}")
        print(f"  [Confidence Score]: {primary.confidence:.1%} (Impact: {primary.impact_level.value.upper()})")
        print(f"  [Security Verdict]: {rca.security_verdict.get('verdict')} (Threat Level: {rca.security_verdict.get('threat_level', 'NONE')})")
        print(f"  [Supporting Evidence ({len(primary.supporting_evidence)})]:")
        for se in primary.supporting_evidence:
            print(f"     + {se}")
        print(f"  [Contradicting Evidence ({len(primary.contradicting_evidence)})]:")
        if primary.contradicting_evidence:
            for ce in primary.contradicting_evidence:
                print(f"     - {ce}")
        else:
            print("     (None - Hypothesis unchallenged)")

        print(f"  [Temporal Sequence]:")
        for step_k, step_v in rca.temporal_ordering.items():
            print(f"     * {step_k.upper()}: {step_v}")

        print(f"  [Next Safe Diagnostic Check]: {primary.next_safe_diagnostic_check}")
        print(f"  [Evaluated Competing Hypotheses]: {len(rca.competing_hypotheses)}")
        for r_rank, comp in enumerate(rca.competing_hypotheses[:3], 1):
            print(f"     Rank {r_rank}: {comp.hypothesis_id} | Net Conf: {comp.confidence:.1%} | Penalties: {comp.supporting_signals.get('contradicting_evidence_count', 0)}")

        all_results.append({
            "scenario_id": sc_id,
            "scenario_name": sc_name,
            "incident_id": inc.incident_id,
            "rca_result": json.loads(rca.model_dump_json())
        })

    # Save to reports directory
    os.makedirs("reports", exist_ok=True)
    out_path = os.path.join("reports", "agent1_production_rca_review.json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(all_results, f, indent=2)

    print("\n" + "=" * 80)
    print(f"[SUCCESS] Real-world diagnostic verification completed for {len(scenarios)} scenarios.")
    print(f"Output audit log saved to: {out_path}")
    print("=" * 80)


if __name__ == "__main__":
    run_real_world_rca_showcase()
