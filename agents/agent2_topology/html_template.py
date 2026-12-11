"""
Project UMBRELLA: Agent 2 3D Spatial Topology Visualizer — 4K WebGL Three.js Engine
Generates self-contained, high-performance, dynamic 3D spatial visualizations
featuring 5 multi-dimensional views, 6-Agent Council orchestration, blast radius
propagation, gyroscopic digital twin, and interactive closed-loop reliability carousel.
"""

import json
from typing import Dict, Any, Optional


def render_3d_dashboard_html(data: Dict[str, Any]) -> str:
    """
    Renders a complete, self-contained, production-grade 4K WebGL Three.js interactive dashboard.
    Injects dynamic topology, blast radius, RCA diagnosis, and cluster metrics.
    """
    json_data = json.dumps(data, indent=2)

    blast_rep = data.get("blast_report", {})
    rca = data.get("rca", {})
    incident_id = data.get("incident_id", blast_rep.get("incident_id", "INC-8002"))
    root_node_id = blast_rep.get("root_node_id", "payment_service")
    score = blast_rep.get("blast_radius_score", 0.429)
    score_pct = f"{score * 100:.1f}%"
    impacted_nodes = blast_rep.get("impacted_node_ids", [])
    impacted_count = len(impacted_nodes)
    target_file = rca.get("target_file", "config.py")
    line_number = rca.get("line_number", 3)
    primary_cause = rca.get("primary_cause", "Database connection pool starvation")
    confidence = rca.get("overall_confidence", 0.90)
    conf_pct = f"{confidence * 100:.1f}%"
    clean_target_file = str(target_file).split("/")[-1].split("\\")[-1]
    exec_summary = rca.get("executive_summary", f"{primary_cause} at {root_node_id}")
    gauge_width = f"{min(100.0, score * 100):.1f}%"

    html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">
  <title>PROJECT UMBRELLA | Agent 2: 3D Spatial Topology & Blast Engine</title>
  
  <!-- Fonts -->
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&family=JetBrains+Mono:wght@400;500;600;700&display=swap" rel="stylesheet">

  <!-- Three.js and OrbitControls via reliable CDNs with offline resilience -->
  <script src="https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js"></script>
  <script src="https://cdn.jsdelivr.net/npm/three@0.128.0/examples/js/controls/OrbitControls.js"></script>

  <style>
    :root {{
      --bg-dark: #070a13;
      --bg-panel: rgba(13, 17, 28, 0.82);
      --bg-card: rgba(22, 30, 49, 0.75);
      --border-subtle: rgba(255, 255, 255, 0.08);
      --border-glow: rgba(0, 210, 255, 0.35);
      --neon-cyan: #00d2ff;
      --neon-mint: #00f5d4;
      --neon-emerald: #10b981;
      --neon-amber: #f59e0b;
      --neon-crimson: #ff0055;
      --neon-ruby: #ef4444;
      --neon-violet: #a855f7;
      --neon-purple: #7928ca;
      --text-main: #f8fafc;
      --text-secondary: #94a3b8;
      --text-muted: #64748b;
      --font-ui: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
      --font-mono: 'JetBrains Mono', monospace;
    }}

    * {{
      box-sizing: border-box;
      margin: 0;
      padding: 0;
      user-select: none;
    }}

    html, body {{
      width: 100%;
      height: 100%;
      overflow: hidden;
      background-color: var(--bg-dark);
      color: var(--text-main);
      font-family: var(--font-ui);
      -webkit-font-smoothing: antialiased;
    }}

    #canvas-container {{
      position: absolute;
      top: 0;
      left: 0;
      width: 100%;
      height: 100%;
      z-index: 1;
    }}

    /* Glassmorphism Overlays */
    .glass-hud {{
      background: var(--bg-panel);
      backdrop-filter: blur(16px);
      -webkit-backdrop-filter: blur(16px);
      border: 1px solid var(--border-subtle);
      box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.45);
    }}

    /* Top Command Header */
    header {{
      position: absolute;
      top: 14px;
      left: 16px;
      right: 16px;
      height: 60px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      padding: 0 20px;
      border-radius: 14px;
      z-index: 10;
    }}

    .brand-section {{
      display: flex;
      align-items: center;
      gap: 12px;
    }}

    .brand-logo {{
      width: 36px;
      height: 36px;
      border-radius: 10px;
      background: linear-gradient(135deg, rgba(0, 210, 255, 0.2), rgba(121, 40, 202, 0.4));
      border: 1px solid var(--border-glow);
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 1.25rem;
      box-shadow: 0 0 15px rgba(0, 210, 255, 0.25);
      animation: pulseBrand 3s infinite alternate ease-in-out;
    }}

    @keyframes pulseBrand {{
      0% {{ box-shadow: 0 0 10px rgba(0, 210, 255, 0.2); }}
      100% {{ box-shadow: 0 0 22px rgba(0, 210, 255, 0.5); }}
    }}

    .brand-title {{
      font-size: 0.95rem;
      font-weight: 800;
      letter-spacing: 0.8px;
      display: flex;
      align-items: center;
      gap: 8px;
    }}

    .brand-tag {{
      font-size: 0.65rem;
      padding: 2px 7px;
      border-radius: 9999px;
      background: linear-gradient(90deg, #00d2ff, #7928ca);
      color: #fff;
      font-weight: 700;
      letter-spacing: 0.5px;
    }}

    .brand-subtitle {{
      font-size: 0.72rem;
      color: var(--text-secondary);
      font-family: var(--font-mono);
    }}

    /* View Switcher Pills */
    .view-switcher {{
      display: flex;
      background: rgba(0, 0, 0, 0.35);
      padding: 4px;
      border-radius: 12px;
      border: 1px solid var(--border-subtle);
      gap: 4px;
    }}

    .view-btn {{
      padding: 7px 14px;
      border: none;
      background: transparent;
      color: var(--text-secondary);
      font-family: var(--font-ui);
      font-size: 0.78rem;
      font-weight: 700;
      border-radius: 8px;
      cursor: pointer;
      transition: all 0.2s cubic-bezier(0.16, 1, 0.3, 1);
      display: flex;
      align-items: center;
      gap: 6px;
    }}

    .view-btn .key-hint {{
      font-size: 0.65rem;
      padding: 1px 5px;
      border-radius: 4px;
      background: rgba(255, 255, 255, 0.1);
      font-family: var(--font-mono);
    }}

    .view-btn:hover {{
      color: var(--text-main);
      background: rgba(255, 255, 255, 0.06);
    }}

    .view-btn.active {{
      background: linear-gradient(135deg, rgba(0, 210, 255, 0.25), rgba(121, 40, 202, 0.45));
      color: #ffffff;
      border: 1px solid var(--neon-cyan);
      box-shadow: 0 0 14px rgba(0, 210, 255, 0.3);
    }}

    /* Header Right Stats & Controls */
    .header-actions {{
      display: flex;
      align-items: center;
      gap: 12px;
    }}

    .status-pill {{
      display: flex;
      align-items: center;
      gap: 8px;
      padding: 6px 12px;
      border-radius: 9999px;
      font-size: 0.74rem;
      font-weight: 700;
      font-family: var(--font-mono);
      background: rgba(239, 68, 68, 0.15);
      border: 1px solid rgba(239, 68, 68, 0.4);
      color: #fca5a5;
    }}

    .status-pill.nominal {{
      background: rgba(16, 185, 129, 0.15);
      border: 1px solid rgba(16, 185, 129, 0.4);
      color: #6ee7b7;
    }}

    .status-pill.recovering {{
      background: rgba(0, 210, 255, 0.15);
      border: 1px solid rgba(0, 210, 255, 0.4);
      color: #7dd3fc;
    }}

    .pulse-dot {{
      width: 8px;
      height: 8px;
      border-radius: 50%;
      background: currentColor;
      box-shadow: 0 0 8px currentColor;
      animation: blinkPulse 1.4s infinite ease-in-out;
    }}

    @keyframes blinkPulse {{
      0% {{ opacity: 0.4; transform: scale(0.9); }}
      50% {{ opacity: 1; transform: scale(1.15); }}
      100% {{ opacity: 0.4; transform: scale(0.9); }}
    }}

    .search-wrapper {{
      position: relative;
    }}

    .search-input {{
      background: rgba(0, 0, 0, 0.4);
      border: 1px solid var(--border-subtle);
      border-radius: 8px;
      padding: 6px 30px 6px 12px;
      color: var(--text-main);
      font-family: var(--font-ui);
      font-size: 0.78rem;
      width: 170px;
      transition: all 0.25s ease;
      outline: none;
    }}

    .search-input:focus {{
      width: 230px;
      border-color: var(--neon-cyan);
      box-shadow: 0 0 10px rgba(0, 210, 255, 0.25);
    }}

    .search-shortcut {{
      position: absolute;
      right: 8px;
      top: 50%;
      transform: translateY(-50%);
      font-size: 0.65rem;
      color: var(--text-muted);
      font-family: var(--font-mono);
      background: rgba(255, 255, 255, 0.08);
      padding: 1px 5px;
      border-radius: 4px;
      pointer-events: none;
    }}

    .search-results-dropdown {{
      position: absolute;
      top: 38px;
      left: 0;
      width: 240px;
      max-height: 280px;
      overflow-y: auto;
      background: var(--bg-panel);
      backdrop-filter: blur(20px);
      border: 1px solid var(--border-subtle);
      border-radius: 10px;
      box-shadow: 0 10px 25px rgba(0, 0, 0, 0.5);
      z-index: 50;
      display: none;
    }}

    .search-item {{
      padding: 8px 12px;
      font-size: 0.76rem;
      display: flex;
      justify-content: space-between;
      align-items: center;
      cursor: pointer;
      border-bottom: 1px solid rgba(255, 255, 255, 0.04);
      transition: background 0.15s;
    }}

    .search-item:hover {{
      background: rgba(0, 210, 255, 0.15);
      color: var(--neon-cyan);
    }}

    .icon-btn {{
      width: 34px;
      height: 34px;
      border-radius: 8px;
      background: rgba(0, 0, 0, 0.35);
      border: 1px solid var(--border-subtle);
      color: var(--text-secondary);
      display: flex;
      align-items: center;
      justify-content: center;
      cursor: pointer;
      transition: all 0.2s;
    }}

    .icon-btn:hover {{
      color: var(--text-main);
      border-color: var(--neon-cyan);
      background: rgba(0, 210, 255, 0.1);
    }}

    /* Left Floating Quick Stats HUD */
    .quick-stats-hud {{
      position: absolute;
      top: 86px;
      left: 16px;
      width: 260px;
      border-radius: 14px;
      padding: 16px;
      z-index: 10;
      pointer-events: auto;
    }}

    .quick-stats-hud h4 {{
      font-size: 0.72rem;
      text-transform: uppercase;
      letter-spacing: 0.8px;
      color: var(--neon-cyan);
      margin-bottom: 12px;
      display: flex;
      justify-content: space-between;
      align-items: center;
    }}

    .stat-row {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-bottom: 8px;
      font-size: 0.76rem;
    }}

    .stat-label {{
      color: var(--text-secondary);
    }}

    .stat-value {{
      font-family: var(--font-mono);
      font-weight: 700;
    }}

    .blast-gauge-container {{
      margin-top: 10px;
      padding-top: 10px;
      border-top: 1px solid rgba(255, 255, 255, 0.06);
    }}

    .gauge-track {{
      height: 6px;
      width: 100%;
      background: rgba(255, 255, 255, 0.1);
      border-radius: 9999px;
      overflow: hidden;
      margin-top: 6px;
    }}

    .gauge-fill {{
      height: 100%;
      width: 0%;
      background: linear-gradient(90deg, #f59e0b, #ef4444);
      border-radius: 9999px;
      transition: width 0.8s cubic-bezier(0.16, 1, 0.3, 1);
      box-shadow: 0 0 10px rgba(239, 68, 68, 0.5);
    }}

    /* Bottom Floating Incident Simulation Scrubber (View 1) */
    .simulation-hud {{
      position: absolute;
      bottom: 20px;
      left: 50%;
      transform: translateX(-50%);
      width: calc(100% - 400px);
      max-width: 820px;
      border-radius: 14px;
      padding: 12px 20px;
      z-index: 10;
      display: flex;
      flex-direction: column;
      gap: 10px;
    }}

    .sim-top-row {{
      display: flex;
      align-items: center;
      justify-content: space-between;
    }}

    .sim-title {{
      font-size: 0.78rem;
      font-weight: 700;
      display: flex;
      align-items: center;
      gap: 8px;
      color: var(--text-main);
    }}

    .sim-step-narrative {{
      font-size: 0.74rem;
      color: var(--neon-cyan);
      font-family: var(--font-mono);
      max-width: 520px;
      overflow: hidden;
      text-overflow: ellipsis;
      white-space: nowrap;
    }}

    .sim-controls {{
      display: flex;
      align-items: center;
      gap: 10px;
    }}

    .sim-btn {{
      padding: 5px 12px;
      border: 1px solid var(--border-subtle);
      border-radius: 6px;
      background: rgba(0, 0, 0, 0.4);
      color: var(--text-main);
      font-size: 0.72rem;
      font-weight: 700;
      cursor: pointer;
      transition: all 0.2s;
    }}

    .sim-btn:hover {{
      border-color: var(--neon-cyan);
      background: rgba(0, 210, 255, 0.15);
    }}

    .sim-steps-grid {{
      display: grid;
      grid-template-columns: repeat(5, 1fr);
      gap: 8px;
    }}

    .sim-step-card {{
      padding: 6px 8px;
      border-radius: 8px;
      background: rgba(0, 0, 0, 0.3);
      border: 1px solid var(--border-subtle);
      font-size: 0.68rem;
      cursor: pointer;
      transition: all 0.2s;
      text-align: center;
    }}

    .sim-step-card.active {{
      background: rgba(0, 210, 255, 0.18);
      border-color: var(--neon-cyan);
      color: #fff;
      box-shadow: 0 0 10px rgba(0, 210, 255, 0.25);
    }}

    /* View 4 Gyro Digital Twin Controls */
    .gyro-mode-bar {{
      position: absolute;
      bottom: 24px;
      left: 50%;
      transform: translateX(-50%);
      display: none;
      gap: 10px;
      z-index: 10;
    }}

    .gyro-mode-btn {{
      padding: 8px 18px;
      border-radius: 10px;
      border: 1px solid var(--border-subtle);
      background: var(--bg-panel);
      backdrop-filter: blur(16px);
      color: var(--text-secondary);
      font-size: 0.78rem;
      font-weight: 700;
      cursor: pointer;
      transition: all 0.2s;
      display: flex;
      align-items: center;
      gap: 8px;
    }}

    .gyro-mode-btn.active {{
      color: #fff;
      border-color: var(--neon-cyan);
      box-shadow: 0 0 16px rgba(0, 210, 255, 0.35);
    }}

    /* View 5 Closed Loop Carousel Controls */
    .loop-carousel-bar {{
      position: absolute;
      bottom: 24px;
      left: 50%;
      transform: translateX(-50%);
      width: calc(100% - 400px);
      max-width: 780px;
      display: none;
      border-radius: 14px;
      padding: 12px 20px;
      z-index: 10;
    }}

    /* Right Sliding Node Inspector Drawer */
    .inspector-drawer {{
      position: absolute;
      top: 86px;
      right: 16px;
      bottom: 20px;
      width: 340px;
      border-radius: 14px;
      padding: 18px;
      z-index: 20;
      display: flex;
      flex-direction: column;
      gap: 14px;
      transform: translateX(380px);
      transition: transform 0.35s cubic-bezier(0.16, 1, 0.3, 1);
      overflow-y: auto;
    }}

    .inspector-drawer.open {{
      transform: translateX(0);
    }}

    .inspector-header {{
      display: flex;
      align-items: flex-start;
      justify-content: space-between;
      border-bottom: 1px solid rgba(255, 255, 255, 0.08);
      padding-bottom: 12px;
    }}

    .node-title-group {{
      display: flex;
      flex-direction: column;
      gap: 4px;
    }}

    .node-title {{
      font-size: 0.95rem;
      font-weight: 800;
      color: var(--text-main);
    }}

    .node-subtag {{
      display: flex;
      align-items: center;
      gap: 6px;
    }}

    .node-kind-badge {{
      font-size: 0.65rem;
      padding: 2px 7px;
      border-radius: 9999px;
      background: rgba(255, 255, 255, 0.1);
      font-family: var(--font-mono);
      text-transform: uppercase;
    }}

    .metrics-2x2-grid {{
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 8px;
    }}

    .metric-card {{
      background: var(--bg-card);
      border: 1px solid var(--border-subtle);
      border-radius: 10px;
      padding: 10px;
    }}

    .metric-card-label {{
      font-size: 0.65rem;
      color: var(--text-muted);
      font-weight: 700;
      text-transform: uppercase;
      letter-spacing: 0.5px;
    }}

    .metric-card-val {{
      font-size: 1.05rem;
      font-weight: 800;
      font-family: var(--font-mono);
      color: var(--text-main);
      margin-top: 4px;
    }}

    .dependency-section {{
      background: rgba(0, 0, 0, 0.25);
      border-radius: 10px;
      padding: 10px 12px;
      border: 1px solid rgba(255, 255, 255, 0.04);
    }}

    .dependency-title {{
      font-size: 0.68rem;
      font-weight: 700;
      color: var(--text-secondary);
      text-transform: uppercase;
      margin-bottom: 6px;
    }}

    .dep-pill-list {{
      display: flex;
      flex-wrap: wrap;
      gap: 5px;
    }}

    .dep-pill {{
      font-size: 0.68rem;
      padding: 3px 8px;
      border-radius: 6px;
      background: rgba(255, 255, 255, 0.08);
      color: var(--text-main);
      cursor: pointer;
      transition: all 0.15s;
    }}

    .dep-pill:hover {{
      background: var(--neon-cyan);
      color: #000;
      font-weight: 700;
    }}

    .rca-diagnosis-box {{
      background: linear-gradient(135deg, rgba(239, 68, 68, 0.15), rgba(121, 40, 202, 0.15));
      border: 1px solid rgba(239, 68, 68, 0.35);
      border-radius: 10px;
      padding: 12px;
    }}

    .rca-title {{
      font-size: 0.72rem;
      font-weight: 800;
      color: #fca5a5;
      text-transform: uppercase;
      letter-spacing: 0.5px;
      margin-bottom: 6px;
      display: flex;
      align-items: center;
      gap: 6px;
    }}

    .rca-desc {{
      font-size: 0.74rem;
      color: var(--text-main);
      line-height: 1.4;
      margin-bottom: 8px;
    }}

    .code-pill {{
      font-family: var(--font-mono);
      font-size: 0.68rem;
      padding: 3px 7px;
      background: rgba(0, 0, 0, 0.4);
      border-radius: 4px;
      border: 1px solid rgba(255, 255, 255, 0.1);
      color: #a5f3fc;
      display: inline-block;
    }}

    /* Bottom-Left View Info Legend */
    .view-info-hud {{
      position: absolute;
      bottom: 20px;
      left: 16px;
      max-width: 300px;
      border-radius: 12px;
      padding: 10px 14px;
      z-index: 10;
      font-size: 0.72rem;
      line-height: 1.4;
      color: var(--text-secondary);
    }}

    .view-info-title {{
      font-weight: 800;
      color: var(--text-main);
      margin-bottom: 2px;
      display: flex;
      align-items: center;
      gap: 6px;
    }}

    /* Hover Tooltip */
    #hover-tooltip {{
      position: absolute;
      padding: 6px 10px;
      border-radius: 6px;
      background: rgba(13, 17, 28, 0.95);
      border: 1px solid var(--neon-cyan);
      color: #fff;
      font-size: 0.72rem;
      font-family: var(--font-mono);
      pointer-events: none;
      z-index: 100;
      display: none;
      box-shadow: 0 4px 15px rgba(0, 0, 0, 0.6);
      transform: translate(-50%, -130%);
      white-space: nowrap;
    }}

    /* Responsive adjustments */
    @media (max-width: 1280px) {{
      .simulation-hud, .loop-carousel-bar {{
        width: calc(100% - 32px);
        max-width: 580px;
        left: 16px;
        transform: none;
      }}
      .quick-stats-hud {{
        width: 240px;
      }}
      .inspector-drawer {{
        width: 300px;
      }}
    }}
    @media (max-width: 900px) {{
      .quick-stats-hud {{
        display: none;
      }}
      .view-switcher .view-btn span:not(.key-hint) {{
        font-size: 0.7rem;
      }}
    }}
  </style>
</head>
<body>

  <!-- WebGL Canvas Container -->
  <div id="canvas-container"></div>
  <div id="hover-tooltip"></div>

  <!-- Top Glass HUD Header -->
  <header class="glass-hud">
    <div class="brand-section">
      <div class="brand-logo">☂️</div>
      <div>
        <div class="brand-title">
          <span>PROJECT UMBRELLA</span>
          <span class="brand-tag">AGENT 2: 3D ENGINE</span>
          <span id="offline-badge" style="display:none; padding:2px 7px; border-radius:9999px; background:rgba(245, 158, 11, 0.2); border:1px solid #f59e0b; color:#fbbf24; font-size:0.62rem; font-family:var(--font-mono); font-weight:700;">⚡ 2D VECTOR FALLBACK</span>
        </div>
        <div class="brand-subtitle">4K Spatial Topology & Autonomous Blast Propagation</div>
      </div>
    </div>

    <!-- 5 Multi-Dimensional Views Navigation -->
    <div class="view-switcher">
      <button class="view-btn active" id="btn-view-incident" onclick="switchView('incident')">
        <span>🚨 Incident Mesh</span>
        <span class="key-hint">1</span>
      </button>
      <button class="view-btn" id="btn-view-pipeline" onclick="switchView('pipeline')">
        <span>⚡ 6-Agent Council</span>
        <span class="key-hint">2</span>
      </button>
      <button class="view-btn" id="btn-view-risk" onclick="switchView('risk')">
        <span>📊 Autonomy Towers</span>
        <span class="key-hint">3</span>
      </button>
      <button class="view-btn" id="btn-view-core" onclick="switchView('core')">
        <span>🔮 Gyro Digital Twin</span>
        <span class="key-hint">4</span>
      </button>
      <button class="view-btn" id="btn-view-loop" onclick="switchView('loop')">
        <span>🔄 Reliability Loop</span>
        <span class="key-hint">5</span>
      </button>
    </div>

    <!-- Right Header Controls -->
    <div class="header-actions">
      <!-- Live Status Pill -->
      <div class="status-pill" id="live-status-pill">
        <span class="pulse-dot"></span>
        <span id="live-status-text">CRITICAL INCIDENT</span>
      </div>

      <!-- Quick Search -->
      <div class="search-wrapper">
        <input type="text" class="search-input" id="global-search" placeholder="Search node or agent..." autocomplete="off">
        <span class="search-shortcut">/</span>
        <div class="search-results-dropdown" id="search-dropdown"></div>
      </div>

      <!-- Reset Camera Button -->
      <button class="icon-btn" title="Reset View [Esc]" onclick="resetCamera()">⟲</button>
      <!-- Auto-Rotate Toggle -->
      <button class="icon-btn" id="btn-auto-rotate" title="Auto-Rotate [R]" onclick="toggleAutoRotate()">↻</button>
      <!-- Fullscreen Toggle -->
      <button class="icon-btn" title="Fullscreen" onclick="toggleFullscreen()">⛶</button>
    </div>
  </header>

  <!-- Left Quick Stats HUD -->
  <div class="quick-stats-hud glass-hud">
    <h4>
      <span>TOPOLOGY TELEMETRY</span>
      <span style="font-size:0.65rem; color:var(--text-muted);" id="topo-incident-id">{incident_id}</span>
    </h4>
    <div class="stat-row">
      <span class="stat-label">Root Breakdown:</span>
      <span class="stat-value" id="hud-root-node" style="color:var(--neon-crimson);">{root_node_id}</span>
    </div>
    <div class="stat-row">
      <span class="stat-label">Blast Radius:</span>
      <span class="stat-value" id="hud-blast-score" style="color:var(--neon-amber);">{score_pct}</span>
    </div>
    <div class="stat-row">
      <span class="stat-label">Impacted Downstream:</span>
      <span class="stat-value" id="hud-impacted-count">{impacted_count} downstream</span>
    </div>
    <div class="stat-row">
      <span class="stat-label">P95 Mesh Latency:</span>
      <span class="stat-value" id="hud-mesh-latency">18.6 ms</span>
    </div>
    <div class="blast-gauge-container">
      <div style="display:flex; justify-content:space-between; font-size:0.68rem;">
        <span style="color:var(--text-muted);">Blast Containment Gate</span>
        <span id="hud-gauge-text" style="color:var(--neon-crimson); font-weight:700;">{score_pct}</span>
      </div>
      <div class="gauge-track">
        <div class="gauge-fill" id="hud-gauge-bar" style="width: {gauge_width};"></div>
      </div>
    </div>
  </div>

  <!-- Bottom Simulation Playback HUD (Active in View 1: incident) -->
  <div class="simulation-hud glass-hud" id="hud-simulation">
    <div class="sim-top-row">
      <div class="sim-title">
        <span>🎬 INCIDENT TIMELINE PLAYBACK</span>
        <span id="sim-status-badge" style="font-size:0.65rem; padding:2px 8px; border-radius:9999px; background:rgba(239, 68, 68, 0.2); color:#fca5a5; font-weight:700;">STAGE 3: FAILURE PEAK</span>
      </div>
      <div class="sim-step-narrative" id="sim-narrative-text">
        Cascading failure active: {primary_cause} at {root_node_id}.
      </div>
      <div class="sim-controls">
        <button class="sim-btn" onclick="stepSimulation(-1)">◀ Prev</button>
        <button class="sim-btn" id="btn-sim-play" onclick="toggleSimPlayback()">▶ Play</button>
        <button class="sim-btn" onclick="stepSimulation(1)">Next ▶</button>
      </div>
    </div>
    <div class="sim-steps-grid">
      <div class="sim-step-card" id="step-btn-0" onclick="setSimStep(0)">1. Baseline Nominal</div>
      <div class="sim-step-card" id="step-btn-1" onclick="setSimStep(1)">2. Concurrency Spike</div>
      <div class="sim-step-card active" id="step-btn-2" onclick="setSimStep(2)">3. Cascade & Blast</div>
      <div class="sim-step-card" id="step-btn-3" onclick="setSimStep(3)">4. Council Mitigation</div>
      <div class="sim-step-card" id="step-btn-4" onclick="setSimStep(4)">5. Genesis Restored</div>
    </div>
  </div>

  <!-- View 4: Gyroscopic Twin Controls -->
  <div class="gyro-mode-bar" id="hud-gyro-controls">
    <button class="gyro-mode-btn" id="gyro-btn-calm" onclick="setGyroMode('calm')">
      <span>🟢 Calm (Nominal)</span>
    </button>
    <button class="gyro-mode-btn active" id="gyro-btn-incident" onclick="setGyroMode('incident')">
      <span>🔴 Incident Surge</span>
    </button>
    <button class="gyro-mode-btn" id="gyro-btn-recovering" onclick="setGyroMode('recovering')">
      <span>🔵 Self-Healing Orbit</span>
    </button>
  </div>

  <!-- View 5: Closed-Loop Lifecycle Carousel Bar -->
  <div class="loop-carousel-bar glass-hud" id="hud-loop-controls">
    <div style="display:flex; justify-content:space-between; align-items:center;">
      <div style="display:flex; align-items:center; gap:10px;">
        <span style="font-size:1.1rem;">🔄</span>
        <div>
          <strong id="loop-stage-title" style="font-size:0.85rem; color:var(--text-main);">03. Topological Blast Propagation</strong>
          <div id="loop-stage-desc" style="font-size:0.72rem; color:var(--neon-cyan);">Calculates BFS cascading dependency matrix and blast sphere containment</div>
        </div>
      </div>
      <div style="display:flex; gap:8px;">
        <button class="sim-btn" onclick="stepLoopStage(-1)">◀ Previous Stage</button>
        <button class="sim-btn" onclick="stepLoopStage(1)">Next Stage ▶</button>
      </div>
    </div>
  </div>

  <!-- Right Sliding Node Inspector Drawer -->
  <div class="inspector-drawer glass-hud" id="inspector-drawer">
    <div class="inspector-header">
      <div class="node-title-group">
        <div class="node-title" id="inspect-title">{root_node_id}</div>
        <div class="node-subtag">
          <span class="node-kind-badge" id="inspect-kind">SERVICE</span>
          <span id="inspect-status-badge" style="font-size:0.65rem; padding:2px 7px; border-radius:9999px; font-weight:700; background:#ef4444; color:#fff;">CRITICAL</span>
        </div>
      </div>
      <button class="icon-btn" onclick="closeInspector()" title="Close [Esc]">✕</button>
    </div>

    <!-- 2x2 Real-Time Metrics Grid -->
    <div class="metrics-2x2-grid">
      <div class="metric-card">
        <div class="metric-card-label">Traffic Load</div>
        <div class="metric-card-val" id="inspect-rps">85.0 <span style="font-size:0.65rem; color:var(--text-muted);">RPS</span></div>
      </div>
      <div class="metric-card">
        <div class="metric-card-label">P95 Latency</div>
        <div class="metric-card-val" id="inspect-latency">1,450 <span style="font-size:0.65rem; color:var(--text-muted);">ms</span></div>
      </div>
      <div class="metric-card">
        <div class="metric-card-label">DB QueuePool</div>
        <div class="metric-card-val" id="inspect-pool">10 / 2 <span style="font-size:0.65rem; color:#ef4444;">(Exhausted)</span></div>
      </div>
      <div class="metric-card">
        <div class="metric-card-label">Error Rate</div>
        <div class="metric-card-val" id="inspect-error-rate" style="color:#ef4444;">80.0%</div>
      </div>
    </div>

    <!-- Blast Radius Impact -->
    <div class="dependency-section">
      <div class="dependency-title">Topological Blast Impact</div>
      <div style="font-size:0.75rem; color:var(--text-main); margin-bottom:6px;" id="inspect-blast-desc">
        Primary source of cascading timeouts affecting upstream Ingress Gateway and downstream Postgres DB.
      </div>
      <div class="gauge-track">
        <div class="gauge-fill" id="inspect-blast-bar" style="width: {gauge_width};"></div>
      </div>
    </div>

    <!-- Upstream Callers & Dependencies -->
    <div class="dependency-section">
      <div class="dependency-title">Upstream Callers (Inbound)</div>
      <div class="dep-pill-list" id="inspect-upstream-list">
        <span class="dep-pill">api_gateway</span>
      </div>
    </div>

    <div class="dependency-section">
      <div class="dependency-title">Downstream Dependencies (Outbound)</div>
      <div class="dep-pill-list" id="inspect-downstream-list">
        <span class="dep-pill">payment_db</span>
        <span class="dep-pill">audit_ledger</span>
      </div>
    </div>

    <!-- Agent 1 RCA Diagnostics -->
    <div class="rca-diagnosis-box">
      <div class="rca-title">
        <span>🕵️ AGENT 1: ROOT CAUSE DIAGNOSIS</span>
      </div>
      <div class="rca-desc" id="inspect-rca-summary">
        {exec_summary}
      </div>
      <div style="display:flex; justify-content:space-between; align-items:center; margin-top:8px;">
        <span class="code-pill" id="inspect-ast-pointer">{clean_target_file}:{line_number}</span>
        <span style="font-size:0.72rem; color:#a7f3d0; font-weight:700;" id="inspect-confidence">Confidence: {conf_pct}</span>
      </div>
    </div>
  </div>

  <!-- Bottom-Left View Info Legend -->
  <div class="view-info-hud glass-hud">
    <div class="view-info-title" id="view-legend-title">🚨 VIEW 1: INCIDENT CLUSTER MESH</div>
    <div id="view-legend-desc">
      Tiered 3D microservice topology with dynamic packet streams and real-time expanding blast radius shockwave.
    </div>
  </div>

  <!-- Inject Dynamic Data from Agent 2 Python Backend -->
  <script>
    window.UMBRELLA_DATA = {json_data};
  </script>

  <!-- Main 4K WebGL Three.js Engine Script -->
  <script>
    // =========================================================================
    // 1. DATA INITIALIZATION & FALLBACK SANITIZATION
    // =========================================================================
    const rawData = window.UMBRELLA_DATA || {{}};
    const blastReport = rawData.blast_report || {{
      incident_id: "INC-8002",
      root_node_id: "payment_service",
      blast_radius_score: 0.429,
      impacted_node_ids: ["api_gateway", "payment_db", "audit_ledger"],
      estimated_user_impact: "Cluster-wide cascading degradation: Ingress & dependent payment transactions affected"
    }};

    const rcaData = rawData.rca || {{
      executive_summary: "Database connection pool starvation detected at payment microservice.",
      overall_confidence: 0.90,
      target_file: "target_system/demo_app/config.py",
      line_number: 3,
      suggested_risk_tier: "tier_2_config_restart"
    }};

    const clusterNodes = rawData.nodes || [
      {{ id: "api_gateway", name: "API Gateway / Ingress", kind: "gateway", status: "degraded", position: {{ x: 0, y: 110, z: 0 }}, rps: 180.0, latency_ms: 120.0, error_rate: 22.0 }},
      {{ id: "auth_service", name: "OAuth2 Auth Service", kind: "service", status: "healthy", position: {{ x: -140, y: 25, z: -40 }}, rps: 90.0, latency_ms: 8.5, error_rate: 0.0 }},
      {{ id: "payment_service", name: "Payment Microservice", kind: "service", status: "critical", position: {{ x: 120, y: 25, z: -40 }}, rps: 85.0, latency_ms: 1450.0, error_rate: 80.0 }},
      {{ id: "notification_worker", name: "Notification Worker", kind: "service", status: "healthy", position: {{ x: -40, y: 25, z: 70 }}, rps: 35.0, latency_ms: 14.0, error_rate: 0.0 }},
      {{ id: "session_cache", name: "Redis Session Cache", kind: "cache", status: "healthy", position: {{ x: -160, y: -50, z: 40 }}, rps: 140.0, latency_ms: 1.8, error_rate: 0.0 }},
      {{ id: "audit_ledger", name: "Audit Ledger Queue", kind: "queue", status: "degraded", position: {{ x: 60, y: -50, z: 80 }}, rps: 70.0, latency_ms: 45.0, error_rate: 15.0 }},
      {{ id: "payment_db", name: "Payment SQLite/Postgres DB", kind: "database", status: "degraded", position: {{ x: 160, y: -120, z: 40 }}, rps: 75.0, latency_ms: 850.0, error_rate: 65.0 }}
    ];

    const clusterEdges = rawData.edges || [
      {{ source: "api_gateway", target: "auth_service", latency_ms: 12.4, traffic_rps: 120.0, healthy: true }},
      {{ source: "api_gateway", target: "payment_service", latency_ms: 18.6, traffic_rps: 85.0, healthy: false }},
      {{ source: "auth_service", target: "session_cache", latency_ms: 2.1, traffic_rps: 150.0, healthy: true }},
      {{ source: "payment_service", target: "payment_db", latency_ms: 45.2, traffic_rps: 75.0, healthy: false }},
      {{ source: "payment_service", target: "audit_ledger", latency_ms: 6.8, traffic_rps: 75.0, healthy: false }},
      {{ source: "audit_ledger", target: "notification_worker", latency_ms: 15.0, traffic_rps: 40.0, healthy: true }}
    ];

    // =========================================================================
    // 2. THREE.JS 3D SCENE SETUP & CAMERA CONTROLS (WITH OFFLINE RESILIENCE)
    // =========================================================================
    const container = document.getElementById('canvas-container');
    let width = window.innerWidth;
    let height = window.innerHeight;

    const hasThree = (typeof THREE !== 'undefined' && (!!window.WebGLRenderingContext || !!window.WebGL2RenderingContext));

    let scene, camera, renderer, controls;
    let targetCameraPos = {{ copy: () => {{}} }};
    let targetCameraLookAt = {{ copy: () => {{}} }};
    let isCameraAnimating = false;

    if (hasThree) {{
      scene = new THREE.Scene();
      scene.background = new THREE.Color(0x070a13);
      scene.fog = new THREE.FogExp2(0x070a13, 0.0012);

      camera = new THREE.PerspectiveCamera(45, width / height, 0.5, 3000);
      camera.position.set(0, 160, 360);

      renderer = new THREE.WebGLRenderer({{ antialias: true, alpha: true, powerPreference: "high-performance" }});
      renderer.setSize(width, height);
      renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2));
      renderer.toneMapping = THREE.ACESFilmicToneMapping;
      renderer.toneMappingExposure = 1.25;
      container.appendChild(renderer.domElement);

      controls = new THREE.OrbitControls(camera, renderer.domElement);
      controls.enableDamping = true;
      controls.dampingFactor = 0.05;
      controls.maxDistance = 1200;
      controls.minDistance = 40;
      controls.target.set(0, 0, 0);

      targetCameraPos = camera.position.clone();
      targetCameraLookAt = controls.target.clone();

      // Ambient & Directional Lighting
      const ambientLight = new THREE.AmbientLight(0x1a2138, 1.4);
      scene.add(ambientLight);

      const keyLight = new THREE.DirectionalLight(0x00d2ff, 1.2);
      keyLight.position.set(200, 350, 200);
      scene.add(keyLight);

      const rimLight = new THREE.DirectionalLight(0x7928ca, 0.8);
      rimLight.position.set(-200, -200, -150);
      scene.add(rimLight);
    }} else {{
      renderSvgFallback();
    }}

    // =========================================================================
    // 3. BACKGROUND AMBIENT NEBULA / STARFIELD
    // =========================================================================
    let starField = null;
    if (hasThree) {{
      const starCount = 800;
      const starGeo = new THREE.BufferGeometry();
      const starPositions = new Float32Array(starCount * 3);
      const starColors = new Float32Array(starCount * 3);

      for (let i = 0; i < starCount; i++) {{
        const i3 = i * 3;
        starPositions[i3] = (Math.random() - 0.5) * 1600;
        starPositions[i3 + 1] = (Math.random() - 0.5) * 1200;
        starPositions[i3 + 2] = (Math.random() - 0.5) * 1600;

        const c = Math.random() > 0.5 ? new THREE.Color(0x00d2ff) : new THREE.Color(0xa855f7);
        starColors[i3] = c.r;
        starColors[i3 + 1] = c.g;
        starColors[i3 + 2] = c.b;
      }}

      starGeo.setAttribute('position', new THREE.BufferAttribute(starPositions, 3));
      starGeo.setAttribute('color', new THREE.BufferAttribute(starColors, 3));

      const starMat = new THREE.PointsMaterial({{
        size: 2.2,
        vertexColors: true,
        transparent: true,
        opacity: 0.65,
        blending: THREE.AdditiveBlending
      }});
      starField = new THREE.Points(starGeo, starMat);
      scene.add(starField);
    }}

    // =========================================================================
    // 4. VIEW GROUPS MANAGER (5 MULTI-DIMENSIONAL VIEWS)
    // =========================================================================
    const viewGroups = hasThree ? {{
      incident: new THREE.Group(),
      pipeline: new THREE.Group(),
      risk: new THREE.Group(),
      core: new THREE.Group(),
      loop: new THREE.Group()
    }} : {{
      incident: {{ visible: true }},
      pipeline: {{ visible: false }},
      risk: {{ visible: false }},
      core: {{ visible: false }},
      loop: {{ visible: false }}
    }};

    if (hasThree) {{
      Object.values(viewGroups).forEach(grp => scene.add(grp));
    }}

    let activeView = 'incident';
    const interactiveObjects = [];

    // Helper: Dynamic High-Res Text Sprite for 4K Billboard Labels
    function createTextSprite(text, color = '#f8fafc', badgeText = '') {{
      const canvas = document.createElement('canvas');
      canvas.width = 512;
      canvas.height = 128;
      const ctx = canvas.getContext('2d');

      ctx.clearRect(0, 0, 512, 128);
      ctx.font = 'bold 36px "Plus Jakarta Sans", sans-serif';
      ctx.textAlign = 'center';
      ctx.textBaseline = 'middle';

      // Subtle drop shadow
      ctx.shadowColor = 'rgba(0, 0, 0, 0.8)';
      ctx.shadowBlur = 8;
      ctx.fillStyle = color;
      ctx.fillText(text, 256, 48);

      if (badgeText) {{
        ctx.font = 'bold 22px "JetBrains Mono", monospace';
        ctx.fillStyle = '#94a3b8';
        ctx.fillText(badgeText, 256, 92);
      }}

      const texture = new THREE.CanvasTexture(canvas);
      texture.minFilter = THREE.LinearFilter;
      const spriteMat = new THREE.SpriteMaterial({{ map: texture, transparent: true }});
      const sprite = new THREE.Sprite(spriteMat);
      sprite.scale.set(40, 10, 1);
      return sprite;
    }}

    // =========================================================================
    // 5. VIEW 1: INCIDENT TOPOLOGY MESH & BLAST RADIUS ENGINE
    // =========================================================================
    const nodeMeshes = {{}};
    const packetSystems = [];
    let blastSphereMesh, blastWireframeMesh, shockwaveRing;

    function buildViewIncident() {{
      const grp = viewGroups.incident;

      // Tiered Platform Hologram Rings
      const tiers = [
        {{ name: "INGRESS / EDGE LAYER", y: 110, radius: 100, color: 0x00d2ff }},
        {{ name: "MICROSERVICES MESH", y: 25, radius: 210, color: 0x10b981 }},
        {{ name: "SESSION CACHE & QUEUES", y: -50, radius: 190, color: 0xf59e0b }},
        {{ name: "PERSISTENT DATA STORE", y: -120, radius: 180, color: 0x7928ca }}
      ];

      tiers.forEach(t => {{
        const ringGeo = new THREE.RingGeometry(t.radius - 1.5, t.radius, 64);
        const ringMat = new THREE.MeshBasicMaterial({{ color: t.color, side: THREE.DoubleSide, transparent: true, opacity: 0.2 }});
        const ring = new THREE.Mesh(ringGeo, ringMat);
        ring.rotation.x = Math.PI / 2;
        ring.position.y = t.y;
        grp.add(ring);

        // Tier label
        const tierSprite = createTextSprite(t.name, '#' + t.color.toString(16).padStart(6, '0'));
        tierSprite.position.set(-t.radius - 20, t.y, 0);
        tierSprite.scale.set(30, 7.5, 1);
        grp.add(tierSprite);
      }});

      // Build Topology Nodes
      clusterNodes.forEach(node => {{
        const nodeGrp = new THREE.Group();
        nodeGrp.position.set(node.position.x, node.position.y, node.position.z);

        let geo;
        let matColor = node.status === 'critical' ? 0xef4444 : (node.status === 'degraded' ? 0xf59e0b : 0x10b981);

        if (node.kind === 'database') {{
          // 3-Tier Cylindrical Database Stack
          geo = new THREE.CylinderGeometry(14, 14, 18, 32);
        }} else if (node.kind === 'cache') {{
          geo = new THREE.OctahedronGeometry(15, 0);
        }} else if (node.kind === 'queue') {{
          geo = new THREE.TorusGeometry(12, 4.5, 16, 32);
        }} else if (node.kind === 'gateway') {{
          geo = new THREE.ConeGeometry(16, 24, 4);
        }} else {{
          // Service
          geo = new THREE.IcosahedronGeometry(14, 1);
        }}

        const mat = new THREE.MeshStandardMaterial({{
          color: matColor,
          roughness: 0.25,
          metalness: 0.75,
          emissive: matColor,
          emissiveIntensity: node.status === 'critical' ? 0.7 : 0.4
        }});

        const mesh = new THREE.Mesh(geo, mat);
        mesh.userData = {{ nodeData: node, type: 'node' }};
        nodeGrp.add(mesh);
        interactiveObjects.push(mesh);
        nodeMeshes[node.id] = {{ group: nodeGrp, mesh: mesh, baseColor: matColor, node: node }};

        // Outer Hologram Orbit Ring
        const ringGeo = new THREE.RingGeometry(18, 19.5, 32);
        const ringMat = new THREE.MeshBasicMaterial({{ color: matColor, side: THREE.DoubleSide, transparent: true, opacity: 0.55 }});
        const orbitRing = new THREE.Mesh(ringGeo, ringMat);
        orbitRing.rotation.x = Math.PI / 2;
        nodeGrp.add(orbitRing);

        // Billboard Text Label
        const labelSprite = createTextSprite(node.name, '#f8fafc', node.kind.toUpperCase() + ' • ' + node.status.toUpperCase());
        labelSprite.position.set(0, 24, 0);
        nodeGrp.add(labelSprite);

        grp.add(nodeGrp);
      }});

      // Build Connecting Bezier Splines and Traffic Packets
      clusterEdges.forEach(edge => {{
        const srcNode = clusterNodes.find(n => n.id === edge.source);
        const tgtNode = clusterNodes.find(n => n.id === edge.target);
        if (!srcNode || !tgtNode) return;

        const p1 = new THREE.Vector3(srcNode.position.x, srcNode.position.y, srcNode.position.z);
        const p2 = new THREE.Vector3(tgtNode.position.x, tgtNode.position.y, tgtNode.position.z);
        const mid = new THREE.Vector3().addVectors(p1, p2).multiplyScalar(0.5);
        mid.y += 20; // Arched curve in 3D

        const curve = new THREE.QuadraticBezierCurve3(p1, mid, p2);
        const points = curve.getPoints(36);
        const curveGeo = new THREE.BufferGeometry().setFromPoints(points);

        const edgeColor = edge.healthy ? 0x00d2ff : (edge.latency_ms > 400 ? 0xef4444 : 0xf59e0b);
        const curveMat = new THREE.LineBasicMaterial({{ color: edgeColor, transparent: true, opacity: 0.45, linewidth: 2 }});
        const line = new THREE.Line(curveGeo, curveMat);
        grp.add(line);

        // Animated Traffic Packets
        const packetCount = Math.max(3, Math.floor(edge.traffic_rps / 25));
        for (let p = 0; p < packetCount; p++) {{
          const packetGeo = new THREE.SphereGeometry(2.4, 12, 12);
          const packetMat = new THREE.MeshBasicMaterial({{ color: edgeColor }});
          const packetMesh = new THREE.Mesh(packetGeo, packetMat);
          grp.add(packetMesh);

          packetSystems.push({{
            mesh: packetMesh,
            curve: curve,
            t: Math.random(),
            speed: (0.003 + (edge.traffic_rps * 0.00008)) * (edge.healthy ? 1.0 : 1.6)
          }});
        }}
      }});

      // Dynamic Expanding 3D Blast Radius Wireframe Sphere
      const rootNode = clusterNodes.find(n => n.id === blastReport.root_node_id) || clusterNodes[2];
      const rootPos = rootNode ? rootNode.position : {{ x: 120, y: 25, z: -40 }};

      const blastRadius = 38 + (blastReport.blast_radius_score * 120);

      // Inner translucent red core sphere
      const sphereGeo = new THREE.SphereGeometry(blastRadius, 32, 32);
      const sphereMat = new THREE.MeshBasicMaterial({{
        color: 0xff0055,
        transparent: true,
        opacity: 0.16,
        side: THREE.DoubleSide
      }});
      blastSphereMesh = new THREE.Mesh(sphereGeo, sphereMat);
      blastSphereMesh.position.set(rootPos.x, rootPos.y, rootPos.z);
      grp.add(blastSphereMesh);

      // Outer pulsing wireframe icosahedron
      const wireGeo = new THREE.IcosahedronGeometry(blastRadius * 1.05, 2);
      const wireMat = new THREE.MeshBasicMaterial({{
        color: 0xff0055,
        wireframe: true,
        transparent: true,
        opacity: 0.65
      }});
      blastWireframeMesh = new THREE.Mesh(wireGeo, wireMat);
      blastWireframeMesh.position.set(rootPos.x, rootPos.y, rootPos.z);
      grp.add(blastWireframeMesh);

      // Expanding Shockwave Ring
      const shockGeo = new THREE.RingGeometry(5, 12, 48);
      const shockMat = new THREE.MeshBasicMaterial({{ color: 0xff0055, side: THREE.DoubleSide, transparent: true, opacity: 0.85 }});
      shockwaveRing = new THREE.Mesh(shockGeo, shockMat);
      shockwaveRing.rotation.x = Math.PI / 2;
      shockwaveRing.position.set(rootPos.x, rootPos.y, rootPos.z);
      grp.add(shockwaveRing);
    }}

    // =========================================================================
    // 6. VIEW 2: 6-AGENT COUNCIL 3D ORCHESTRATION GRAPH
    // =========================================================================
    const councilAgents = [
      {{ id: "agent_1_rca", name: "Agent 1: Root Cause Analyzer", role: "AST & 4-Signal Multi-Convergence", latency: "0.2ms", color: 0x00d2ff, angle: 0 }},
      {{ id: "agent_2_topology", name: "Agent 2: 3D Topology Visualizer", role: "Blast Radius & Spatial Propagation", latency: "0.1ms", color: 0x10b981, angle: Math.PI / 3 }},
      {{ id: "agent_3_planner", name: "Agent 3: Remediation Planner", role: "Deterministic Unified Diff Patch", latency: "0.3ms", color: 0xf59e0b, angle: (2 * Math.PI) / 3 }},
      {{ id: "agent_5_guardian", name: "Agent 5: Safety Guardian", role: "HITL Risk Gate & Watchdog Failover", latency: "0.1ms", color: 0xef4444, angle: Math.PI }},
      {{ id: "agent_4_executor", name: "Agent 4: Sandboxed Executor", role: "Atomic Canary Apply & Rollback Verification", latency: "2.6s", color: 0x7928ca, angle: (4 * Math.PI) / 3 }},
      {{ id: "agent_6_evo", name: "Agent 6: Continuous Evolution", role: "Q-Learning Policy Bandit & Proactive DNA", latency: "0.4ms", color: 0xa855f7, angle: (5 * Math.PI) / 3 }}
    ];

    const pipelinePackets = [];

    function buildViewPipeline() {{
      const grp = viewGroups.pipeline;
      const radius = 170;

      // Central RAG Knowledge Hub & DNA Genesis Core
      const hubGrp = new THREE.Group();
      const hubGeo = new THREE.IcosahedronGeometry(26, 2);
      const hubMat = new THREE.MeshStandardMaterial({{
        color: 0x00d2ff,
        emissive: 0x00d2ff,
        emissiveIntensity: 0.6,
        roughness: 0.2,
        metalness: 0.8
      }});
      const hubMesh = new THREE.Mesh(hubGeo, hubMat);
      hubMesh.userData = {{
        nodeData: {{
          id: "hybrid_rag_hub",
          name: "Hybrid RAG Knowledge Hub",
          kind: "knowledge_core",
          status: "healthy",
          rps: 45.0,
          latency_ms: 1.2,
          error_rate: 0.0,
          details: "23,769 indexed resilience chunks + DNA Bare-Metal snapshot store."
        }},
        type: 'agent'
      }};
      hubGrp.add(hubMesh);
      interactiveObjects.push(hubMesh);

      const hubLabel = createTextSprite("HYBRID RAG CORE", "#00d2ff", "23,769 CHUNKS");
      hubLabel.position.set(0, 36, 0);
      hubGrp.add(hubLabel);
      grp.add(hubGrp);

      // Outer Orchestration Track Ring
      const trackGeo = new THREE.RingGeometry(radius - 1, radius + 1, 64);
      const trackMat = new THREE.MeshBasicMaterial({{ color: 0x00d2ff, side: THREE.DoubleSide, transparent: true, opacity: 0.25 }});
      const track = new THREE.Mesh(trackGeo, trackMat);
      track.rotation.x = Math.PI / 2;
      grp.add(track);

      // Build 6 Agent Stations
      const agentPositions = [];

      councilAgents.forEach(agent => {{
        const x = Math.cos(agent.angle) * radius;
        const z = Math.sin(agent.angle) * radius;
        agentPositions.push(new THREE.Vector3(x, 0, z));

        const agentGrp = new THREE.Group();
        agentGrp.position.set(x, 0, z);

        // Hexagonal Pedestal
        const pedGeo = new THREE.CylinderGeometry(20, 24, 8, 6);
        const pedMat = new THREE.MeshStandardMaterial({{ color: 0x161e31, roughness: 0.4, metalness: 0.8 }});
        const ped = new THREE.Mesh(pedGeo, pedMat);
        ped.position.y = -4;
        agentGrp.add(ped);

        // Agent Floating Polyhedron
        const bodyGeo = new THREE.DodecahedronGeometry(13, 0);
        const bodyMat = new THREE.MeshStandardMaterial({{
          color: agent.color,
          emissive: agent.color,
          emissiveIntensity: 0.5,
          roughness: 0.3
        }});
        const body = new THREE.Mesh(bodyGeo, bodyMat);
        body.position.y = 14;
        body.userData = {{
          nodeData: {{
            id: agent.id,
            name: agent.name,
            kind: "council_agent",
            status: "healthy",
            rps: 12.0,
            latency_ms: parseFloat(agent.latency) || 0.2,
            error_rate: 0.0,
            details: agent.role
          }},
          type: 'agent'
        }};
        agentGrp.add(body);
        interactiveObjects.push(body);

        // Agent Label
        const label = createTextSprite(agent.name.split(':')[0], '#' + agent.color.toString(16).padStart(6, '0'), agent.latency);
        label.position.set(0, 36, 0);
        agentGrp.add(label);

        // Beam to Center RAG Hub
        const beamGeo = new THREE.BufferGeometry().setFromPoints([new THREE.Vector3(0, 0, 0), new THREE.Vector3(-x, 0, -z)]);
        const beamMat = new THREE.LineBasicMaterial({{ color: agent.color, transparent: true, opacity: 0.35 }});
        const beam = new THREE.Line(beamGeo, beamMat);
        agentGrp.add(beam);

        grp.add(agentGrp);
      }});

      // Inter-Agent Orchestration Flow Pulses
      for (let i = 0; i < agentPositions.length; i++) {{
        const nextIdx = (i + 1) % agentPositions.length;
        const p1 = agentPositions[i];
        const p2 = agentPositions[nextIdx];
        const mid = new THREE.Vector3().addVectors(p1, p2).multiplyScalar(0.5);
        mid.y += 25;

        const curve = new THREE.QuadraticBezierCurve3(p1, mid, p2);
        const curvePoints = curve.getPoints(24);
        const curveGeo = new THREE.BufferGeometry().setFromPoints(curvePoints);
        const curveMat = new THREE.LineBasicMaterial({{ color: 0x00d2ff, transparent: true, opacity: 0.4 }});
        grp.add(new THREE.Line(curveGeo, curveMat));

        // Moving pulse packet
        const packetMesh = new THREE.Mesh(new THREE.SphereGeometry(2.5, 12, 12), new THREE.MeshBasicMaterial({{ color: 0x00f5d4 }}));
        grp.add(packetMesh);
        pipelinePackets.push({{ mesh: packetMesh, curve: curve, t: i / agentPositions.length, speed: 0.006 }});
      }}
    }}

    // =========================================================================
    // 7. VIEW 3: RISK-AWARE AUTONOMY TOWERS
    // =========================================================================
    function buildViewRisk() {{
      const grp = viewGroups.risk;

      const rawTier = (rcaData.suggested_risk_tier || "tier_2").toLowerCase();
      let activeTierIdx = 1;
      if (rawTier.includes("1") || rawTier.includes("read")) activeTierIdx = 0;
      else if (rawTier.includes("2") || rawTier.includes("config") || rawTier.includes("restart")) activeTierIdx = 1;
      else if (rawTier.includes("3") || rawTier.includes("patch") || rawTier.includes("ast") || rawTier.includes("code")) activeTierIdx = 2;
      else if (rawTier.includes("4") || rawTier.includes("failover") || rawTier.includes("critical") || rawTier.includes("destructive")) activeTierIdx = 3;

      const towers = [
        {{ tier: "TIER 1: READ-ONLY", height: 60, color: 0x00f5d4, x: -160, policy: "100% Autonomous (0ms HITL)", scope: "Telemetry poll, memory inspect", active: (activeTierIdx === 0) }},
        {{ tier: "TIER 2: CONFIG / SCALE", height: 100, color: 0x00d2ff, x: -50, policy: "Automated + Guardrail Bounds", scope: "Pool scale, cache reload", active: (activeTierIdx === 1) }},
        {{ tier: "TIER 3: AST CODE PATCH", height: 140, color: 0xf59e0b, x: 60, policy: "HITL Human-in-the-Loop Gate", scope: "Deterministic code fix, diff review", active: (activeTierIdx === 2) }},
        {{ tier: "TIER 4: DESTRUCTIVE / FAILOVER", height: 180, color: 0xff0055, x: 170, policy: "Dual Consensus + DNA Backup", scope: "DB failover, schema drop, full restore", active: (activeTierIdx === 3) }}
      ];

      towers.forEach(tw => {{
        const towerGrp = new THREE.Group();
        towerGrp.position.set(tw.x, 0, 0);

        // Base Pedestal
        const baseGeo = new THREE.BoxGeometry(46, 8, 46);
        const baseMat = new THREE.MeshStandardMaterial({{ color: 0x161e31, roughness: 0.4, metalness: 0.8 }});
        const base = new THREE.Mesh(baseGeo, baseMat);
        base.position.y = 4;
        towerGrp.add(base);

        // Glass Column Tower
        const colGeo = new THREE.BoxGeometry(32, tw.height, 32);
        const colMat = new THREE.MeshPhysicalMaterial({{
          color: tw.color,
          roughness: 0.1,
          transmission: 0.8,
          thickness: 1.5,
          transparent: true,
          opacity: 0.45,
          emissive: tw.color,
          emissiveIntensity: tw.active ? 0.45 : 0.2
        }});
        const col = new THREE.Mesh(colGeo, colMat);
        col.position.y = 8 + (tw.height / 2);
        col.userData = {{
          nodeData: {{
            id: tw.tier,
            name: tw.tier,
            kind: "autonomy_tower",
            status: tw.active ? "critical" : "healthy",
            rps: 0.0,
            latency_ms: 0.0,
            error_rate: 0.0,
            details: tw.policy + " — Scope: " + tw.scope
          }},
          type: 'tower'
        }};
        towerGrp.add(col);
        interactiveObjects.push(col);

        // Inner Vertical Laser Core
        const coreGeo = new THREE.CylinderGeometry(2, 2, tw.height, 16);
        const coreMat = new THREE.MeshBasicMaterial({{ color: tw.color }});
        const core = new THREE.Mesh(coreGeo, coreMat);
        core.position.y = 8 + (tw.height / 2);
        towerGrp.add(core);

        // Tower Header Label
        const label = createTextSprite(tw.tier, '#' + tw.color.toString(16).padStart(6, '0'), tw.policy);
        label.position.set(0, tw.height + 26, 0);
        towerGrp.add(label);

        // Active Incident Tier Halo
        if (tw.active) {{
          const beaconGeo = new THREE.RingGeometry(24, 27, 32);
          const beaconMat = new THREE.MeshBasicMaterial({{ color: 0x00d2ff, side: THREE.DoubleSide, transparent: true, opacity: 0.85 }});
          const beacon = new THREE.Mesh(beaconGeo, beaconMat);
          beacon.rotation.x = Math.PI / 2;
          beacon.position.y = tw.height + 12;
          towerGrp.add(beacon);
        }}

        grp.add(towerGrp);
      }});
    }}

    // =========================================================================
    // 8. VIEW 4: GYROSCOPIC DIGITAL TWIN HOLOGRAM
    // =========================================================================
    let gyroInnerCore, gyroRing1, gyroRing2, gyroRing3;
    let gyroMode = 'incident';
    const satellites = [];

    function buildViewCore() {{
      const grp = viewGroups.core;

      // Inner Pulsing Core Orb
      const coreGeo = new THREE.SphereGeometry(24, 32, 32);
      const coreMat = new THREE.MeshStandardMaterial({{
        color: 0xef4444,
        emissive: 0xef4444,
        emissiveIntensity: 0.8,
        roughness: 0.15,
        metalness: 0.85
      }});
      gyroInnerCore = new THREE.Mesh(coreGeo, coreMat);
      gyroInnerCore.userData = {{
        nodeData: {{
          id: "digital_twin_core",
          name: "Gyroscopic Digital Twin Core",
          kind: "digital_twin",
          status: "critical",
          rps: 240.0,
          latency_ms: 1.8,
          error_rate: 0.0,
          details: "Tri-axial spatial gyroscopic observer maintaining cluster equilibrium."
        }},
        type: 'core'
      }};
      grp.add(gyroInnerCore);
      interactiveObjects.push(gyroInnerCore);

      // Ring 1 (Inner X-Axis Gimbal)
      const r1Geo = new THREE.TorusGeometry(48, 1.4, 16, 100);
      const r1Mat = new THREE.MeshBasicMaterial({{ color: 0x00d2ff, wireframe: true }});
      gyroRing1 = new THREE.Mesh(r1Geo, r1Mat);
      grp.add(gyroRing1);

      // Ring 2 (Middle Y-Axis Gimbal)
      const r2Geo = new THREE.TorusGeometry(72, 1.6, 16, 100);
      const r2Mat = new THREE.MeshBasicMaterial({{ color: 0x7928ca, wireframe: true }});
      gyroRing2 = new THREE.Mesh(r2Geo, r2Mat);
      grp.add(gyroRing2);

      // Ring 3 (Outer Tilted Gimbal)
      const r3Geo = new THREE.TorusGeometry(98, 1.8, 16, 100);
      const r3Mat = new THREE.MeshBasicMaterial({{ color: 0xf59e0b, wireframe: true }});
      gyroRing3 = new THREE.Mesh(r3Geo, r3Mat);
      gyroRing3.rotation.x = Math.PI / 4;
      grp.add(gyroRing3);

      // 6 Orbiting Satellites
      for (let s = 0; s < 6; s++) {{
        const satMesh = new THREE.Mesh(
          new THREE.OctahedronGeometry(5, 0),
          new THREE.MeshStandardMaterial({{ color: 0x00f5d4, emissive: 0x00f5d4, emissiveIntensity: 0.6 }})
        );
        grp.add(satMesh);
        satellites.push({{
          mesh: satMesh,
          orbitRadius: 115 + (s * 8),
          speed: 0.015 + (s * 0.004),
          angle: (s * Math.PI) / 3,
          tilt: (s * 0.25)
        }});
      }}
    }}

    // =========================================================================
    // 9. VIEW 5: CLOSED-LOOP RELIABILITY LIFECYCLE CAROUSEL
    // =========================================================================
    const loopStages = [
      {{ num: "01", name: "Anomaly Ingestion", desc: "Passive SDK Sentry & OpenTelemetry Real-Time Interception", owner: "Embedded SDK" }},
      {{ num: "02", name: "Multi-Signal Convergence", desc: "4-Signal AST + Telemetry + Config + RAG Correlation", owner: "Agent 1: RCA" }},
      {{ num: "03", name: "Topological Propagation", desc: "BFS Cascading Dependency Blast Radius Calculation", owner: "Agent 2: Topology" }},
      {{ num: "04", name: "Blast Containment", desc: "Dynamic Circuit Breaking & Service Mesh Quarantining", owner: "Agent 2: Topology" }},
      {{ num: "05", name: "Risk Assessment", desc: "Autonomy Tier T1-T4 Classification & Safety Matrix", owner: "Agent 5: Guardian" }},
      {{ num: "06", name: "Unified Diff Synthesis", desc: "Deterministic Concrete AST Source Patch Generation", owner: "Agent 3: Planner" }},
      {{ num: "07", name: "Sandboxed Dry-Run", desc: "Syntax Compilation & Isolated Container Pre-Verification", owner: "Agent 4: Executor" }},
      {{ num: "08", name: "HITL Approval Gate", desc: "Human Authorization Checkpoint & Policy Bypass Guard", owner: "Agent 5: Guardian" }},
      {{ num: "09", name: "Canary Deployment", desc: "Atomic Hot-Patching with Cryptographic Commit Hash", owner: "Agent 4: Executor" }},
      {{ num: "10", name: "Health Probing", desc: "Synthetic Traffic Ingestion & Post-Healing Telemetry Gate", owner: "Agent 4: Executor" }},
      {{ num: "11", name: "Q-Learning Evolution", desc: "Contextual Bandit Reinforcement Learning Policy Update", owner: "Agent 6: EVO" }},
      {{ num: "12", name: "DNA Genesis Backup", desc: "Cryptographic Bare-Metal Resurrection Snapshot Creation", owner: "Genesis Capsule" }}
    ];

    let currentLoopStep = 2; // Default on step 3 (Topological)
    let loopGroupRotTarget = 0;
    const loopStageMeshes = [];

    function buildViewLoop() {{
      const grp = viewGroups.loop;
      const radius = 160;

      // Outer Ring Ribbon
      const ringGeo = new THREE.RingGeometry(radius - 2, radius + 2, 64);
      const ringMat = new THREE.MeshBasicMaterial({{ color: 0x00d2ff, side: THREE.DoubleSide, transparent: true, opacity: 0.3 }});
      const ring = new THREE.Mesh(ringGeo, ringMat);
      ring.rotation.x = Math.PI / 2;
      grp.add(ring);

      loopStages.forEach((stage, idx) => {{
        const angle = (idx / loopStages.length) * (Math.PI * 2);
        const x = Math.cos(angle) * radius;
        const z = Math.sin(angle) * radius;

        const stageGrp = new THREE.Group();
        stageGrp.position.set(x, 0, z);

        const nodeGeo = new THREE.IcosahedronGeometry(10, 0);
        const nodeMat = new THREE.MeshStandardMaterial({{
          color: idx === currentLoopStep ? 0x00f5d4 : 0x7928ca,
          emissive: idx === currentLoopStep ? 0x00f5d4 : 0x3b0764,
          emissiveIntensity: idx === currentLoopStep ? 0.7 : 0.3,
          roughness: 0.2
        }});
        const mesh = new THREE.Mesh(nodeGeo, nodeMat);
        mesh.userData = {{
          nodeData: {{
            id: "loop_stage_" + stage.num,
            name: stage.num + ". " + stage.name,
            kind: "reliability_stage",
            status: idx === currentLoopStep ? "critical" : "healthy",
            rps: 0.0,
            latency_ms: 0.0,
            error_rate: 0.0,
            details: stage.desc + " [Owner: " + stage.owner + "]"
          }},
          type: 'loop_stage',
          stageIdx: idx
        }};
        stageGrp.add(mesh);
        interactiveObjects.push(mesh);
        loopStageMeshes.push({{ group: stageGrp, mesh: mesh, baseMat: nodeMat }});

        // Stage Number Sprite
        const sprite = createTextSprite(stage.num, '#ffffff', stage.name);
        sprite.position.set(0, 20, 0);
        stageGrp.add(sprite);

        grp.add(stageGrp);
      }});
    }}

    // =========================================================================
    // 10. INITIALIZE ALL 5 VIEWS
    // =========================================================================
    if (hasThree) {{
      buildViewIncident();
      buildViewPipeline();
      buildViewRisk();
      buildViewCore();
      buildViewLoop();
    }}

    // Default view state: incident visible, others hidden
    function updateViewGroupVisibility() {{
      Object.keys(viewGroups).forEach(v => {{
        if (viewGroups[v] && typeof viewGroups[v].visible !== 'undefined') {{
          viewGroups[v].visible = (v === activeView);
        }}
      }});

      // Show/Hide contextual controls
      document.getElementById('hud-simulation').style.display = (activeView === 'incident') ? 'flex' : 'none';
      document.getElementById('hud-gyro-controls').style.display = (activeView === 'core') ? 'flex' : 'none';
      document.getElementById('hud-loop-controls').style.display = (activeView === 'loop') ? 'flex' : 'none';
    }}
    updateViewGroupVisibility();

    // =========================================================================
    // 11. SWITCH VIEW FUNCTION & VIEW METADATA
    // =========================================================================
    const viewMetadata = {{
      incident: {{
        title: "🚨 VIEW 1: INCIDENT CLUSTER MESH",
        desc: "Tiered 3D microservice topology with dynamic packet streams and real-time expanding blast radius shockwave.",
        camPos: {{ x: 0, y: 160, z: 360 }},
        lookAt: {{ x: 0, y: 0, z: 0 }}
      }},
      pipeline: {{
        title: "⚡ VIEW 2: 6-AGENT RESILIENCE COUNCIL",
        desc: "Autonomous multi-agent orchestration nexus linking RCA, Topology, Planner, Guardian, Executor, and EVO.",
        camPos: {{ x: 0, y: 240, z: 280 }},
        lookAt: {{ x: 0, y: 10, z: 0 }}
      }},
      risk: {{
        title: "📊 VIEW 3: RISK-AWARE AUTONOMY TOWERS",
        desc: "Tiered safety architecture: T1 (0ms Read-Only) to T4 (Dual Consensus & Bare-Metal DNA Snapshot).",
        camPos: {{ x: 0, y: 100, z: 380 }},
        lookAt: {{ x: 0, y: 60, z: 0 }}
      }},
      core: {{
        title: "🔮 VIEW 4: GYROSCOPIC DIGITAL TWIN",
        desc: "Tri-axial gyroscopic gimbal hologram maintaining spatial telemetry equilibrium with orbiting agent satellites.",
        camPos: {{ x: 0, y: 40, z: 260 }},
        lookAt: {{ x: 0, y: 0, z: 0 }}
      }},
      loop: {{
        title: "🔄 VIEW 5: 12-STEP RELIABILITY LIFECYCLE",
        desc: "Autonomous closed-loop carousel: from passive anomaly ingestion to bare-metal DNA genesis restoration.",
        camPos: {{ x: 0, y: 200, z: 300 }},
        lookAt: {{ x: 0, y: 0, z: 0 }}
      }}
    }};

    function switchView(viewName) {{
      if (!viewGroups[viewName]) return;
      activeView = viewName;

      // Pause incident simulation playback if switching to a different view
      if (activeView !== 'incident' && isSimPlaying) {{
        toggleSimPlayback();
      }}

      // Update button highlights
      document.querySelectorAll('.view-btn').forEach(btn => btn.classList.remove('active'));
      const activeBtn = document.getElementById('btn-view-' + viewName);
      if (activeBtn) activeBtn.classList.add('active');

      // Update HUD narrative
      const meta = viewMetadata[viewName];
      document.getElementById('view-legend-title').textContent = meta.title;
      document.getElementById('view-legend-desc').textContent = meta.desc;

      // Animate Camera to Viewpoint
      if (hasThree && typeof targetCameraPos.set === 'function') {{
        targetCameraPos.set(meta.camPos.x, meta.camPos.y, meta.camPos.z);
        targetCameraLookAt.set(meta.lookAt.x, meta.lookAt.y, meta.lookAt.z);
        isCameraAnimating = true;
      }}
      isCameraAnimating = true;

      updateViewGroupVisibility();
    }}

    // =========================================================================
    // 12. INCIDENT SIMULATION PLAYBACK CONTROLLER (VIEW 1)
    // =========================================================================
    let currentSimStep = 2; // Default: Cascading failure peak
    let isSimPlaying = false;
    let simTimer = null;

    const activeIncidentId = blastReport.incident_id || "INC-8002";
    const activeRootNode = blastReport.root_node_id || "payment_service";
    const activeScore = (typeof blastReport.blast_radius_score === 'number') ? blastReport.blast_radius_score : 0.429;
    const activeTargetFile = (rcaData.target_file ? rcaData.target_file.split('/').pop() : 'config.py');
    const activeLineNumber = rcaData.line_number || 3;
    const activeCause = rcaData.primary_cause || "Database connection pool starvation";
    const activeRemediation = rcaData.remediation_suggestion || "Expand POOL_SIZE from 2 to 10";

    const simStepData = [
      {{
        name: "1. Baseline Nominal",
        narrative: "Nominal baseline: all cluster services operating within healthy thresholds. 0.0% blast propagation.",
        status: "nominal",
        statusText: "NOMINAL STATE",
        blastScore: 0.0,
        rootStatus: "healthy",
        downstreamStatus: "healthy",
        rps: 85.0,
        latency: 18.6
      }},
      {{
        name: "2. Concurrency Spike",
        narrative: `Surge anomaly: Elevated concurrency on ${{activeRootNode}}. Initial degradation threshold warning.`,
        status: "incident",
        statusText: "SURGE WARNING",
        blastScore: Math.round(activeScore * 0.35 * 1000) / 1000,
        rootStatus: "degraded",
        downstreamStatus: "healthy",
        rps: 160.0,
        latency: 185.0
      }},
      {{
        name: "3. Cascade & Blast",
        narrative: `Incident active: ${{activeCause}} at ${{activeRootNode}}. Cascading blast radius ${{(activeScore * 100).toFixed(1)}}%.`,
        status: "incident",
        statusText: "CRITICAL INCIDENT",
        blastScore: activeScore,
        rootStatus: "critical",
        downstreamStatus: "degraded",
        rps: 85.0,
        latency: 1450.0
      }},
      {{
        name: "4. Council Mitigation",
        narrative: `Agent 1 diagnosed ${{activeTargetFile}}:${{activeLineNumber}}. Agent 3 synthesized patch (${{activeRemediation}}). Sandboxing.`,
        status: "recovering",
        statusText: "COUNCIL MITIGATION",
        blastScore: Math.round(activeScore * 0.45 * 1000) / 1000,
        rootStatus: "degraded",
        downstreamStatus: "degraded",
        rps: 85.0,
        latency: 320.0
      }},
      {{
        name: "5. Genesis Restored",
        narrative: `Atomic patch verified and committed. Root node ${{activeRootNode}} restored; latency normalized to 1.8ms.`,
        status: "nominal",
        statusText: "HEALTHY (RESTORED)",
        blastScore: 0.0,
        rootStatus: "healthy",
        downstreamStatus: "healthy",
        rps: 85.0,
        latency: 1.8
      }}
    ];

    function setSimStep(stepIdx) {{
      currentSimStep = Math.max(0, Math.min(4, stepIdx));
      const data = simStepData[currentSimStep];

      // Update Sim UI Scrubber
      for (let i = 0; i < 5; i++) {{
        const btn = document.getElementById('step-btn-' + i);
        if (btn) btn.classList.toggle('active', i === currentSimStep);
      }}

      document.getElementById('sim-status-badge').textContent = 'STAGE ' + (currentSimStep + 1) + ': ' + data.name.toUpperCase();
      document.getElementById('sim-narrative-text').textContent = data.narrative;

      // Update Live Status Pill
      const pill = document.getElementById('live-status-pill');
      const pillText = document.getElementById('live-status-text');
      if (pill) pill.className = 'status-pill ' + data.status;
      if (pillText) pillText.textContent = data.statusText;

      // Update Left Quick Stats HUD
      const blastScoreEl = document.getElementById('hud-blast-score');
      const gaugeTextEl = document.getElementById('hud-gauge-text');
      const gaugeBarEl = document.getElementById('hud-gauge-bar');
      const latencyEl = document.getElementById('hud-mesh-latency');

      if (blastScoreEl) blastScoreEl.textContent = (data.blastScore * 100).toFixed(1) + '%';
      if (gaugeTextEl) gaugeTextEl.textContent = (data.blastScore * 100).toFixed(1) + '%';
      if (gaugeBarEl) gaugeBarEl.style.width = Math.min(100, (data.blastScore * 100)) + '%';
      if (latencyEl) latencyEl.textContent = data.latency + ' ms';

      // Update 3D Visualizer Nodes and Blast Sphere
      if (typeof nodeMeshes !== 'undefined') {{
        const rootEntry = nodeMeshes[blastReport.root_node_id];
        if (rootEntry && rootEntry.mesh && rootEntry.mesh.material) {{
          const c = data.rootStatus === 'critical' ? 0xef4444 : (data.rootStatus === 'degraded' ? 0xf59e0b : 0x10b981);
          rootEntry.mesh.material.color.setHex(c);
          rootEntry.mesh.material.emissive.setHex(c);
        }}

        (blastReport.impacted_node_ids || []).forEach(impId => {{
          const impEntry = nodeMeshes[impId];
          if (impEntry && impEntry.mesh && impEntry.mesh.material) {{
            const c = data.downstreamStatus === 'critical' ? 0xef4444 : (data.downstreamStatus === 'degraded' ? 0xf59e0b : 0x10b981);
            impEntry.mesh.material.color.setHex(c);
            impEntry.mesh.material.emissive.setHex(c);
          }}
        }});

        // Scale Blast Sphere dynamically
        if (blastSphereMesh && blastWireframeMesh) {{
          const maxScore = Math.max(activeScore, 0.01);
          const targetScale = data.blastScore > 0 ? Math.max(0.15, data.blastScore / maxScore) : 0.001;
          blastSphereMesh.scale.set(targetScale, targetScale, targetScale);
          blastWireframeMesh.scale.set(targetScale, targetScale, targetScale);
          blastSphereMesh.visible = (data.blastScore > 0);
          blastWireframeMesh.visible = (data.blastScore > 0);
          if (shockwaveRing) shockwaveRing.visible = (data.blastScore > 0);
        }}
      }}
    }}

    function stepSimulation(delta) {{
      let next = currentSimStep + delta;
      if (next > 4) next = 0;
      if (next < 0) next = 4;
      setSimStep(next);
    }}

    function toggleSimPlayback() {{
      isSimPlaying = !isSimPlaying;
      const playBtn = document.getElementById('btn-sim-play');
      if (isSimPlaying) {{
        playBtn.textContent = '❚❚ Pause';
        simTimer = setInterval(() => stepSimulation(1), 4500);
      }} else {{
        playBtn.textContent = '▶ Play';
        clearInterval(simTimer);
      }}
    }}

    // =========================================================================
    // 13. GYRO MODE & LIFECYCLE CAROUSEL HANDLERS
    // =========================================================================
    function setGyroMode(mode) {{
      gyroMode = mode;
      document.querySelectorAll('.gyro-mode-btn').forEach(btn => btn.classList.remove('active'));
      const btn = document.getElementById('gyro-btn-' + mode);
      if (btn) btn.classList.add('active');

      if (!gyroInnerCore) return;
      if (mode === 'calm') {{
        gyroInnerCore.material.color.setHex(0x00f5d4);
        gyroInnerCore.material.emissive.setHex(0x00f5d4);
      }} else if (mode === 'incident') {{
        gyroInnerCore.material.color.setHex(0xef4444);
        gyroInnerCore.material.emissive.setHex(0xef4444);
      }} else if (mode === 'recovering') {{
        gyroInnerCore.material.color.setHex(0x00d2ff);
        gyroInnerCore.material.emissive.setHex(0x00d2ff);
      }}
    }}

    function stepLoopStage(delta) {{
      currentLoopStep = (currentLoopStep + delta + loopStages.length) % loopStages.length;
      const stage = loopStages[currentLoopStep];

      document.getElementById('loop-stage-title').textContent = stage.num + '. ' + stage.name;
      document.getElementById('loop-stage-desc').textContent = stage.desc + ' — [Owner: ' + stage.owner + ']';

      // Rotate Carousel group to front
      const targetAngle = -(currentLoopStep / loopStages.length) * (Math.PI * 2);
      loopGroupRotTarget = targetAngle;

      loopStageMeshes.forEach((item, idx) => {{
        const isAct = (idx === currentLoopStep);
        item.mesh.material.color.setHex(isAct ? 0x00f5d4 : 0x7928ca);
        item.mesh.material.emissive.setHex(isAct ? 0x00f5d4 : 0x3b0764);
      }});
    }}

    // =========================================================================
    // 14. RAYCASTING, HOVER & NODE INSPECTION DRAWER
    // =========================================================================
    const raycaster = hasThree ? new THREE.Raycaster() : null;
    const mouse = hasThree ? new THREE.Vector2() : null;
    let hoveredMesh = null;
    const tooltip = document.getElementById('hover-tooltip');

    window.addEventListener('mousemove', (e) => {{
      if (!hasThree || !raycaster || !mouse || !camera) return;
      mouse.x = (e.clientX / window.innerWidth) * 2 - 1;
      mouse.y = -(e.clientY / window.innerHeight) * 2 + 1;

      raycaster.setFromCamera(mouse, camera);
      const intersects = raycaster.intersectObjects(interactiveObjects, false);

      if (intersects.length > 0) {{
        const first = intersects[0].object;
        if (hoveredMesh !== first) {{
          if (hoveredMesh && hoveredMesh.scale) hoveredMesh.scale.set(1, 1, 1);
          hoveredMesh = first;
          hoveredMesh.scale.set(1.15, 1.15, 1.15);
          document.body.style.cursor = 'pointer';
        }}
        const d = hoveredMesh.userData.nodeData;
        if (d) {{
          tooltip.style.display = 'block';
          tooltip.style.left = e.clientX + 'px';
          tooltip.style.top = e.clientY + 'px';
          tooltip.textContent = d.name + ' [' + d.kind.toUpperCase() + ']';
        }}
      }} else {{
        if (hoveredMesh && hoveredMesh.scale) hoveredMesh.scale.set(1, 1, 1);
        hoveredMesh = null;
        document.body.style.cursor = 'default';
        tooltip.style.display = 'none';
      }}
    }});

    window.addEventListener('click', (e) => {{
      if (!hasThree || !raycaster || !mouse || !camera) return;
      // Ignore clicks on HUD panels
      if (e.target.closest('.glass-hud') || e.target.closest('.search-results-dropdown') || e.target.closest('.gyro-mode-bar')) return;

      raycaster.setFromCamera(mouse, camera);
      const intersects = raycaster.intersectObjects(interactiveObjects, false);
      if (intersects.length > 0) {{
        const target = intersects[0].object;
        const nodeData = target.userData.nodeData;
        if (nodeData) openInspector(nodeData, target);
      }}
    }});

    function openInspector(node, mesh) {{
      const drawer = document.getElementById('inspector-drawer');
      drawer.classList.add('open');

      document.getElementById('inspect-title').textContent = node.name || node.id;
      document.getElementById('inspect-kind').textContent = (node.kind || 'service').toUpperCase();

      const stBadge = document.getElementById('inspect-status-badge');
      const isCritical = node.status === 'critical';
      const isDegraded = node.status === 'degraded';
      stBadge.textContent = (node.status || 'healthy').toUpperCase();
      stBadge.style.background = isCritical ? '#ef4444' : (isDegraded ? '#f59e0b' : '#10b981');

      document.getElementById('inspect-rps').innerHTML = (node.rps || 85.0).toFixed(1) + ' <span style="font-size:0.65rem; color:var(--text-muted);">RPS</span>';
      document.getElementById('inspect-latency').innerHTML = (node.latency_ms || 18.6).toFixed(1) + ' <span style="font-size:0.65rem; color:var(--text-muted);">ms</span>';

      let poolVal = 'Nominal Headroom';
      let blastDesc = '';
      let blastBarPct = 0;

      if (node.id === blastReport.root_node_id) {{
        poolVal = (node.kind === 'database' || node.id.includes('payment') || node.id.includes('db')) ? '10 / 2 (Exhausted)' : 'Capacity Saturated';
        blastDesc = 'Primary root cause: ' + (blastReport.estimated_user_impact || (activeCause + ' affecting cluster mesh.'));
        blastBarPct = 100;
      }} else if ((blastReport.impacted_node_ids || []).includes(node.id)) {{
        poolVal = 'Throughput Constrained';
        blastDesc = 'Cascading failure propagation from root component ' + blastReport.root_node_id + '.';
        blastBarPct = Math.round((blastReport.blast_radius_score || 0.5) * 100);
      }} else if (node.kind === 'council_agent') {{
        poolVal = 'Council Active';
        blastDesc = 'Agent Council Role: ' + (node.details || node.name);
        blastBarPct = 0;
      }} else if (node.kind === 'autonomy_tower') {{
        poolVal = 'Safety Guardrail';
        blastDesc = node.details || 'Autonomy policy tier enforcement';
        blastBarPct = node.status === 'critical' ? 100 : 0;
      }} else if (node.kind === 'reliability_stage') {{
        poolVal = 'Lifecycle Stage';
        blastDesc = node.details || 'Closed-loop verification step';
        blastBarPct = node.status === 'critical' ? 100 : 0;
      }} else {{
        poolVal = 'Nominal Operational';
        blastDesc = 'Service functioning within nominal telemetry bounds and zero error propagation.';
        blastBarPct = 0;
      }}

      document.getElementById('inspect-pool').textContent = poolVal;
      document.getElementById('inspect-error-rate').textContent = (node.error_rate || (isCritical ? 80.0 : (isDegraded ? 22.0 : 0.0))).toFixed(1) + '%';
      document.getElementById('inspect-blast-desc').textContent = blastDesc;
      document.getElementById('inspect-blast-bar').style.width = blastBarPct + '%';

      // Upstream & Downstream Pills
      const upList = document.getElementById('inspect-upstream-list');
      const downList = document.getElementById('inspect-downstream-list');
      upList.innerHTML = '';
      downList.innerHTML = '';

      const upstream = clusterEdges.filter(e => e.target === node.id).map(e => e.source);
      const downstream = clusterEdges.filter(e => e.source === node.id).map(e => e.target);

      if (upstream.length === 0) {{
        upList.innerHTML = '<span style="font-size:0.68rem; color:var(--text-muted);">' + (node.kind === 'council_agent' ? 'Council Inbound Bus' : 'None (Edge Root)') + '</span>';
      }} else {{
        upstream.forEach(u => {{
          const pill = document.createElement('span');
          pill.className = 'dep-pill';
          pill.textContent = u;
          pill.onclick = () => focusNodeById(u);
          upList.appendChild(pill);
        }});
      }}

      if (downstream.length === 0) {{
        downList.innerHTML = '<span style="font-size:0.68rem; color:var(--text-muted);">' + (node.kind === 'council_agent' ? 'Council Outbound Bus' : 'None (Leaf Node)') + '</span>';
      }} else {{
        downstream.forEach(d => {{
          const pill = document.createElement('span');
          pill.className = 'dep-pill';
          pill.textContent = d;
          pill.onclick = () => focusNodeById(d);
          downList.appendChild(pill);
        }});
      }}

      // RCA Details
      document.getElementById('inspect-rca-summary').textContent = (node.kind === 'council_agent' || node.kind === 'autonomy_tower') ? (node.details || rcaData.executive_summary) : rcaData.executive_summary;
      document.getElementById('inspect-ast-pointer').textContent = activeTargetFile + ':' + activeLineNumber;
      document.getElementById('inspect-confidence').textContent = 'Confidence: ' + ((rcaData.overall_confidence || 0.9) * 100).toFixed(1) + '%';

      // Smooth camera pan to focus on node
      if (mesh && typeof THREE !== 'undefined' && typeof isCameraAnimating !== 'undefined') {{
        const worldPos = new THREE.Vector3();
        mesh.getWorldPosition(worldPos);
        targetCameraLookAt.copy(worldPos);
        targetCameraPos.set(worldPos.x + 30, worldPos.y + 45, worldPos.z + 100);
        isCameraAnimating = true;
      }}
    }}

    function closeInspector() {{
      document.getElementById('inspector-drawer').classList.remove('open');
    }}

    function focusNodeById(nodeId) {{
      if (activeView !== 'incident') {{
        switchView('incident');
      }}
      setTimeout(() => {{
        const entry = (typeof nodeMeshes !== 'undefined') ? nodeMeshes[nodeId] : null;
        if (entry) {{
          openInspector(entry.node, entry.mesh);
        }} else {{
          const fallbackNode = clusterNodes.find(n => n.id === nodeId);
          if (fallbackNode) openInspector(fallbackNode);
        }}
      }}, 60);
    }}

    // =========================================================================
    // 15. GLOBAL SEARCH IMPLEMENTATION
    // =========================================================================
    const searchInput = document.getElementById('global-search');
    const searchDropdown = document.getElementById('search-dropdown');

    searchInput.addEventListener('input', (e) => {{
      const q = e.target.value.toLowerCase().trim();
      if (!q) {{
        searchDropdown.style.display = 'none';
        return;
      }}

      searchDropdown.innerHTML = '';
      const matches = [];

      clusterNodes.forEach(n => {{
        if (n.name.toLowerCase().includes(q) || n.id.toLowerCase().includes(q)) {{
          matches.push({{ name: n.name, id: n.id, kind: n.kind, status: n.status, type: 'node' }});
        }}
      }});

      councilAgents.forEach(a => {{
        if (a.name.toLowerCase().includes(q) || a.role.toLowerCase().includes(q)) {{
          matches.push({{ name: a.name, id: a.id, kind: 'agent', status: 'healthy', type: 'agent' }});
        }}
      }});

      if (matches.length === 0) {{
        searchDropdown.innerHTML = '<div style="padding:10px; font-size:0.75rem; color:var(--text-muted);">No matching nodes or agents</div>';
      }} else {{
        matches.slice(0, 6).forEach(m => {{
          const item = document.createElement('div');
          item.className = 'search-item';
          item.innerHTML = `<span><strong>${{m.name}}</strong> <span style="font-size:0.65rem; color:var(--text-muted);">(${{m.kind}})</span></span><span style="font-size:0.65rem; color:${{m.status === 'critical' ? '#ef4444' : '#10b981'}};">● ${{m.status}}</span>`;
          item.onclick = () => {{
            searchDropdown.style.display = 'none';
            searchInput.value = '';
            if (m.type === 'node') {{
              switchView('incident');
              focusNodeById(m.id);
            }} else {{
              switchView('pipeline');
            }}
          }};
          searchDropdown.appendChild(item);
        }});
      }}
      searchDropdown.style.display = 'block';
    }});

    // =========================================================================
    // 16. KEYBOARD SHORTCUTS
    // =========================================================================
    window.addEventListener('keydown', (e) => {{
      if (document.activeElement === searchInput) {{
        if (e.key === 'Escape') {{
          searchInput.blur();
          searchDropdown.style.display = 'none';
        }}
        return;
      }}

      if (e.key === '1') switchView('incident');
      if (e.key === '2') switchView('pipeline');
      if (e.key === '3') switchView('risk');
      if (e.key === '4') switchView('core');
      if (e.key === '5') switchView('loop');
      if (e.key === '/') {{
        e.preventDefault();
        searchInput.focus();
      }}
      if (e.key === 'Escape') {{
        closeInspector();
        resetCamera();
      }}
      if (e.key === ' ') {{
        if (document.activeElement && (document.activeElement.tagName === 'BUTTON' || document.activeElement.tagName === 'INPUT')) return;
        e.preventDefault();
        if (activeView === 'incident') toggleSimPlayback();
        else toggleAutoRotate();
      }}
      if (e.key === 'r' || e.key === 'R') {{
        toggleAutoRotate();
      }}
    }});

    // Camera Reset & Controls
    function resetCamera() {{
      const meta = viewMetadata[activeView] || viewMetadata.incident;
      if (typeof targetCameraPos !== 'undefined' && targetCameraPos && meta && typeof targetCameraPos.copy === 'function') {{
        targetCameraPos.copy(meta.camPos);
        targetCameraLookAt.copy(meta.lookAt);
        isCameraAnimating = true;
      }}
    }}

    let autoRotate = false;
    function toggleAutoRotate() {{
      autoRotate = !autoRotate;
      if (typeof controls !== 'undefined' && controls) {{
        controls.autoRotate = autoRotate;
        controls.autoRotateSpeed = 1.2;
      }}
      const btn = document.getElementById('btn-auto-rotate');
      if (btn) btn.style.color = autoRotate ? 'var(--neon-cyan)' : 'var(--text-secondary)';
    }}

    function toggleFullscreen() {{
      if (!document.fullscreenElement) {{
        document.documentElement.requestFullscreen().catch(() => {{}});
      }} else {{
        if (document.exitFullscreen) document.exitFullscreen();
      }}
    }}

    // Dynamic Window Resize Handler
    window.addEventListener('resize', () => {{
      width = window.innerWidth;
      height = window.innerHeight;
      if (typeof camera !== 'undefined' && camera && typeof renderer !== 'undefined' && renderer) {{
        camera.aspect = width / height;
        camera.updateProjectionMatrix();
        renderer.setSize(width, height);
        renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2));
      }}
    }});

    // =========================================================================
    // 2D SVG FALLBACK ENGINE (AIR-GAPPED & OFFLINE RESILIENCE)
    // =========================================================================
    function renderSvgFallback() {{
      const offlineBadge = document.getElementById('offline-badge');
      if (offlineBadge) offlineBadge.style.display = 'inline-block';

      const canvasContainer = document.getElementById('canvas-container');
      if (!canvasContainer) return;

      let svgHtml = `
      <svg id="fallback-svg" width="100%" height="100%" viewBox="0 0 1200 800" style="background:#070a13; display:block; user-select:none;">
        <defs>
          <filter id="fallback-glow" x="-30%" y="-30%" width="160%" height="160%">
            <feGaussianBlur stdDeviation="5" result="blur" />
            <feMerge>
              <feMergeNode in="blur"/>
              <feMergeNode in="SourceGraphic"/>
            </feMerge>
          </filter>
        </defs>

        <!-- Tier Grid Bands -->
        <g opacity="0.2">
          <line x1="80" y1="180" x2="1120" y2="180" stroke="#00d2ff" stroke-width="1.5" stroke-dasharray="8 6"/>
          <line x1="80" y1="360" x2="1120" y2="360" stroke="#10b981" stroke-width="1.5" stroke-dasharray="8 6"/>
          <line x1="80" y1="520" x2="1120" y2="520" stroke="#f59e0b" stroke-width="1.5" stroke-dasharray="8 6"/>
          <line x1="80" y1="680" x2="1120" y2="680" stroke="#7928ca" stroke-width="1.5" stroke-dasharray="8 6"/>
        </g>
        <text x="90" y="170" fill="#00d2ff" font-size="12" font-weight="800" font-family="'JetBrains Mono', monospace">TIER 1: INGRESS / API GATEWAY</text>
        <text x="90" y="350" fill="#10b981" font-size="12" font-weight="800" font-family="'JetBrains Mono', monospace">TIER 2: MICROSERVICES MESH</text>
        <text x="90" y="510" fill="#f59e0b" font-size="12" font-weight="800" font-family="'JetBrains Mono', monospace">TIER 3: QUEUES & CACHE</text>
        <text x="90" y="670" fill="#7928ca" font-size="12" font-weight="800" font-family="'JetBrains Mono', monospace">TIER 4: PERSISTENT DATABASE</text>
      `;

      // Draw Edges
      clusterEdges.forEach(e => {{
        const src = clusterNodes.find(n => n.id === e.source);
        const tgt = clusterNodes.find(n => n.id === e.target);
        if (src && tgt) {{
          const sx = 600 + (src.position.x * 2.8);
          const sy = 380 - (src.position.y * 2.2);
          const tx = 600 + (tgt.position.x * 2.8);
          const ty = 380 - (tgt.position.y * 2.2);
          const strokeCol = e.healthy ? '#00d2ff' : '#ef4444';
          const strokeWidth = e.healthy ? 2 : 3;
          svgHtml += `<line x1="${{sx}}" y1="${{sy}}" x2="${{tx}}" y2="${{ty}}" stroke="${{strokeCol}}" stroke-width="${{strokeWidth}}" opacity="0.6"/>`;
        }}
      }});

      // Draw Blast Radius Circle centered on root node
      const rootNode = clusterNodes.find(n => n.id === blastReport.root_node_id) || clusterNodes[2];
      if (rootNode) {{
        const rx = 600 + (rootNode.position.x * 2.8);
        const ry = 380 - (rootNode.position.y * 2.2);
        const bRadius = 50 + (((blastReport.blast_radius_score || 0.4)) * 160);
        svgHtml += `<circle cx="${{rx}}" cy="${{ry}}" r="${{bRadius}}" fill="rgba(239, 68, 68, 0.16)" stroke="#ef4444" stroke-width="2" stroke-dasharray="8 6" filter="url(#fallback-glow)"/>`;
      }}

      // Draw Nodes
      clusterNodes.forEach(node => {{
        const nx = 600 + (node.position.x * 2.8);
        const ny = 380 - (node.position.y * 2.2);
        const isRoot = node.id === blastReport.root_node_id;
        const isImp = (blastReport.impacted_node_ids || []).includes(node.id);
        const nodeCol = isRoot ? '#ef4444' : (isImp ? '#f59e0b' : '#10b981');

        svgHtml += `
        <g style="cursor:pointer;" onclick="focusNodeById('${{node.id}}')">
          <circle cx="${{nx}}" cy="${{ny}}" r="26" fill="${{nodeCol}}" fill-opacity="0.22" stroke="${{nodeCol}}" stroke-width="2.5" filter="url(#fallback-glow)"/>
          <circle cx="${{nx}}" cy="${{ny}}" r="12" fill="${{nodeCol}}"/>
          <text x="${{nx}}" y="${{ny + 44}}" fill="#f8fafc" font-size="12" font-weight="700" text-anchor="middle" font-family="'Plus Jakarta Sans', sans-serif">${{node.name}}</text>
          <text x="${{nx}}" y="${{ny + 58}}" fill="#94a3b8" font-size="10" font-family="'JetBrains Mono', monospace" text-anchor="middle">${{node.kind.toUpperCase()}} • ${{node.status.toUpperCase()}}</text>
        </g>`;
      }});

      svgHtml += `</svg>`;
      canvasContainer.innerHTML = svgHtml;
    }}

    // Populate Initial Left Stats HUD
    document.getElementById('hud-root-node').textContent = blastReport.root_node_id;
    document.getElementById('hud-blast-score').textContent = (blastReport.blast_radius_score * 100).toFixed(1) + '%';
    document.getElementById('hud-gauge-text').textContent = (blastReport.blast_radius_score * 100).toFixed(1) + '%';
    document.getElementById('hud-gauge-bar').style.width = (blastReport.blast_radius_score * 100) + '%';
    document.getElementById('hud-impacted-count').textContent = blastReport.impacted_node_ids.length + ' downstream';
    document.getElementById('topo-incident-id').textContent = blastReport.incident_id || 'INC-8002';

    // Set initial simulation stage 3
    setSimStep(2);

    // =========================================================================
    // 17. MAIN 60 FPS ANIMATION LOOP
    // =========================================================================
    const clock = hasThree ? new THREE.Clock() : null;

    function animate() {{
      requestAnimationFrame(animate);

      const delta = clock.getDelta();
      const time = clock.getElapsedTime();

      // Camera Smooth Lerp Transition
      if (isCameraAnimating) {{
        camera.position.lerp(targetCameraPos, 0.08);
        controls.target.lerp(targetCameraLookAt, 0.08);
        if (camera.position.distanceTo(targetCameraPos) < 1.0) {{
          camera.position.copy(targetCameraPos);
          controls.target.copy(targetCameraLookAt);
          isCameraAnimating = false;
        }}
      }}

      controls.update();

      // Rotate Starfield Background
      starField.rotation.y = time * 0.02;

      // View 1 Animations: Packets & Blast Pulse
      if (viewGroups.incident.visible) {{
        // Animate traffic packets along curves
        packetSystems.forEach(p => {{
          p.t += p.speed;
          if (p.t > 1.0) p.t = 0.0;
          const pos = p.curve.getPoint(p.t);
          p.mesh.position.copy(pos);
        }});

        // Pulse Critical Blast Radius Sphere
        if (blastWireframeMesh && blastSphereMesh) {{
          const pulse = 1.0 + (0.05 * Math.sin(time * 3.5));
          blastWireframeMesh.rotation.y = time * 0.15;
          blastWireframeMesh.rotation.z = time * 0.08;
          blastSphereMesh.scale.set(pulse, pulse, pulse);
        }}

        // Expand Shockwave Ring
        if (shockwaveRing && shockwaveRing.visible) {{
          const ringT = (time * 0.8) % 1.0;
          const ringScale = 1.0 + (ringT * 12.0);
          shockwaveRing.scale.set(ringScale, ringScale, ringScale);
          shockwaveRing.material.opacity = (1.0 - ringT) * 0.75;
        }}

        // Critical Node Throbbing Scale
        const rootEntry = nodeMeshes[blastReport.root_node_id];
        if (rootEntry && rootEntry.mesh) {{
          const s = 1.0 + (0.08 * Math.sin(time * 5.0));
          rootEntry.mesh.scale.set(s, s, s);
        }}
      }}

      // View 2 Animations: Pipeline Council Data Pulses
      if (viewGroups.pipeline.visible) {{
        pipelinePackets.forEach(p => {{
          p.t += p.speed;
          if (p.t > 1.0) p.t = 0.0;
          p.mesh.position.copy(p.curve.getPoint(p.t));
        }});
      }}

      // View 4 Animations: Gyroscopic Digital Twin Gimbal
      if (viewGroups.core.visible) {{
        const speedMult = gyroMode === 'incident' ? 2.2 : (gyroMode === 'calm' ? 0.4 : 1.0);
        if (gyroRing1) gyroRing1.rotation.x = time * 0.8 * speedMult;
        if (gyroRing2) gyroRing2.rotation.y = -time * 0.6 * speedMult;
        if (gyroRing3) gyroRing3.rotation.z = time * 0.4 * speedMult;

        if (gyroInnerCore) {{
          const p = 1.0 + (0.06 * Math.sin(time * 4.0 * speedMult));
          gyroInnerCore.scale.set(p, p, p);
        }}

        satellites.forEach(sat => {{
          sat.angle += sat.speed * speedMult;
          sat.mesh.position.x = Math.cos(sat.angle) * sat.orbitRadius;
          sat.mesh.position.z = Math.sin(sat.angle) * sat.orbitRadius;
          sat.mesh.position.y = Math.sin(sat.angle * 2.0) * 18.0;
        }});
      }}

      // View 5 Animations: Reliability Loop Carousel Rotation
      if (viewGroups.loop.visible) {{
        viewGroups.loop.rotation.y = THREE.MathUtils.lerp(viewGroups.loop.rotation.y, loopGroupRotTarget, 0.08);
      }}

      renderer.render(scene, camera);
    }}

    if (hasThree) {{
      animate();
    }}
  </script>
</body>
</html>
"""
    return html_content
