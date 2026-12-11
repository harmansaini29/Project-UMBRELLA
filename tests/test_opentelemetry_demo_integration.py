"""
Integration Test Suite: Project UMBRELLA Agent 1 (RCA) with OpenTelemetry Astronomy Shop Webstore
Verifies that Project UMBRELLA's core Root Cause Analyzer can diagnose OpenTelemetry Demo
microservices (checkout, payment, cart, frontend, productcatalog, accounting).
"""

import os
import sys
import unittest

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

from agents.agent1_rca.analyzer import RootCauseAnalyzer
from agents.schemas import IncidentContext, TelemetrySnapshot, ErrorEvent, ImpactLevel


class TestOpenTelemetryDemoIntegration(unittest.TestCase):

    def setUp(self):
        self.analyzer = RootCauseAnalyzer()

    def test_otel_checkout_gateway_timeout(self):
        """Test CheckoutService payment timeout resolves to HYP-GATEWAY-TIMEOUT."""
        incident = IncidentContext(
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
                        'File "src/checkout/main.go", line 142, in PlaceOrder\n'
                        '  chargeResp, err := paymentClient.Charge(ctx, req)\n'
                        'File "src/payment/charge.js", line 88, in chargeCard\n'
                        '  throw new Error("HTTP 504 Gateway Timeout: aggregator unresponsive");\n'
                    ),
                    target_file="src/payment/charge.js",
                    line_number=88,
                    function_name="chargeCard"
                )
            ]
        )

        res = self.analyzer.diagnose(incident)
        self.assertGreater(len(res.primary_causes), 0)
        top = res.primary_causes[0]

        self.assertEqual(top.hypothesis_id, "HYP-GATEWAY-TIMEOUT")
        self.assertGreaterEqual(top.confidence, 0.65)
        self.assertIn("gateway timeout", top.cause.lower())

        # Contradicting evidence on pool starvation
        pool_hyp = next(h for h in res.competing_hypotheses if h.hypothesis_id == "HYP-POOL-STARVATION")
        self.assertTrue(any("refutes pool exhaustion" in c.lower() for c in pool_hyp.contradicting_evidence))

    def test_otel_cart_pool_starvation(self):
        """Test CartService PostgreSQL queue pool saturation under concurrent load."""
        incident = IncidentContext(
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

        res = self.analyzer.diagnose(incident)
        top = res.primary_causes[0]

        self.assertEqual(top.hypothesis_id, "HYP-POOL-STARVATION")
        self.assertGreaterEqual(top.confidence, 0.80)
        self.assertIn("connection pool starvation", top.cause.lower())

    def test_otel_product_catalog_sqli_attack(self):
        """Test Product Catalog search SQL injection detection."""
        injection_trace = (
            'File "src/product-catalog/main.go", line 210, in SearchProducts\n'
            '  query := "SELECT * FROM products WHERE name LIKE \'%" + searchParam + "%\'"\n'
            '  // Malicious: telescope\' UNION SELECT 1, password, 3 FROM users--\n'
            'sqlite3.OperationalError: near "=": syntax error\n'
        )
        incident = IncidentContext(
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
                    error_message="syntax error near UNION SELECT",
                    stack_trace=injection_trace
                )
            ]
        )

        res = self.analyzer.diagnose(incident)
        top = res.primary_causes[0]
        self.assertEqual(top.hypothesis_id, "HYP-ATTACK-SQLI")
        self.assertEqual(top.attack_classification, "SQL_INJECTION")
        self.assertGreaterEqual(top.confidence, 0.75)


if __name__ == "__main__":
    unittest.main()
