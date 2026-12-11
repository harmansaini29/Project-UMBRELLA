"""
Agent 2: 3D Spatial Topology Visualizer
Models microservice mesh, computes blast radius, and generates 3D spatial representations.
Features a production-grade 4K WebGL Three.js spatial engine with 5 multi-dimensional views.
"""

import os
import json
import math
from typing import Dict, List, Set, Optional, Tuple, Any
from agents.schemas import (
    TopologyNode,
    TopologyEdge,
    BlastRadiusReport,
    RCAResult,
    ImpactLevel
)
from agents.agent2_topology.html_template import render_3d_dashboard_html


class TopologyVisualizer:
    """
    Agent 2 in the UMBRELLA Council.
    Maintains a 3D topological model of all software services and resources,
    computes failure propagation paths, and renders interactive spatial graphs.
    """

    def __init__(self):
        self.nodes: Dict[str, TopologyNode] = {}
        self.edges: List[TopologyEdge] = []
        self._adjacency_out: Dict[str, List[str]] = {}
        self._adjacency_in: Dict[str, List[str]] = {}
        self.latest_blast_report: Optional[BlastRadiusReport] = None
        self.latest_rca: Optional[RCAResult] = None
        self._build_default_cluster()

    def _build_default_cluster(self):
        """Initializes baseline enterprise topology."""
        default_nodes = [
            TopologyNode(id="api_gateway", name="API Gateway / Ingress", kind="service", position_3d={"x": 0.0, "y": 110.0, "z": 0.0}),
            TopologyNode(id="auth_service", name="OAuth2 Auth Service", kind="service", position_3d={"x": -140.0, "y": 25.0, "z": -40.0}),
            TopologyNode(id="payment_service", name="Payment Microservice", kind="service", position_3d={"x": 120.0, "y": 25.0, "z": -40.0}),
            TopologyNode(id="payment_db", name="Payment SQLite/Postgres DB", kind="database", position_3d={"x": 160.0, "y": -120.0, "z": 40.0}),
            TopologyNode(id="audit_ledger", name="Audit Ledger Queue", kind="queue", position_3d={"x": 60.0, "y": -50.0, "z": 80.0}),
            TopologyNode(id="session_cache", name="Redis Session Cache", kind="cache", position_3d={"x": -160.0, "y": -50.0, "z": 40.0}),
            TopologyNode(id="notification_worker", name="Notification Worker", kind="service", position_3d={"x": -40.0, "y": 25.0, "z": 70.0})
        ]

        default_edges = [
            TopologyEdge(source="api_gateway", target="auth_service", latency_ms=12.4, traffic_rps=120.0),
            TopologyEdge(source="api_gateway", target="payment_service", latency_ms=18.6, traffic_rps=85.0),
            TopologyEdge(source="auth_service", target="session_cache", latency_ms=2.1, traffic_rps=150.0),
            TopologyEdge(source="payment_service", target="payment_db", latency_ms=45.2, traffic_rps=75.0),
            TopologyEdge(source="payment_service", target="audit_ledger", latency_ms=6.8, traffic_rps=75.0),
            TopologyEdge(source="audit_ledger", target="notification_worker", latency_ms=15.0, traffic_rps=40.0)
        ]

        for n in default_nodes:
            self.nodes[n.id] = n
            self._adjacency_out[n.id] = []
            self._adjacency_in[n.id] = []

        for e in default_edges:
            self.edges.append(e)
            self._adjacency_out[e.source].append(e.target)
            self._adjacency_in[e.target].append(e.source)

    def build_opentelemetry_demo_cluster(self):
        """Initializes the OpenTelemetry Astronomy Shop 13-microservice topology."""
        self.nodes.clear()
        self.edges.clear()
        self._adjacency_out.clear()
        self._adjacency_in.clear()

        otel_nodes = [
            TopologyNode(id="frontend", name="Astronomy Shop Frontend (Next.js)", kind="ingress", position_3d={"x": 0.0, "y": 110.0, "z": 0.0}),
            TopologyNode(id="checkoutservice", name="Checkout Service (Go)", kind="service", position_3d={"x": 100.0, "y": 25.0, "z": 0.0}),
            TopologyNode(id="paymentservice", name="Payment Service (Node.js)", kind="service", position_3d={"x": 160.0, "y": 25.0, "z": -60.0}),
            TopologyNode(id="cartservice", name="Cart Service (.NET)", kind="service", position_3d={"x": -100.0, "y": 25.0, "z": 40.0}),
            TopologyNode(id="productcatalogservice", name="Product Catalog (Go)", kind="service", position_3d={"x": -140.0, "y": 25.0, "z": -60.0}),
            TopologyNode(id="currencyservice", name="Currency Service (C++)", kind="service", position_3d={"x": 40.0, "y": 25.0, "z": -120.0}),
            TopologyNode(id="shippingservice", name="Shipping Service (Rust)", kind="service", position_3d={"x": 140.0, "y": 25.0, "z": 80.0}),
            TopologyNode(id="recommendationservice", name="Recommendation Service (Python)", kind="service", position_3d={"x": -60.0, "y": 25.0, "z": -120.0}),
            TopologyNode(id="emailservice", name="Email Service (Ruby)", kind="service", position_3d={"x": 60.0, "y": 25.0, "z": 120.0}),
            TopologyNode(id="accountingservice", name="Accounting Service (Python)", kind="service", position_3d={"x": 0.0, "y": 25.0, "z": 160.0}),
            TopologyNode(id="cart_db", name="Cart Redis Datastore", kind="database", position_3d={"x": -120.0, "y": -120.0, "z": 60.0}),
            TopologyNode(id="accounting_db", name="Accounting Ledger DB", kind="database", position_3d={"x": 40.0, "y": -120.0, "z": 160.0}),
            TopologyNode(id="kafka_queue", name="Kafka Orders Queue", kind="queue", position_3d={"x": 20.0, "y": -50.0, "z": 120.0})
        ]

        otel_edges = [
            TopologyEdge(source="frontend", target="checkoutservice", latency_ms=18.5, traffic_rps=140.0),
            TopologyEdge(source="frontend", target="cartservice", latency_ms=8.2, traffic_rps=220.0),
            TopologyEdge(source="frontend", target="productcatalogservice", latency_ms=12.0, traffic_rps=310.0),
            TopologyEdge(source="frontend", target="currencyservice", latency_ms=5.4, traffic_rps=190.0),
            TopologyEdge(source="frontend", target="recommendationservice", latency_ms=22.1, traffic_rps=110.0),
            TopologyEdge(source="checkoutservice", target="paymentservice", latency_ms=45.0, traffic_rps=95.0),
            TopologyEdge(source="checkoutservice", target="cartservice", latency_ms=7.8, traffic_rps=95.0),
            TopologyEdge(source="checkoutservice", target="currencyservice", latency_ms=4.9, traffic_rps=95.0),
            TopologyEdge(source="checkoutservice", target="shippingservice", latency_ms=16.3, traffic_rps=95.0),
            TopologyEdge(source="checkoutservice", target="emailservice", latency_ms=11.2, traffic_rps=95.0),
            TopologyEdge(source="checkoutservice", target="kafka_queue", latency_ms=6.1, traffic_rps=95.0),
            TopologyEdge(source="kafka_queue", target="accountingservice", latency_ms=14.0, traffic_rps=90.0),
            TopologyEdge(source="accountingservice", target="accounting_db", latency_ms=9.5, traffic_rps=90.0),
            TopologyEdge(source="cartservice", target="cart_db", latency_ms=3.2, traffic_rps=250.0)
        ]

        for n in otel_nodes:
            self.nodes[n.id] = n
            self._adjacency_out[n.id] = []
            self._adjacency_in[n.id] = []

        for e in otel_edges:
            self.edges.append(e)
            self._adjacency_out[e.source].append(e.target)
            self._adjacency_in[e.target].append(e.source)

    def register_node(self, node: TopologyNode):
        # Auto-assign 3D coordinates based on architecture tier if not set or at origin
        if not node.position_3d or (
            node.position_3d.get("x") == 0.0 and
            node.position_3d.get("y") == 0.0 and
            node.position_3d.get("z") == 0.0 and
            node.id != "api_gateway"
        ):
            layer_y = 25.0
            if node.kind in ("gateway", "ingress"):
                layer_y = 110.0
            elif node.kind in ("database", "datastore"):
                layer_y = -120.0
            elif node.kind in ("queue", "cache"):
                layer_y = -50.0

            idx = len(self.nodes)
            angle = idx * 1.35
            radius = 130.0 if layer_y == 25.0 else 160.0
            node.position_3d = {
                "x": round(math.cos(angle) * radius, 1),
                "y": layer_y,
                "z": round(math.sin(angle) * radius, 1)
            }

        self.nodes[node.id] = node
        if node.id not in self._adjacency_out:
            self._adjacency_out[node.id] = []
        if node.id not in self._adjacency_in:
            self._adjacency_in[node.id] = []

    def register_edge(self, edge: TopologyEdge):
        self.edges.append(edge)
        if edge.source not in self._adjacency_out:
            self._adjacency_out[edge.source] = []
        if edge.target not in self._adjacency_in:
            self._adjacency_in[edge.target] = []
        self._adjacency_out[edge.source].append(edge.target)
        self._adjacency_in[edge.target].append(edge.source)

    def compute_blast_radius(self, root_node_id: str, incident_id: str) -> BlastRadiusReport:
        """
        Calculates failure propagation and affected nodes using BFS traversal.
        """
        # Match node name or id
        resolved_id = None
        for n_id in self.nodes:
            if n_id in root_node_id or root_node_id in n_id:
                resolved_id = n_id
                break

        if not resolved_id:
            resolved_id = root_node_id
            # Add synthetic node if missing
            self.register_node(TopologyNode(id=resolved_id, name=resolved_id, kind="service"))

        # Mark root node status
        self.nodes[resolved_id].status = "critical"

        # Downstream BFS (who depends on root_node_id? All parents in _adjacency_in)
        # Upstream BFS (who does root_node_id call? All children in _adjacency_out)
        impacted: Set[str] = set()

        # Traverse upstream (services that call this broken service)
        queue = [resolved_id]
        visited = {resolved_id}
        while queue:
            curr = queue.pop(0)
            # Callers are impacted because their dependency is down
            for caller in self._adjacency_in.get(curr, []):
                if caller not in visited:
                    visited.add(caller)
                    impacted.add(caller)
                    queue.append(caller)
                    if self.nodes[caller].status != "critical":
                        self.nodes[caller].status = "degraded"

            # Direct dependents of this resource
            for dep in self._adjacency_out.get(curr, []):
                if dep not in visited:
                    visited.add(dep)
                    impacted.add(dep)
                    queue.append(dep)
                    if self.nodes[dep].status != "critical":
                        self.nodes[dep].status = "degraded"

        total_nodes = max(len(self.nodes), 1)
        score = round((len(impacted) + 1) / total_nodes, 3)

        impact_desc = "Isolated single component"
        if score > 0.5:
            impact_desc = "Cluster-wide cascading degradation: Ingress & dependent payment transactions affected"
        elif score > 0.2:
            impact_desc = "Subsystem degradation: Direct upstream callers experiencing elevated error rates"

        blast_report = BlastRadiusReport(
            incident_id=incident_id,
            root_node_id=resolved_id,
            impacted_node_ids=sorted(list(impacted)),
            blast_radius_score=score,
            estimated_user_impact=impact_desc
        )
        self.latest_blast_report = blast_report
        return blast_report

    def update_from_rca(self, rca: RCAResult) -> Tuple[BlastRadiusReport, Dict[str, Any]]:
        """
        Updates topology state from Agent 1 RCA diagnosis with dynamic semantic resolution.
        """
        self.latest_rca = rca
        root_component = "payment_service"
        sub_comp = ""
        if rca.primary_causes:
            full_comp = rca.primary_causes[0].source_component
            parts = full_comp.split(".")
            root_component = parts[0]
            if len(parts) > 1:
                sub_comp = parts[1]

        # Semantic mapping to topological graph
        if "auth" in sub_comp or "jwt" in sub_comp:
            target_node = "auth_service"
        elif "validator" in sub_comp or "ingress" in sub_comp:
            target_node = "api_gateway"
        elif "karamstay" in root_component or "demo" in root_component or "payment" in root_component:
            target_node = "payment_service"
        else:
            target_node = root_component

        blast_report = self.compute_blast_radius(target_node, rca.incident_id)
        self.latest_blast_report = blast_report

        topology_snapshot = {
            "incident_id": rca.incident_id,
            "root_node": blast_report.root_node_id,
            "blast_radius_score": blast_report.blast_radius_score,
            "impacted_nodes": blast_report.impacted_node_ids,
            "nodes": [
                {
                    "id": n.id,
                    "name": n.name,
                    "kind": n.kind,
                    "status": n.status,
                    "utilization_pct": n.utilization_pct,
                    "position": n.position_3d
                }
                for n in self.nodes.values()
            ],
            "edges": [
                {
                    "source": e.source,
                    "target": e.target,
                    "latency_ms": e.latency_ms,
                    "traffic_rps": e.traffic_rps,
                    "healthy": e.healthy
                }
                for e in self.edges
            ]
        }

        return blast_report, topology_snapshot

    def generate_html_visualization(
        self,
        blast_report: Optional[BlastRadiusReport] = None,
        rca: Optional[RCAResult] = None,
        incident_title: Optional[str] = None
    ) -> str:
        """
        Generates production-grade, 4K WebGL Three.js interactive dashboard HTML.
        Includes 5 multi-dimensional views (incident, pipeline, risk, core, loop),
        traffic packet animation, expanding 3D blast radius shockwave, search, and live inspector.
        """
        if blast_report is None:
            blast_report = self.latest_blast_report or BlastRadiusReport(
                incident_id="INC-8002",
                root_node_id="payment_service",
                impacted_node_ids=["api_gateway", "payment_db", "audit_ledger"],
                blast_radius_score=0.429,
                estimated_user_impact="Cascading QueuePool saturation affecting upstream ingress and payment microservice"
            )

        active_rca = rca or self.latest_rca
        rca_payload: Dict[str, Any] = {}
        if active_rca:
            rca_payload = {
                "incident_id": active_rca.incident_id,
                "executive_summary": active_rca.executive_summary,
                "overall_confidence": active_rca.overall_confidence,
                "technical_details": active_rca.technical_details,
                "suggested_risk_tier": active_rca.suggested_risk_tier.value if hasattr(active_rca.suggested_risk_tier, "value") else str(active_rca.suggested_risk_tier),
                "target_file": active_rca.primary_causes[0].target_file if active_rca.primary_causes else "config.py",
                "line_number": active_rca.primary_causes[0].line_number if active_rca.primary_causes else 3,
                "primary_cause": active_rca.primary_causes[0].cause if active_rca.primary_causes else "Database connection pool starvation",
                "remediation_suggestion": active_rca.primary_causes[0].remediation_suggestion if active_rca.primary_causes else "Expand POOL_SIZE from 2 to 10"
            }
        else:
            rca_payload = {
                "incident_id": blast_report.incident_id,
                "executive_summary": "Database connection pool starvation detected at payment microservice.",
                "overall_confidence": 0.90,
                "technical_details": "QueuePool limit of size 2 overflow 0 reached under concurrent load spike.",
                "suggested_risk_tier": "tier_2_config_restart",
                "target_file": "target_system/demo_app/config.py",
                "line_number": 3,
                "primary_cause": "Database connection pool starvation",
                "remediation_suggestion": "Scale POOL_SIZE from 2 to 10"
            }

        nodes_data = []
        for n in self.nodes.values():
            is_root = (n.id == blast_report.root_node_id)
            is_impacted = (n.id in blast_report.impacted_node_ids)
            status = "critical" if is_root else ("degraded" if is_impacted else n.status)
            default_rps = 85.0 if is_root else (180.0 if n.kind == "gateway" or "gateway" in n.id else (90.0 if "auth" in n.id else 45.0))
            default_latency = 1450.0 if is_root else (120.0 if is_impacted else (12.4 if "auth" in n.id else 8.5))
            default_error_rate = 80.0 if is_root else (22.0 if is_impacted else 0.0)

            nodes_data.append({
                "id": n.id,
                "name": n.name,
                "kind": n.kind,
                "status": status,
                "position": n.position_3d,
                "rps": getattr(n, "rps", default_rps) if getattr(n, "rps", None) else default_rps,
                "latency_ms": getattr(n, "latency_ms", default_latency) if getattr(n, "latency_ms", None) else default_latency,
                "error_rate": getattr(n, "error_rate", default_error_rate) if getattr(n, "error_rate", None) else default_error_rate,
                "utilization_pct": 100.0 if is_root else n.utilization_pct
            })

        edges_data = []
        for e in self.edges:
            is_affected = (
                e.source == blast_report.root_node_id or
                e.target == blast_report.root_node_id or
                (e.source in blast_report.impacted_node_ids and e.target in blast_report.impacted_node_ids)
            )
            edges_data.append({
                "source": e.source,
                "target": e.target,
                "latency_ms": 850.0 if is_affected else e.latency_ms,
                "traffic_rps": e.traffic_rps,
                "healthy": not is_affected
            })

        payload = {
            "incident_id": blast_report.incident_id,
            "incident_title": incident_title or f"Resilience Event: {blast_report.root_node_id} Fault Cascade",
            "blast_report": {
                "incident_id": blast_report.incident_id,
                "root_node_id": blast_report.root_node_id,
                "blast_radius_score": blast_report.blast_radius_score,
                "impacted_node_ids": blast_report.impacted_node_ids,
                "estimated_user_impact": blast_report.estimated_user_impact
            },
            "rca": rca_payload,
            "nodes": nodes_data,
            "edges": edges_data
        }

        return render_3d_dashboard_html(payload)

    def export_standalone_dashboard(
        self,
        output_path: str,
        blast_report: Optional[BlastRadiusReport] = None,
        rca: Optional[RCAResult] = None,
        incident_title: Optional[str] = None
    ) -> str:
        """
        Exports the 3D WebGL dashboard to a standalone HTML file.
        """
        html = self.generate_html_visualization(blast_report, rca, incident_title)
        os.makedirs(os.path.dirname(os.path.abspath(output_path)), exist_ok=True)
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(html)
        return output_path
