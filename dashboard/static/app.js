// ============================================================================
// PROJECT UMBRELLA — Mission Control Cockpit v4.0
// Royal Purple & Gold Theme + Originkit PointDNAHelix + Originkit 3D Globe
// + Inline Three.js Spatial Topology + Full Live Council Telemetry
// ============================================================================

let activeTopologyData = null;
let allCachedLogs = [];
let currentLogFilter = "all";
let currentLogSearch = "";
let selectedTopologyNodeId = null;

// Inline 3D Spatial Topology state
let threeScene = null;
let threeCamera = null;
let threeRenderer = null;
let threeControls = null;
let threeNodeMeshes = new Map();
let threeShockwaves = [];
let threeTrafficPackets = [];
let threeGroup = null;
let autoOrbitEnabled = true;
let webglActive = false;
let raycaster = null;
let pointerVec = null;

// Originkit PointDNAHelix live state (smoothly transitions Purple/Gold <-> Crimson Red)
const dnaRuntime = {
  isFault: false,
  targetBase: [0.659, 0.333, 0.969],   // #a855f7 Royal Purple
  targetAccent: [0.984, 0.749, 0.141], // #fbbf24 Luminous Gold
  currentBase: [0.659, 0.333, 0.969],
  currentAccent: [0.984, 0.749, 0.141],
  targetPulse: 40,
  currentPulse: 40,
  targetSpeed: 55,
};

// Originkit Globe live fault hook
let updateGlobeMarkersFault = null;

function initTheme() {
  const saved = localStorage.getItem("umbrella_theme") || "dark";
  applyTheme(saved, false);
}

function toggleTheme() {
  const cur = document.documentElement.getAttribute("data-theme") === "light" ? "light" : "dark";
  applyTheme(cur === "dark" ? "light" : "dark", true);
}

function applyTheme(theme, notify = false) {
  const isLight = theme === "light";
  if (isLight) document.documentElement.setAttribute("data-theme", "light");
  else document.documentElement.removeAttribute("data-theme");
  localStorage.setItem("umbrella_theme", theme);

  const iconEl = document.getElementById("theme-toggle-icon");
  const labelEl = document.getElementById("theme-toggle-label");
  if (iconEl) iconEl.textContent = isLight ? "☀️" : "🌙";
  if (labelEl) labelEl.textContent = isLight ? "Light" : "Dark";

  const stateEl = document.getElementById("hud-cluster-state");
  if (stateEl && stateEl.textContent === "HEALTHY") {
    stateEl.style.color = isLight ? "#92400e" : "#fde68a";
  }
  if (notify) showToast(`Switched to ${isLight ? "Light" : "Dark"} Royal Purple-Gold theme.`, "info");
}

let dashboardHydrated = false;
let pollingTimersStarted = false;

function hydrateDashboardOnce() {
  if (dashboardHydrated) return;
  dashboardHydrated = true;

  // Stage lightweight DOM/Canvas hydration across clean animation frames so the exit fade stays 60fps
  requestAnimationFrame(() => {
    initKineticBackground();
    initSpotlightCards();
    scrambleText(document.getElementById("brand-title-text"), "PROJECT UMBRELLA");

    refreshSystemStatus();
    pollLiveLogs();
    pollLiveTelemetry();
    loadInitialDiffPreview();

    setTimeout(() => {
      initPointDNAHelix();
      initThreeTopology();
    }, 180);

    setTimeout(() => {
      initOriginkitGlobe();
      loadPolicyVersionsList();
      refreshEvoBenchmark();
      loadEvoOutcomes();
      loadEvoConfig();
      loadCapsuleRegistry();
      loadIncidentHistory();
    }, 420);

    setTimeout(() => {
      searchRAG("connection pool timeout exhaustion");
    }, 850);

    if (!pollingTimersStarted) {
      pollingTimersStarted = true;
      setInterval(refreshSystemStatus, 2500);
      setInterval(pollLiveLogs, 1600);
      setInterval(pollLiveTelemetry, 2800);
    }
  });
}

document.addEventListener("DOMContentLoaded", () => {
  initTheme();
  // Give 100% GPU & main-thread priority to the 3D Umbrella landing reveal
  startCinematicUmbrellaIntro();
});

// ============================================================================
// ORIGINKIT-INSPIRED KINETIC BACKGROUND, SPOTLIGHT & SCRAMBLE TEXT
// ============================================================================
function initKineticBackground() {
  const grid = document.getElementById("kinetic-grid");
  document.addEventListener("mousemove", (e) => {
    if (grid) {
      grid.style.setProperty("--cursor-x", `${e.clientX}px`);
      grid.style.setProperty("--cursor-y", `${e.clientY}px`);
    }
  });

  const canvas = document.getElementById("bg-particles");
  if (!canvas) return;
  const ctx = canvas.getContext("2d");
  let w = (canvas.width = window.innerWidth);
  let h = (canvas.height = window.innerHeight);

  window.addEventListener("resize", () => {
    w = canvas.width = window.innerWidth;
    h = canvas.height = window.innerHeight;
  });

  const particles = Array.from({ length: 42 }, (_, i) => ({
    x: Math.random() * w,
    y: Math.random() * h,
    vx: (Math.random() - 0.5) * 0.32,
    vy: (Math.random() - 0.5) * 0.32,
    r: Math.random() * 1.7 + 0.6,
    gold: i % 3 === 0,
  }));

  function tick() {
    ctx.clearRect(0, 0, w, h);
    for (let i = 0; i < particles.length; i++) {
      const p = particles[i];
      p.x += p.vx;
      p.y += p.vy;
      if (p.x < 0 || p.x > w) p.vx *= -1;
      if (p.y < 0 || p.y > h) p.vy *= -1;

      ctx.beginPath();
      ctx.arc(p.x, p.y, p.r, 0, Math.PI * 2);
      ctx.fillStyle = dnaRuntime.isFault
        ? "rgba(255, 30, 77, 0.45)"
        : p.gold
        ? "rgba(251, 191, 36, 0.45)"
        : "rgba(168, 85, 247, 0.42)";
      ctx.fill();

      for (let j = i + 1; j < particles.length; j++) {
        const q = particles[j];
        const dist = Math.hypot(p.x - q.x, p.y - q.y);
        if (dist < 130) {
          ctx.beginPath();
          ctx.moveTo(p.x, p.y);
          ctx.lineTo(q.x, q.y);
          ctx.strokeStyle = dnaRuntime.isFault
            ? `rgba(255, 30, 77, ${(1 - dist / 130) * 0.16})`
            : `rgba(168, 85, 247, ${(1 - dist / 130) * 0.15})`;
          ctx.lineWidth = 1;
          ctx.stroke();
        }
      }
    }
    requestAnimationFrame(tick);
  }
  requestAnimationFrame(tick);
}

function initSpotlightCards() {
  document.querySelectorAll(".spotlight-card").forEach((card) => {
    card.addEventListener("mousemove", (e) => {
      const rect = card.getBoundingClientRect();
      card.style.setProperty("--mouse-x", `${e.clientX - rect.left}px`);
      card.style.setProperty("--mouse-y", `${e.clientY - rect.top}px`);
    });
  });
}

function scrambleText(el, finalText) {
  if (!el || !finalText) return;
  const chars = "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789_#";
  let frame = 0;
  const total = Math.max(12, finalText.length);
  const timer = setInterval(() => {
    el.textContent = finalText
      .split("")
      .map((ch, idx) => (idx < frame || ch === " " ? ch : chars[Math.floor(Math.random() * chars.length)]))
      .join("");
    frame += 1;
    if (frame > total) {
      el.textContent = finalText;
      clearInterval(timer);
    }
  }, 24);
}

function showToast(msg, tone = "info") {
  const stack = document.getElementById("toast-stack");
  if (!stack) return;
  const el = document.createElement("div");
  el.className = "toast-item";
  if (tone === "error") el.style.borderColor = "rgba(255, 30, 77, 0.85)";
  if (tone === "success") el.style.borderColor = "rgba(251, 191, 36, 0.85)";
  el.textContent = msg;
  stack.appendChild(el);
  setTimeout(() => {
    el.style.opacity = "0";
    el.style.transition = "opacity 0.25s ease";
    setTimeout(() => el.remove(), 260);
  }, 4200);
}

function switchTab(tabId, btnEl) {
  document.querySelectorAll(".view-section").forEach((sec) => sec.classList.remove("active"));
  document.querySelectorAll(".nav-pill-btn").forEach((b) => b.classList.remove("active"));
  const target = document.getElementById(`tab-${tabId}`);
  if (target) target.classList.add("active");
  if (btnEl) btnEl.classList.add("active");
  if (tabId === "overview" && threeRenderer) resizeThreeViewport();
}

// ============================================================================
// ORIGINKIT COMPONENT 1: POINT DNA HELIX (Bioluminescent WebGL Shader)
// Healthy = Royal Purple & Gold | Any Issue / Failure = Crimson Red Alert
// ============================================================================
function setDnaFaultState(isFault, detailMsg = "") {
  dnaRuntime.isFault = Boolean(isFault);
  if (isFault) {
    dnaRuntime.targetBase = [1.0, 0.09, 0.27];   // #ff1745 Crimson Red
    dnaRuntime.targetAccent = [1.0, 0.30, 0.43]; // #ff4d6d Glowing Rose-Red
    dnaRuntime.targetPulse = 84;
    dnaRuntime.targetSpeed = 95;
  } else {
    dnaRuntime.targetBase = [0.659, 0.333, 0.969];   // #a855f7 Royal Purple
    dnaRuntime.targetAccent = [0.984, 0.749, 0.141]; // #fbbf24 Luminous Gold
    dnaRuntime.targetPulse = 40;
    dnaRuntime.targetSpeed = 55;
  }

  const box = document.getElementById("dna-glass-box");
  const pill = document.getElementById("dna-health-pill");
  const cap = document.getElementById("dna-caption-state");
  const pulseEl = document.getElementById("dna-pulse-metric");
  if (box) box.classList.toggle("is-fault", isFault);
  if (pill) {
    pill.textContent = isFault ? "FAULT DETECTED • RED ALERT" : "NOMINAL • PURPLE/GOLD";
    pill.className = isFault ? "status-pill pill-critical" : "status-pill pill-healthy";
  }
  if (cap) {
    cap.textContent = isFault
      ? detailMsg || "System failure intercepted! DNA switched to Crimson Alert until Council remediation completes."
      : "Bioluminescent Point-Cloud DNA synced with live cluster telemetry & Guardian state.";
  }
  if (pulseEl) {
    pulseEl.textContent = isFault ? "PULSE 84% • ALERT" : "PULSE 40%";
    pulseEl.style.color = isFault ? "#fda4af" : "#fde68a";
  }

  if (typeof updateGlobeMarkersFault === "function") {
    updateGlobeMarkersFault(isFault);
  }
}

function initPointDNAHelix() {
  const host = document.getElementById("dna-helix-host");
  const canvas = document.getElementById("dna-helix-canvas");
  if (!host || !canvas) return;

  const gl = canvas.getContext("webgl", {
    alpha: true,
    depth: false,
    antialias: true,
    premultipliedAlpha: true,
  });
  if (!gl) return;

  const DPR_CAP = 1.5;
  const FOV_DEG = 38;
  const HELIX_RADIUS = 160;
  const SPAN = 3600;
  const END_FADE_START = 0.75;
  const PITCH_REF = 800;
  const RUNG_SPACING = PITCH_REF / 24;
  const MAX_POINTS = 55000;
  const ZOOM_FAR = 2500;
  const ZOOM_NEAR = 400;
  const SPIN_RATE = 0.01;
  const DRAG_SPIN = 0.008;
  const SPIN_TAU = 0.158;
  const SPIN_VEL_DECAY = 0.92;

  const VERT = `
    precision highp float;
    attribute vec4 aInfo;
    attribute vec3 aOffset;
    uniform vec2 uRes;
    uniform float uFocal, uTime, uRadius, uSpan, uEndFade, uTurns, uThickness, uDotSize, uDistance, uTiltX, uTiltY, uSpin, uPulse;
    uniform vec3 uBaseColor, uAccentColor;
    uniform float uAccentMix;
    uniform vec2 uCursorNDC;
    uniform float uHover, uHoverActive;
    varying vec3 vColor;
    varying float vAlpha;
    const float TAU = 6.28318530718;
    const float PI  = 3.14159265359;
    const float PITCH_REF = 800.0;
    const float REACH = 0.45;
    const float HOVER_PUSH_PX = 90.0;
    const float BRIGHTNESS = 7.0;
    void main() {
      float type = aInfo.x;
      float u = aInfo.y;
      float rungT = aInfo.z;
      float seed = aInfo.w;
      float pulseAmt = clamp(uPulse * 0.01, 0.0, 1.0);
      float breathe = 1.0 + pulseAmt * 0.22 * sin(uTime * 1.6 - u * 18.0);
      float axis = (u - 0.5) * uSpan;
      float phase = (axis / PITCH_REF) * uTurns * TAU + uSpin;
      float rad = uRadius * breathe;
      vec3 basePos;
      if (type < 0.5) {
        basePos = vec3(axis, rad * sin(phase), rad * cos(phase));
      } else if (type < 1.5) {
        float pB = phase + PI;
        basePos = vec3(axis, rad * sin(pB), rad * cos(pB));
      } else if (type < 2.5) {
        float pB = phase + PI;
        vec3 pA3 = vec3(axis, rad * sin(phase), rad * cos(phase));
        vec3 pB3 = vec3(axis, rad * sin(pB), rad * cos(pB));
        basePos = mix(pA3, pB3, rungT);
      } else {
        float dustA = phase * 0.5 + seed * TAU;
        float dustR = rad * (1.2 + 0.8 * sin(seed * 17.0 + uTime * 0.4 * pulseAmt));
        basePos = vec3(axis, dustR * sin(dustA), dustR * cos(dustA));
      }
      vec3 worldPos = basePos + aOffset * uThickness;
      float ax = uTiltX * 0.01745329251;
      float cx = cos(ax), sx = sin(ax);
      vec3 swung = vec3(worldPos.x * cx + worldPos.z * sx, worldPos.y, -worldPos.x * sx + worldPos.z * cx);
      float ay = uTiltY * 0.01745329251;
      float cy = cos(ay), sy = sin(ay);
      vec3 posCam = vec3(swung.x * cy - swung.y * sy, swung.x * sy + swung.y * cy, swung.z);
      float halfWidth = max(uRes.x * 0.5, 1.0);
      float halfHeight = max(uRes.y * 0.5, 1.0);
      float zProj = max(uDistance - posCam.z, 1.0);
      vec2 ndc = vec2((posCam.x * uFocal) / (zProj * halfWidth), (posCam.y * uFocal) / (zProj * halfHeight));
      if (uHoverActive > 0.001 && uHover > 0.001) {
        vec2 dScreen = (ndc - uCursorNDC) * vec2(halfWidth, halfHeight);
        float distPx = length(dScreen);
        float reachPx = REACH * min(halfWidth, halfHeight);
        if (distPx < reachPx) {
          float f = 1.0 - distPx / reachPx;
          f = f * f * uHoverActive;
          vec2 dir = dScreen / max(distPx, 0.0001);
          float pushPx = (uHover * 0.01) * HOVER_PUSH_PX * f;
          posCam.xy += dir * (pushPx * zProj / uFocal);
          ndc += dir * (pushPx / vec2(halfWidth, halfHeight));
        }
      }
      gl_Position = vec4(ndc.x, ndc.y, posCam.z / max(uDistance * 2.0, 1.0), 1.0);
      float scaleFactor = halfHeight / 400.0;
      float baseSize = (uDotSize * 0.01) * 4.2 * (uFocal / zProj) * (0.75 + 0.5 * seed) * scaleFactor;
      if (type >= 2.5) baseSize *= 0.6;
      gl_PointSize = clamp(baseSize, 1.0, 64.0);
      vec3 col = uBaseColor;
      float mixShare = clamp(uAccentMix * 0.01, 0.0, 1.0);
      if (type > 0.5 && type < 1.5) col = mix(uBaseColor, uAccentColor, mixShare);
      else if (type >= 1.5 && type < 2.5) col = mix(uBaseColor, uAccentColor, rungT);
      else if (type >= 2.5) col = mix(uBaseColor, uAccentColor, seed);
      float near = clamp(posCam.z / max(uRadius + uThickness, 1.0) * 0.5 + 0.5, 0.0, 1.0);
      float depthFade = mix(0.35, 1.0, near);
      float halfSpan = uSpan * 0.5;
      float endFade = 1.0 - smoothstep(halfSpan * uEndFade, halfSpan, abs(axis));
      float nearFade = smoothstep(0.0, uDistance * 0.25, zProj);
      vColor = col;
      vAlpha = depthFade * endFade * nearFade * (type >= 2.5 ? 0.45 : 0.85) * BRIGHTNESS * breathe;
    }
  `;

  const FRAG = `
    precision highp float;
    varying vec3 vColor;
    varying float vAlpha;
    void main() {
      vec2 coord = gl_PointCoord - vec2(0.5);
      float r2 = dot(coord, coord);
      if (r2 > 0.25) discard;
      float intensity = exp(-r2 * 8.0);
      float a = clamp(vAlpha * intensity, 0.0, 1.0);
      gl_FragColor = vec4(vColor * a, a);
    }
  `;

  gl.enable(gl.BLEND);
  gl.blendFunc(gl.ONE, gl.ONE);

  const compile = (type, src) => {
    const sh = gl.createShader(type);
    gl.shaderSource(sh, src);
    gl.compileShader(sh);
    return sh;
  };
  const prog = gl.createProgram();
  gl.attachShader(prog, compile(gl.VERTEX_SHADER, VERT));
  gl.attachShader(prog, compile(gl.FRAGMENT_SHADER, FRAG));
  gl.linkProgram(prog);
  gl.useProgram(prog);

  const uLoc = (n) => gl.getUniformLocation(prog, n);
  const aInfoLoc = gl.getAttribLocation(prog, "aInfo");
  const aOffLoc = gl.getAttribLocation(prog, "aOffset");

  // Build point buffers (density = 30 -> ~29,700 points for crisp 60fps glass card)
  const totalPoints = Math.min(Math.floor(30 * 220 * (SPAN / PITCH_REF)), MAX_POINTS);
  const strandAPoints = Math.floor(totalPoints * 0.35);
  const strandBPoints = Math.floor(totalPoints * 0.35);
  const rungPoints = Math.floor(totalPoints * 0.2);
  const infoArray = new Float32Array(totalPoints * 4);
  const offArray = new Float32Array(totalPoints * 3);
  let idx = 0;

  const addPt = (type, u, rungT, seed) => {
    infoArray[idx * 4] = type;
    infoArray[idx * 4 + 1] = u;
    infoArray[idx * 4 + 2] = rungT;
    infoArray[idx * 4 + 3] = seed;
    let ox = 0, oy = 0, oz = 0, l2 = 2;
    while (l2 > 1) {
      ox = Math.random() * 2 - 1;
      oy = Math.random() * 2 - 1;
      oz = Math.random() * 2 - 1;
      l2 = ox * ox + oy * oy + oz * oz;
    }
    offArray[idx * 3] = ox;
    offArray[idx * 3 + 1] = oy;
    offArray[idx * 3 + 2] = oz;
    idx++;
  };

  for (let i = 0; i < strandAPoints; i++) addPt(0, i / strandAPoints, 0, Math.random());
  for (let i = 0; i < strandBPoints; i++) addPt(1, i / strandBPoints, 0, Math.random());
  const rungSteps = Math.max(4, Math.round(SPAN / RUNG_SPACING));
  const perStep = Math.max(2, Math.floor(rungPoints / rungSteps));
  for (let s = 0; s < rungSteps && idx < totalPoints; s++) {
    const u = s / rungSteps;
    for (let p = 0; p < perStep && idx < totalPoints; p++) addPt(2, u, p / Math.max(perStep - 1, 1), Math.random());
  }
  while (idx < totalPoints) addPt(3, Math.random(), 0, Math.random());

  const infoBuf = gl.createBuffer();
  gl.bindBuffer(gl.ARRAY_BUFFER, infoBuf);
  gl.bufferData(gl.ARRAY_BUFFER, infoArray, gl.STATIC_DRAW);
  gl.enableVertexAttribArray(aInfoLoc);
  gl.vertexAttribPointer(aInfoLoc, 4, gl.FLOAT, false, 0, 0);

  const offBuf = gl.createBuffer();
  gl.bindBuffer(gl.ARRAY_BUFFER, offBuf);
  gl.bufferData(gl.ARRAY_BUFFER, offArray, gl.STATIC_DRAW);
  gl.enableVertexAttribArray(aOffLoc);
  gl.vertexAttribPointer(aOffLoc, 3, gl.FLOAT, false, 0, 0);

  const resize = () => {
    const rect = host.getBoundingClientRect();
    const dpr = Math.min(window.devicePixelRatio || 1, DPR_CAP);
    const w = Math.max(1, Math.floor(rect.width * dpr));
    const h = Math.max(1, Math.floor(rect.height * dpr));
    if (canvas.width !== w || canvas.height !== h) {
      canvas.width = w;
      canvas.height = h;
    }
    gl.viewport(0, 0, w, h);
  };
  resize();
  new ResizeObserver(resize).observe(host);

  const st = { spin: 0, targetSpin: 0, spinVel: 0, isDragging: false, lastX: 0, cursorNDC: [0, 0], hoverActive: 0, targetHover: 0 };

  host.addEventListener("pointermove", (e) => {
    const rect = host.getBoundingClientRect();
    st.cursorNDC = [((e.clientX - rect.left) / rect.width) * 2 - 1, -(((e.clientY - rect.top) / rect.height) * 2 - 1)];
    if (st.isDragging) {
      const dx = e.clientX - st.lastX;
      st.targetSpin += dx * DRAG_SPIN;
      st.spinVel = dx * DRAG_SPIN;
      st.lastX = e.clientX;
    }
  });
  host.addEventListener("pointerenter", () => { st.targetHover = 1; });
  host.addEventListener("pointerleave", () => { st.targetHover = 0; });
  host.addEventListener("pointerdown", (e) => { st.isDragging = true; st.lastX = e.clientX; st.spinVel = 0; canvas.style.cursor = "grabbing"; });
  window.addEventListener("pointerup", () => { st.isDragging = false; canvas.style.cursor = "grab"; });

  let lastT = null;
  function loop(t) {
    const dt = lastT === null ? 1 / 60 : Math.min((t - lastT) / 1000, 1 / 15);
    lastT = t;

    // Smooth color & pulse interpolation for Purple/Gold <-> Crimson Red fault transition
    const colorLerp = Math.min(1, dt * 5.0);
    for (let k = 0; k < 3; k++) {
      dnaRuntime.currentBase[k] += (dnaRuntime.targetBase[k] - dnaRuntime.currentBase[k]) * colorLerp;
      dnaRuntime.currentAccent[k] += (dnaRuntime.targetAccent[k] - dnaRuntime.currentAccent[k]) * colorLerp;
    }
    dnaRuntime.currentPulse += (dnaRuntime.targetPulse - dnaRuntime.currentPulse) * colorLerp;
    st.hoverActive += (st.targetHover - st.hoverActive) * Math.min(1, dt * 6.0);

    st.targetSpin += dnaRuntime.targetSpeed * SPIN_RATE * dt;
    if (!st.isDragging) {
      st.targetSpin += st.spinVel * dt * 60;
      st.spinVel *= Math.pow(SPIN_VEL_DECAY, dt * 60);
    }
    const chase = 1 - Math.exp(-dt / SPIN_TAU);
    st.spin += (st.targetSpin - st.spin) * chase;

    const zoomT = 0.58; // Framed nicely inside the cute glass box
    const distance = ZOOM_FAR + (ZOOM_NEAR - ZOOM_FAR) * zoomT;
    const halfH = canvas.height * 0.5;
    const focal = halfH / Math.tan((FOV_DEG * 0.5 * Math.PI) / 180);

    gl.uniform2f(uLoc("uRes"), canvas.width, canvas.height);
    gl.uniform1f(uLoc("uFocal"), focal);
    gl.uniform1f(uLoc("uTime"), t / 1000);
    gl.uniform1f(uLoc("uRadius"), HELIX_RADIUS);
    gl.uniform1f(uLoc("uSpan"), SPAN);
    gl.uniform1f(uLoc("uEndFade"), END_FADE_START);
    gl.uniform1f(uLoc("uTurns"), 2.4);
    gl.uniform1f(uLoc("uThickness"), 21.0);
    gl.uniform1f(uLoc("uDotSize"), 115.0);
    gl.uniform1f(uLoc("uDistance"), distance);
    gl.uniform1f(uLoc("uTiltX"), 6.0);
    gl.uniform1f(uLoc("uTiltY"), 8.0);
    gl.uniform1f(uLoc("uSpin"), st.spin);
    gl.uniform1f(uLoc("uPulse"), dnaRuntime.currentPulse);
    gl.uniform3f(uLoc("uBaseColor"), dnaRuntime.currentBase[0], dnaRuntime.currentBase[1], dnaRuntime.currentBase[2]);
    gl.uniform3f(uLoc("uAccentColor"), dnaRuntime.currentAccent[0], dnaRuntime.currentAccent[1], dnaRuntime.currentAccent[2]);
    gl.uniform1f(uLoc("uAccentMix"), 78.0);
    gl.uniform2f(uLoc("uCursorNDC"), st.cursorNDC[0], st.cursorNDC[1]);
    gl.uniform1f(uLoc("uHover"), 85.0);
    gl.uniform1f(uLoc("uHoverActive"), st.hoverActive);

    gl.clearColor(0, 0, 0, 0);
    gl.clear(gl.COLOR_BUFFER_BIT);
    gl.drawArrays(gl.POINTS, 0, totalPoints);
    requestAnimationFrame(loop);
  }
  requestAnimationFrame(loop);
}

// ============================================================================
// ORIGINKIT COMPONENT 2: 3D GLOBE (Three.js + d3-geo, Purple & Gold Theme)
// ============================================================================
function initOriginkitGlobe() {
  const container = document.getElementById("originkit-globe-host");
  if (!container || typeof THREE === "undefined") return;

  const latLngToPos = (lat, lng) => {
    const latR = (lat * Math.PI) / 180;
    const lngR = (lng * Math.PI) / 180;
    return {
      x: Math.cos(latR) * Math.sin(lngR),
      y: Math.sin(latR),
      z: Math.cos(latR) * Math.cos(lngR),
    };
  };

  const w = container.clientWidth || 500;
  const h = container.clientHeight || 225;
  const scene = new THREE.Scene();
  const camera = new THREE.PerspectiveCamera(46, w / h, 0.1, 1000);
  const scaleMult = 0.88;
  const globeRadius = 1 * scaleMult;
  camera.position.set(0, 0, 2.45 / scaleMult);
  camera.lookAt(0, 0, 0);

  const renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true });
  renderer.setSize(w, h);
  renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
  const canvas = renderer.domElement;
  canvas.style.width = "100%";
  canvas.style.height = "100%";
  canvas.style.display = "block";
  canvas.style.cursor = "grab";
  container.appendChild(canvas);

  const globeGroup = new THREE.Group();
  globeGroup.rotation.y = (-23 * Math.PI) / 180;
  globeGroup.rotation.x = (23 * Math.PI) / 180;
  scene.add(globeGroup);

  // Obsidian-Purple Ocean Sphere
  const oceanMesh = new THREE.Mesh(
    new THREE.SphereGeometry(globeRadius, 64, 64),
    new THREE.MeshBasicMaterial({ color: new THREE.Color("#0c051d"), transparent: true, opacity: 0.94 })
  );
  globeGroup.add(oceanMesh);

  // Subtle Royal Purple Graticule Grid
  const gratGroup = new THREE.Group();
  const gratMat = new THREE.MeshBasicMaterial({ color: new THREE.Color("#7c3aed"), transparent: true, opacity: 0.28 });
  for (let lat = -75; lat <= 75; lat += 25) {
    const pts = [];
    for (let i = 0; i <= 48; i++) {
      const p = latLngToPos(lat, (i / 48) * 360 - 180);
      pts.push(new THREE.Vector3(p.x * globeRadius, p.y * globeRadius, p.z * globeRadius));
    }
    gratGroup.add(new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts), 48, 0.0022, 6, false), gratMat));
  }
  for (let lng = -180; lng < 180; lng += 30) {
    const pts = [];
    for (let i = 0; i <= 48; i++) {
      const p = latLngToPos((i / 48) * 180 - 90, lng);
      pts.push(new THREE.Vector3(p.x * globeRadius, p.y * globeRadius, p.z * globeRadius));
    }
    gratGroup.add(new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts), 48, 0.0022, 6, false), gratMat));
  }
  globeGroup.add(gratGroup);

  // Live Regional Edge & Incident Markers
  const edgeCoords = [
    { lat: 28.61, lng: 77.20, name: "Delhi-NCR Edge" },
    { lat: 12.97, lng: 77.59, name: "Bengaluru Core" },
    { lat: 37.77, lng: -122.41, name: "US-West Ingress" },
    { lat: 40.71, lng: -74.00, name: "US-East Auth" },
    { lat: 51.50, lng: -0.12, name: "EU-London Gateway" },
    { lat: 35.68, lng: 139.69, name: "AP-Tokyo Cache" },
    { lat: 1.35, lng: 103.81, name: "SG-Payment Ledger" },
  ];
  const markerMeshes = [];
  const markerGeom = new THREE.SphereGeometry(0.028, 16, 16);
  edgeCoords.forEach((m) => {
    const p = latLngToPos(m.lat, m.lng);
    const mesh = new THREE.Mesh(markerGeom, new THREE.MeshBasicMaterial({ color: new THREE.Color("#fde68a") }));
    mesh.position.set(p.x * globeRadius * 1.015, p.y * globeRadius * 1.015, p.z * globeRadius * 1.015);
    globeGroup.add(mesh);
    markerMeshes.push(mesh);
  });

  updateGlobeMarkersFault = (isFault) => {
    const col = new THREE.Color(isFault ? "#ff1e4d" : "#fde68a");
    markerMeshes.forEach((m, idx) => {
      m.material.color.copy(isFault && idx < 3 ? col : new THREE.Color(isFault ? "#fb7185" : "#fde68a"));
      m.scale.setScalar(isFault && idx < 3 ? 1.45 : 1.0);
    });
    const mEl = document.getElementById("globe-marker-state");
    if (mEl) {
      mEl.textContent = isFault ? "MARKERS: BLAST ALERT" : "MARKERS: NOMINAL";
      mEl.style.color = isFault ? "#fda4af" : "#c084fc";
    }
  };

  // Load Natural Earth land dots via d3-geo (with procedural fallback if offline)
  const populateLandDots = (dotCoords) => {
    if (!dotCoords || dotCoords.length === 0) return;
    const dotGeom = new THREE.SphereGeometry(0.0085, 5, 5);
    const dotMat = new THREE.MeshBasicMaterial({ color: new THREE.Color("#fbbf24") });
    const inst = new THREE.InstancedMesh(dotGeom, dotMat, dotCoords.length);
    const mat4 = new THREE.Matrix4();
    dotCoords.forEach(([lng, lat], i) => {
      const p = latLngToPos(lat, lng);
      mat4.makeScale(1, 1, 1);
      mat4.setPosition(p.x * globeRadius * 1.003, p.y * globeRadius * 1.003, p.z * globeRadius * 1.003);
      inst.setMatrixAt(i, mat4);
    });
    inst.instanceMatrix.needsUpdate = true;
    globeGroup.add(inst);
  };

  (async () => {
    try {
      if (typeof window.d3 === "undefined") throw new Error("d3 unavailable");
      const resp = await fetch("/static/vendor/ne_50m_land.json");
      if (!resp.ok) throw new Error("land fetch failed");
      const land = await resp.json();

      // Golden continent outlines
      const outlineMat = new THREE.MeshBasicMaterial({ color: new THREE.Color("#c084fc"), transparent: true, opacity: 0.55 });
      const addRing = (ring) => {
        if (ring.length < 4) return;
        const pts = [];
        for (let i = 0; i < ring.length; i += 4) {
          const [lng, lat] = ring[i];
          const p = latLngToPos(lat, lng);
          pts.push(new THREE.Vector3(p.x * globeRadius, p.y * globeRadius, p.z * globeRadius));
        }
        if (pts.length >= 3) {
          pts.push(pts[0].clone());
          globeGroup.add(new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts), Math.min(96, pts.length * 2), 0.0028, 5, false), outlineMat));
        }
      };
      land.features.forEach((f) => {
        if (!f.geometry) return;
        if (f.geometry.type === "Polygon" && f.geometry.coordinates.length) addRing(f.geometry.coordinates[0]);
        else if (f.geometry.type === "MultiPolygon") f.geometry.coordinates.forEach((poly) => poly.length && addRing(poly[0]));
      });

      // Offscreen bitmap land mask for dense Golden dots
      const bw = 1024, bh = 512;
      const off = document.createElement("canvas");
      off.width = bw;
      off.height = bh;
      const octx = off.getContext("2d", { willReadFrequently: true });
      const proj = window.d3.geoEquirectangular().fitSize([bw, bh], { type: "Sphere" });
      const pathGen = window.d3.geoPath().projection(proj).context(octx);
      octx.fillStyle = "#000";
      octx.fillRect(0, 0, bw, bh);
      octx.fillStyle = "#fff";
      octx.beginPath();
      land.features.forEach((f) => pathGen(f));
      octx.fill();
      const pixels = octx.getImageData(0, 0, bw, bh).data;
      const isLand = (lng, lat) => {
        const x = Math.round(((lng + 180) / 360) * bw) % bw;
        const y = Math.max(0, Math.min(bh - 1, Math.round(((90 - lat) / 180) * bh)));
        return pixels[(y * bw + x) * 4] > 128;
      };

      const dots = [];
      const baseStep = 3.2;
      for (let lat = -85; lat <= 85; lat += baseStep) {
        const cosL = Math.cos((Math.abs(lat) * Math.PI) / 180);
        const lngStep = cosL > 0.05 ? baseStep / Math.max(0.3, cosL) : 360;
        for (let lng = -180; lng < 180; lng += lngStep) {
          if (isLand(lng, lat)) dots.push([lng, lat]);
        }
      }
      populateLandDots(dots);
    } catch {
      // Offline spherical Fibonacci gold lattice fallback
      const fallback = [];
      const n = 900;
      const phi = Math.PI * (3 - Math.sqrt(5));
      for (let i = 0; i < n; i++) {
        const y = 1 - (i / (n - 1)) * 2;
        const lat = (Math.asin(y) * 180) / Math.PI;
        const lng = ((((phi * i) % (Math.PI * 2)) * 180) / Math.PI) - 180;
        fallback.push([lng, lat]);
      }
      populateLandDots(fallback);
    }
  })();

  // Drag-to-spin with momentum + stopOnHover
  const rot = { x: (-23 * Math.PI) / 180, y: (23 * Math.PI) / 180 };
  const targetRot = { x: rot.x, y: rot.y };
  const vel = { x: 0, y: 0 };
  let isDragging = false, isHovering = false, lastX = 0, lastY = 0;
  const rc = new THREE.Raycaster();
  const mv = new THREE.Vector2();

  canvas.addEventListener("mousedown", (e) => {
    isDragging = true;
    vel.x = 0;
    vel.y = 0;
    lastX = e.clientX;
    lastY = e.clientY;
    canvas.style.cursor = "grabbing";
    const onMove = (me) => {
      const dx = me.clientX - lastX;
      const dy = me.clientY - lastY;
      targetRot.x += dx * 0.008;
      targetRot.y = Math.max(-Math.PI / 2, Math.min(Math.PI / 2, targetRot.y + dy * 0.008));
      vel.x = dx * 0.0024;
      vel.y = dy * 0.0024;
      lastX = me.clientX;
      lastY = me.clientY;
    };
    const onUp = () => {
      document.removeEventListener("mousemove", onMove);
      document.removeEventListener("mouseup", onUp);
      isDragging = false;
      canvas.style.cursor = "grab";
    };
    document.addEventListener("mousemove", onMove);
    document.addEventListener("mouseup", onUp);
  });

  canvas.addEventListener("mousemove", (e) => {
    const r = canvas.getBoundingClientRect();
    mv.x = ((e.clientX - r.left) / r.width) * 2 - 1;
    mv.y = -((e.clientY - r.top) / r.height) * 2 + 1;
    rc.setFromCamera(mv, camera);
    isHovering = rc.intersectObject(oceanMesh).length > 0;
  });
  canvas.addEventListener("mouseleave", () => { isHovering = false; });

  new ResizeObserver(() => {
    const nw = container.clientWidth || 500;
    const nh = container.clientHeight || 225;
    camera.aspect = nw / nh;
    camera.updateProjectionMatrix();
    renderer.setSize(nw, nh);
  }).observe(container);

  function animateGlobe() {
    requestAnimationFrame(animateGlobe);
    if (!isDragging && !isHovering) targetRot.x -= 0.0025;
    if (!isDragging) {
      targetRot.x += vel.x;
      targetRot.y = Math.max(-Math.PI / 2, Math.min(Math.PI / 2, targetRot.y + vel.y));
      vel.x *= 0.92;
      vel.y *= 0.92;
    }
    rot.x += (targetRot.x - rot.x) * 0.09;
    rot.y += (targetRot.y - rot.y) * 0.09;
    globeGroup.rotation.y = rot.x;
    globeGroup.rotation.x = rot.y;
    renderer.render(scene, camera);
  }
  animateGlobe();
}

// ============================================================================
// INLINE THREE.JS 3D SPATIAL TOPOLOGY ENGINE (+ SVG FALLBACK)
// ============================================================================
function initThreeTopology() {
  const canvas = document.getElementById("three-topology-canvas");
  const stage = document.getElementById("topo-stage");
  if (!canvas || !stage || typeof THREE === "undefined") {
    enableSvgFallback();
    return;
  }

  try {
    threeScene = new THREE.Scene();
    const w = stage.clientWidth || 760;
    const h = stage.clientHeight || 390;
    threeCamera = new THREE.PerspectiveCamera(48, w / h, 1, 2000);
    threeCamera.position.set(0, 140, 390);

    threeRenderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true });
    threeRenderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
    threeRenderer.setSize(w, h);

    if (typeof THREE.OrbitControls !== "undefined") {
      threeControls = new THREE.OrbitControls(threeCamera, canvas);
      threeControls.enableDamping = true;
      threeControls.dampingFactor = 0.06;
      threeControls.autoRotate = autoOrbitEnabled;
      threeControls.autoRotateSpeed = 0.65;
    }

    threeScene.add(new THREE.AmbientLight(0xd8b4fe, 0.9));
    const point1 = new THREE.PointLight(0xfbbf24, 1.5, 950);
    point1.position.set(160, 220, 200);
    threeScene.add(point1);
    const point2 = new THREE.PointLight(0xa855f7, 1.4, 950);
    point2.position.set(-180, -120, -160);
    threeScene.add(point2);

    const gridHelper = new THREE.GridHelper(520, 22, 0x4c1d95, 0x1e1038);
    gridHelper.position.y = -150;
    threeScene.add(gridHelper);

    threeGroup = new THREE.Group();
    threeScene.add(threeGroup);

    raycaster = new THREE.Raycaster();
    pointerVec = new THREE.Vector2();

    canvas.addEventListener("mousemove", onThreeHover);
    canvas.addEventListener("click", onThreeClick);
    window.addEventListener("resize", resizeThreeViewport);

    webglActive = true;
    animateThreeScene();
  } catch (err) {
    enableSvgFallback();
  }
}

function resizeThreeViewport() {
  const stage = document.getElementById("topo-stage");
  if (!stage || !threeRenderer || !threeCamera) return;
  const w = stage.clientWidth || 760;
  const h = stage.clientHeight || 390;
  threeCamera.aspect = w / h;
  threeCamera.updateProjectionMatrix();
  threeRenderer.setSize(w, h);
}

function enableSvgFallback() {
  webglActive = false;
  const canvas = document.getElementById("three-topology-canvas");
  const svg = document.getElementById("topology-svg-fallback");
  if (canvas) canvas.style.display = "none";
  if (svg) svg.style.display = "block";
}

function toggleAutoOrbit() {
  autoOrbitEnabled = !autoOrbitEnabled;
  if (threeControls) threeControls.autoRotate = autoOrbitEnabled;
  const btn = document.getElementById("btn-auto-orbit");
  if (btn) btn.textContent = `⟳ Auto-Orbit: ${autoOrbitEnabled ? "ON" : "OFF"}`;
}

function reset3DCamera() {
  if (!threeCamera || !threeControls) return;
  threeCamera.position.set(0, 140, 390);
  threeControls.target.set(0, 0, 0);
  threeControls.update();
}

function syncThreeTopology(topo) {
  if (!webglActive || !threeGroup || !topo || !topo.nodes) return;

  const sig = topo.nodes.map((n) => `${n.id}:${n.status}`).join("|") + "::" + topo.edges.length;
  if (threeGroup.userData.signature === sig) return;
  threeGroup.userData.signature = sig;

  while (threeGroup.children.length > 0) threeGroup.remove(threeGroup.children[0]);
  threeNodeMeshes.clear();
  threeShockwaves = [];
  threeTrafficPackets = [];

  const nodePositions = new Map();
  topo.nodes.forEach((n, idx) => {
    const p = n.position_3d || { x: n.x || 0, y: -(n.y || 0), z: ((idx % 3) - 1) * 50 };
    const vec = new THREE.Vector3(p.x || 0, p.y || 0, p.z || 0);
    nodePositions.set(n.id, vec);

    let colorHex = 0xa855f7; // Royal Purple Service
    if (n.status === "critical") colorHex = 0xff1e4d; // Crimson Fault
    else if (n.status === "degraded") colorHex = 0xf59e0b; // Amber Degraded
    else if (n.kind === "database" || n.kind === "datastore") colorHex = 0xfbbf24; // Luminous Gold DB
    else if (n.kind === "cache" || n.kind === "queue") colorHex = 0xc084fc; // Lavender Queue/Cache

    let geom;
    if (n.kind === "database" || n.kind === "datastore") geom = new THREE.CylinderGeometry(16, 16, 26, 20);
    else if (n.kind === "ingress" || n.kind === "gateway") geom = new THREE.OctahedronGeometry(18, 0);
    else if (n.kind === "queue" || n.kind === "cache") geom = new THREE.TorusGeometry(13, 5, 12, 24);
    else geom = new THREE.IcosahedronGeometry(16, 1);

    const mat = new THREE.MeshStandardMaterial({
      color: colorHex,
      emissive: colorHex,
      emissiveIntensity: n.status === "critical" ? 0.72 : 0.34,
      roughness: 0.22,
      metalness: 0.65,
    });
    const mesh = new THREE.Mesh(geom, mat);
    mesh.position.copy(vec);
    mesh.userData = { node: n };
    threeGroup.add(mesh);
    threeNodeMeshes.set(n.id, mesh);

    const halo = new THREE.Mesh(
      new THREE.SphereGeometry(23, 16, 16),
      new THREE.MeshBasicMaterial({ color: colorHex, wireframe: true, transparent: true, opacity: 0.18 })
    );
    halo.position.copy(vec);
    threeGroup.add(halo);

    if (n.status === "critical" || n.status === "degraded") {
      const ring = new THREE.Mesh(
        new THREE.RingGeometry(20, 24, 32),
        new THREE.MeshBasicMaterial({ color: colorHex, side: THREE.DoubleSide, transparent: true, opacity: 0.78 })
      );
      ring.position.copy(vec);
      ring.rotation.x = Math.PI / 2;
      ring.userData = { phase: Math.random() * Math.PI * 2 };
      threeGroup.add(ring);
      threeShockwaves.push(ring);
    }
  });

  topo.edges.forEach((e) => {
    const start = nodePositions.get(e.source);
    const end = nodePositions.get(e.target);
    if (!start || !end) return;

    const lineGeom = new THREE.BufferGeometry().setFromPoints([start, end]);
    const lineMat = new THREE.LineBasicMaterial({
      color: e.healthy === false ? 0xff1e4d : 0xc084fc,
      transparent: true,
      opacity: e.healthy === false ? 0.85 : 0.42,
    });
    threeGroup.add(new THREE.Line(lineGeom, lineMat));

    const pkt = new THREE.Mesh(
      new THREE.SphereGeometry(3.2, 8, 8),
      new THREE.MeshBasicMaterial({ color: e.healthy === false ? 0xff1e4d : 0xfde68a })
    );
    pkt.userData = { start, end, t: Math.random(), speed: e.healthy === false ? 0.015 : 0.008 };
    threeGroup.add(pkt);
    threeTrafficPackets.push(pkt);
  });
}

function animateThreeScene() {
  requestAnimationFrame(animateThreeScene);
  if (!threeRenderer || !threeScene || !threeCamera) return;

  const now = performance.now() * 0.002;
  threeNodeMeshes.forEach((mesh) => { mesh.rotation.y += 0.008; });
  threeShockwaves.forEach((ring) => {
    const s = 1 + ((now + ring.userData.phase) % 1.8);
    ring.scale.set(s, s, s);
    ring.material.opacity = Math.max(0.05, 0.85 - (s - 1) * 0.45);
  });
  threeTrafficPackets.forEach((pkt) => {
    pkt.userData.t = (pkt.userData.t + pkt.userData.speed) % 1;
    pkt.position.lerpVectors(pkt.userData.start, pkt.userData.end, pkt.userData.t);
  });

  if (threeControls) threeControls.update();
  threeRenderer.render(threeScene, threeCamera);
}

function getHoveredThreeNode(event) {
  const canvas = document.getElementById("three-topology-canvas");
  if (!canvas || !raycaster || !threeCamera) return null;
  const rect = canvas.getBoundingClientRect();
  pointerVec.x = ((event.clientX - rect.left) / rect.width) * 2 - 1;
  pointerVec.y = -((event.clientY - rect.top) / rect.height) * 2 + 1;
  raycaster.setFromCamera(pointerVec, threeCamera);
  const hits = raycaster.intersectObjects(Array.from(threeNodeMeshes.values()));
  return hits.length > 0 ? hits[0].object.userData.node : null;
}

function onThreeHover(event) {
  const tip = document.getElementById("topo-tooltip");
  const node = getHoveredThreeNode(event);
  if (!tip) return;
  if (!node) { tip.style.display = "none"; return; }
  const rect = document.getElementById("topo-stage").getBoundingClientRect();
  tip.style.display = "block";
  tip.style.left = `${Math.min(rect.width - 190, event.clientX - rect.left + 12)}px`;
  tip.style.top = `${Math.max(10, event.clientY - rect.top - 12)}px`;
  tip.innerHTML = `<strong>${escapeHtml(node.label)}</strong><br><span style="color:#fde68a;">${node.kind.toUpperCase()} • ${node.status.toUpperCase()} • ${Number(node.latency_ms).toFixed(1)}ms</span>`;
}

function onThreeClick(event) {
  const node = getHoveredThreeNode(event);
  if (node) selectTopologyNode(node.id);
}

// ============================================================================
// SYSTEM STATUS, SIMULATION & 6-AGENT COUNCIL ACTIONS
// ============================================================================
let isStatusPollBusy = false;
let lastStressSig = null;
let lastCouncilSig = null;

async function refreshSystemStatus() {
  if (isStatusPollBusy) return;
  isStatusPollBusy = true;
  try {
    const res = await fetch("/api/system/status");
    const data = await res.json();

    const poolEl = document.getElementById("hud-pool-headroom");
    if (poolEl && data.demo_backend) {
      poolEl.textContent = `POOL_SIZE = ${data.demo_backend.pool_size} (+${data.demo_backend.max_overflow})`;
    }

    const isFault =
      data.status === "degraded" ||
      data.has_pending_approval ||
      (data.latest_stress_test && data.latest_stress_test.failed_requests > 0);

    const stateEl = document.getElementById("hud-cluster-state");
    if (stateEl) {
      const isLight = document.documentElement.getAttribute("data-theme") === "light";
      stateEl.textContent = isFault ? "DEGRADED" : "HEALTHY";
      stateEl.style.color = isFault ? "#fb7185" : (isLight ? "#92400e" : "#fde68a");
    }

    const feedEl = document.getElementById("status-feed");
    if (feedEl) {
      feedEl.textContent = isFault
        ? "🚨 FAULT INTERCEPTED • Click 🧠 Run 6-Agent Council to self-heal"
        : "✓ Sentry armed. Purple-Gold telemetry nominal.";
    }

    // Update Originkit PointDNAHelix + Glass Box + Globe Markers automatically!
    const faultMsg = data.latest_incident?.title || (isFault ? "Active failure detected in cluster" : "");
    setDnaFaultState(isFault, faultMsg);

    const banditEl = document.getElementById("hud-bandit-mode");
    if (banditEl && data.bandit_mode) banditEl.textContent = data.bandit_mode.toUpperCase();

    const ragEl = document.getElementById("hud-rag-chunks");
    if (ragEl && data.total_rag_chunks) ragEl.textContent = Number(data.total_rag_chunks).toLocaleString();

    const extCount = document.getElementById("card-sdk-clients");
    if (extCount && data.registered_clients) extCount.textContent = `${data.registered_clients.length} Ext`;

    if (data.latest_stress_test) {
      const stSig = `${data.latest_stress_test.scenario}:${data.latest_stress_test.total_requests}:${data.latest_stress_test.failed_requests}:${data.latest_stress_test.pool_size}:${data.latest_stress_test.healed || false}`;
      if (stSig !== lastStressSig) {
        lastStressSig = stSig;
        renderStressSummary(data.latest_stress_test);
      }
    }

    await renderLiveTopology();

    if (data.latest_council_run) {
      const cr = data.latest_council_run;
      const crSig = `${cr.incident_id}:${cr.awaiting_hitl_approval}:${cr.hitl_rejected || false}:${cr.agent_4_executor?.status || ""}:${cr.agent_6_evo?.evolution_experience?.reward ?? ""}`;
      if (crSig !== lastCouncilSig) {
        lastCouncilSig = crSig;
        renderCouncilRun(cr);
      }
    }

    const hitlApprove = document.getElementById("btn-hitl-approve");
    const hitlReject = document.getElementById("btn-hitl-reject");
    const authStatus = document.getElementById("guardian-auth-status");
    if (data.has_pending_approval || data.latest_council_run?.awaiting_hitl_approval) {
      if (hitlApprove) hitlApprove.style.display = "inline-flex";
      if (hitlReject) hitlReject.style.display = "inline-flex";
      if (authStatus) {
        authStatus.innerHTML = `<span style="color:#fb7185;">🚨 GATE ARMED: Operator authorization required to apply synthesized patch.</span>`;
      }
    } else {
      if (hitlApprove) hitlApprove.style.display = "none";
      if (hitlReject) hitlReject.style.display = "none";
    }
  } catch (err) {
    console.warn("Status poll error:", err);
  } finally {
    isStatusPollBusy = false;
  }
}

async function runLoadSimulation() {
  const scenario = document.getElementById("sim-scenario-select")?.value || "pool_starvation";
  const numUsers = parseInt(document.getElementById("sim-users-select")?.value || "10", 10);
  const btn = document.getElementById("btn-run-sim");
  if (btn) { btn.disabled = true; btn.textContent = "⏳ Running Load..."; }
  try {
    const res = await fetch("/api/simulate/load", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ num_users: numUsers, scenario }),
    });
    const summary = await res.json();
    renderStressSummary(summary);
    if (summary.failed_requests > 0) {
      setDnaFaultState(true, `Fault triggered (${summary.failed_requests}/${summary.total_requests} failed): ${summary.first_error_type}`);
      showToast(`Fault triggered (${summary.failed_requests}/${summary.total_requests} failed): ${summary.first_error_type}. DNA turned Crimson!`, "error");
    } else {
      showToast(`Load test passed cleanly (${summary.total_requests}/${summary.total_requests} succeeded, P95 ${summary.p95_latency_ms}ms).`, "success");
    }
    await refreshSystemStatus();
    await pollLiveTelemetry();
    await pollLiveLogs();
  } catch (err) {
    showToast("Simulation failed: " + err, "error");
  } finally {
    if (btn) { btn.disabled = false; btn.textContent = "⚡ Simulate Load"; }
  }
}

async function runCouncilHeal() {
  const btn = document.getElementById("btn-run-council");
  if (btn) { btn.disabled = true; btn.textContent = "⏳ Healing..."; }
  try {
    const res = await fetch("/api/council/heal?grant_hitl=true", { method: "POST" });
    const data = await res.json();
    if (!res.ok) {
      showToast(data.detail || "No active incident — trigger Simulate Load first.", "error");
      return;
    }
    renderCouncilRun(data);
    await refreshSystemStatus();
    await loadIncidentHistory();
    await loadEvoOutcomes();
    await pollLiveLogs();
    showToast(`6-Agent Council finished for ${data.incident_id}!`, "success");
  } catch (err) {
    showToast("Council pipeline error: " + err, "error");
  } finally {
    if (btn) { btn.disabled = false; btn.textContent = "🧠 Run 6-Agent Council"; }
  }
}

async function resetBaseline() {
  try {
    const res = await fetch("/api/reset", { method: "POST" });
    const data = await res.json();
    lastStressSig = null;
    lastCouncilSig = null;
    lastLogsSig = null;
    setDnaFaultState(false);

    const proofBox = document.getElementById("backend-proof-box");
    const proofPill = document.getElementById("backend-proof-status");
    if (proofBox) proofBox.textContent = "Baseline reset to POOL_SIZE=2, MAX_OVERFLOW=0 on target_system/demo_app/config.py. Click ⚡ Simulate Load to trigger a fresh real fault.";
    if (proofPill) { proofPill.textContent = "IDLE"; proofPill.className = "status-pill pill-healthy"; }

    const stressBox = document.getElementById("stress-summary-box");
    const stressPill = document.getElementById("stress-summary-pill");
    if (stressBox) stressBox.textContent = "Target config reset on disk (POOL_SIZE=2, MAX_OVERFLOW=0). Ready for load simulation.";
    if (stressPill) { stressPill.textContent = "STANDBY"; stressPill.className = "status-pill pill-healthy"; }

    // Reset Tab 2 (RCA) & Tab 3 (IDE Diff / Guardian / Executor) cleanly
    const blastEl = document.getElementById("card-blast-metric");
    if (blastEl) blastEl.textContent = "0% Mesh";
    const tierEl = document.getElementById("card-tier-metric");
    if (tierEl) tierEl.textContent = "TIER 2";
    const execEl = document.getElementById("card-exec-metric");
    if (execEl) execEl.textContent = "READY";
    const rcaDom = document.getElementById("rca-dominant-bottleneck");
    if (rcaDom) rcaDom.textContent = "No active faults detected. Run a simulation or dispatch an SDK incident to inspect 4-signal convergence.";
    const rcaConf = document.getElementById("badge-rca-confidence");
    if (rcaConf) rcaConf.textContent = "CONFIDENCE: --";
    ["meter-ast", "meter-telemetry", "meter-config", "meter-rag"].forEach((m) => updateMeter(`${m}-val`, `${m}-bar`, 0));
    const hypGrid = document.getElementById("competing-hypotheses-grid");
    if (hypGrid) hypGrid.innerHTML = `<div class="hyp-card">Trigger an incident to inspect ranked competing hypotheses and refutation penalties.</div>`;
    const execTerm = document.getElementById("executor-terminal");
    if (execTerm) { execTerm.style.display = "none"; execTerm.textContent = ""; }
    const ideBadge = document.getElementById("ide-status-badge");
    if (ideBadge) ideBadge.textContent = "CODE STATE: LIVE";
    const guardAuth = document.getElementById("guardian-auth-status");
    if (guardAuth) guardAuth.textContent = "Awaiting incident dispatch...";
    const execSummary = document.getElementById("executor-summary-pill");
    if (execSummary) execSummary.textContent = "Worktree Clean | Rollback Traps Armed";

    showToast(data.message || "Baseline reset complete.", "success");
    await refreshSystemStatus();
    await loadInitialDiffPreview();
    await pollLiveTelemetry();
    await pollLiveLogs();
  } catch (err) {
    showToast("Reset error: " + err, "error");
  }
}

function renderStressSummary(summary) {
  const box = document.getElementById("stress-summary-box");
  const pill = document.getElementById("stress-summary-pill");
  if (!box || !summary) return;
  const failed = summary.failed_requests || 0;
  if (pill) {
    pill.textContent = failed > 0 ? `${summary.failure_rate_pct}% FAILURE` : "100% HEALTHY";
    pill.className = failed > 0 ? "status-pill pill-critical" : "status-pill pill-healthy";
  }
  box.textContent = [
    `Scenario:         ${summary.scenario}`,
    `Concurrency:      ${summary.total_requests} simultaneous tenants (POOL_SIZE=${summary.pool_size}, OVERFLOW=${summary.max_overflow})`,
    `Succeeded/Failed: ${summary.successful_requests} OK / ${summary.failed_requests} FAILED (${summary.failure_rate_pct}%)`,
    `Latency Avg/P95:  ${summary.avg_latency_ms} ms / ${summary.p95_latency_ms} ms`,
    summary.first_error_type ? `First Exception:  ${summary.first_error_type}: ${summary.first_error_msg}` : `Status:           Zero errors observed under concurrency load`,
  ].join("\n");
}

// ============================================================================
// LIVE TOPOLOGY (3D + 2D SVG FALLBACK + PRESET SWITCH)
// ============================================================================
async function switchTopologyPreset(preset) {
  try {
    const res = await fetch("/api/system/topology-preset", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ preset }),
    });
    const topo = await res.json();
    activeTopologyData = topo;
    syncThreeTopology(topo);
    renderTopologySvgFallback(topo);
    const pill = document.getElementById("globe-nodes-pill");
    if (pill) pill.textContent = `${topo.nodes.length} TOPO NODES`;
    showToast(`Switched topology mesh to '${preset}'.`, "info");
  } catch (err) {
    showToast("Topology preset switch failed: " + err, "error");
  }
}

async function renderLiveTopology() {
  try {
    const res = await fetch("/api/system/topology-live");
    const topo = await res.json();
    activeTopologyData = topo;

    if (webglActive) syncThreeTopology(topo);
    else renderTopologySvgFallback(topo);

    const badge = document.getElementById("badge-blast-radius");
    if (badge) {
      badge.textContent = `BLAST: ${topo.blast_radius_pct}%`;
      badge.className = topo.blast_radius_pct > 0 ? "status-pill pill-critical" : "status-pill pill-healthy";
    }

    const impactDesc = document.getElementById("topology-impact-desc");
    if (impactDesc) {
      impactDesc.textContent = topo.estimated_user_impact || `All ${topo.nodes ? topo.nodes.length : 0} nodes operational`;
      impactDesc.className = topo.blast_radius_pct > 0 ? "status-pill pill-critical" : "status-pill pill-cyan";
    }

    const pill = document.getElementById("globe-nodes-pill");
    if (pill && topo.nodes) pill.textContent = `${topo.nodes.length} MESH NODES`;

    if (selectedTopologyNodeId) {
      const selNode = topo.nodes.find((n) => n.id === selectedTopologyNodeId);
      if (selNode) populateNodeInspectionCard(selNode);
    }
  } catch (err) {
    console.warn("Topology fetch error:", err);
  }
}

function renderTopologySvgFallback(topo) {
  const svg = document.getElementById("topology-svg-fallback");
  if (!svg || !topo || !topo.nodes) return;
  let edgesHtml = "";
  topo.edges.forEach((e) => {
    const s = topo.nodes.find((n) => n.id === e.source);
    const t = topo.nodes.find((n) => n.id === e.target);
    if (s && t) {
      edgesHtml += `<line x1="${s.x}" y1="${s.y}" x2="${t.x}" y2="${t.y}" stroke="${e.healthy === false ? "#ff1e4d" : "#c084fc"}" stroke-opacity="0.45" stroke-width="2" stroke-dasharray="4,4" />`;
    }
  });
  let nodesHtml = "";
  topo.nodes.forEach((n) => {
    const fill = n.status === "critical" ? "#ff1e4d" : n.status === "degraded" ? "#f59e0b" : "#a855f7";
    nodesHtml += `<g style="cursor:pointer;" onclick="selectTopologyNode('${n.id}')"><circle cx="${n.x}" cy="${n.y}" r="14" fill="${fill}" stroke="#fbbf24" stroke-width="2" /><text x="${n.x}" y="${n.y + 26}" font-size="8" fill="#fdfaff" text-anchor="middle" font-family="Plus Jakarta Sans">${escapeHtml(n.label)}</text></g>`;
  });
  svg.innerHTML = edgesHtml + nodesHtml;
}

function selectTopologyNode(nodeId) {
  selectedTopologyNodeId = nodeId;
  if (activeTopologyData && activeTopologyData.nodes) {
    const n = activeTopologyData.nodes.find((node) => node.id === nodeId);
    if (n) populateNodeInspectionCard(n);
  }
}

function populateNodeInspectionCard(n) {
  const card = document.getElementById("node-inspection-card");
  if (!card) return;
  card.style.display = "block";
  const icons = { ingress: "🌐", gateway: "📡", service: "⚙️", database: "🗄️", cache: "⚡", queue: "📨" };
  document.getElementById("inspect-node-icon").textContent = icons[n.kind] || "🖥️";
  document.getElementById("inspect-node-name").textContent = n.label;
  document.getElementById("inspect-node-kind").textContent = (n.kind || "SERVICE").toUpperCase();
  const statusEl = document.getElementById("inspect-node-status");
  statusEl.textContent = (n.status || "HEALTHY").toUpperCase();
  statusEl.className = n.status === "critical" ? "status-pill pill-critical" : n.status === "degraded" ? "status-pill pill-warning" : "status-pill pill-healthy";
  document.getElementById("inspect-node-rps").textContent = `${Number(n.rps || 0).toFixed(1)} req/s`;
  document.getElementById("inspect-node-latency").textContent = `${Number(n.latency_ms || 0).toFixed(1)} ms`;
  document.getElementById("inspect-node-connections").textContent = n.active_connections ?? 0;
  document.getElementById("inspect-node-error-rate").textContent = `${Number(n.error_rate || 0).toFixed(1)}%`;
  document.getElementById("inspect-node-details").textContent =
    `${n.details || ""} ${n.dependencies && n.dependencies.length ? "| Downstream: " + n.dependencies.join(", ") : ""}`;
}

function closeNodeInspection() {
  selectedTopologyNodeId = null;
  const card = document.getElementById("node-inspection-card");
  if (card) card.style.display = "none";
}

// ============================================================================
// TELEMETRY SPARKLINE CHART & LIVE LOG STREAM
// ============================================================================
let isTelemetryPollBusy = false;
let isLogsPollBusy = false;
let lastLogsSig = null;

async function pollLiveTelemetry() {
  if (isTelemetryPollBusy) return;
  isTelemetryPollBusy = true;
  try {
    const res = await fetch("/api/system/live-telemetry");
    const data = await res.json();
    const countPill = document.getElementById("telemetry-count-pill");
    if (countPill) countPill.textContent = `${data.total_points || 0} Samples`;
    renderTelemetrySparkline(data.telemetry || []);

    const container = document.getElementById("connected-services-container");
    const targetDisplay = document.getElementById("target-service-display");
    if (container) {
      if (!data.registered_clients || data.registered_clients.length === 0) {
        container.textContent = "Standby — Import umbrella_sdk in any FastAPI/ASGI app (e.g. Umbrella-demo-app on Port 8002) to stream live telemetry.";
        if (targetDisplay) targetDisplay.textContent = "demo_booking_service";
      } else {
        const c0 = data.registered_clients[0];
        if (targetDisplay) targetDisplay.textContent = `${c0.service_name} (PID: ${c0.pid || "Live"})`;
        container.innerHTML = data.registered_clients
          .map((c) => `<div style="margin-bottom:6px;"><strong style="color:#fde68a;">● ${escapeHtml(c.service_name)}</strong> (PID ${c.pid || "Active"})<br><span style="color:#b4a5d6; font-size:0.68rem;">${escapeHtml(c.config_file || "config.py")}</span></div>`)
          .join("");
      }
    }
  } catch (err) {
    // quiet
  } finally {
    isTelemetryPollBusy = false;
  }
}

function renderTelemetrySparkline(samples) {
  const canvas = document.getElementById("telemetry-sparkline");
  if (!canvas) return;
  const rect = canvas.parentElement.getBoundingClientRect();
  canvas.width = Math.max(280, rect.width - 16);
  canvas.height = Math.max(110, rect.height - 16);
  const ctx = canvas.getContext("2d");
  const w = canvas.width;
  const h = canvas.height;
  ctx.clearRect(0, 0, w, h);

  if (!samples || samples.length === 0) {
    ctx.fillStyle = "#7c6ca1";
    ctx.font = "12px JetBrains Mono, monospace";
    ctx.fillText("Awaiting live telemetry samples...", 14, h / 2);
    return;
  }

  const ordered = [...samples].reverse();
  const vals = ordered.map((s) => Number(s.data?.utilization_pct ?? s.data?.p95_latency_ms ?? 10));
  const maxV = Math.max(100, ...vals);

  ctx.strokeStyle = "rgba(192,132,252,0.14)";
  ctx.lineWidth = 1;
  [0.25, 0.5, 0.75].forEach((f) => {
    ctx.beginPath();
    ctx.moveTo(0, h * f);
    ctx.lineTo(w, h * f);
    ctx.stroke();
  });

  const grad = ctx.createLinearGradient(0, 0, w, 0);
  grad.addColorStop(0, "#a855f7");
  grad.addColorStop(1, "#fbbf24");

  ctx.beginPath();
  ordered.forEach((s, idx) => {
    const x = ordered.length === 1 ? w / 2 : (idx / (ordered.length - 1)) * (w - 20) + 10;
    const y = h - 14 - (vals[idx] / maxV) * (h - 28);
    if (idx === 0) ctx.moveTo(x, y);
    else ctx.lineTo(x, y);
  });
  ctx.strokeStyle = grad;
  ctx.lineWidth = 2.4;
  ctx.stroke();

  const latest = ordered[ordered.length - 1];
  ctx.fillStyle = "#fde68a";
  ctx.font = "11px JetBrains Mono, monospace";
  ctx.fillText(`Latest Util: ${Number(latest.data?.utilization_pct ?? 0).toFixed(1)}% | Pool: ${latest.data?.pool_size ?? "--"} | ${latest.time_str || ""}`, 10, 14);
}

function setLogFilter(filterName) {
  currentLogFilter = filterName;
  document.querySelectorAll("#agent-filters-container .filter-chip").forEach((btn) => {
    btn.classList.toggle("active", btn.getAttribute("onclick")?.includes(`'${filterName}'`));
  });
  renderLogs();
}

function onLogSearchInput(val) {
  currentLogSearch = val ? val.trim().toLowerCase() : "";
  renderLogs();
}

async function pollLiveLogs() {
  if (isLogsPollBusy) return;
  isLogsPollBusy = true;
  try {
    const res = await fetch("/api/system/live-logs");
    const data = await res.json();
    if (!data.logs) return;
    allCachedLogs = data.logs;
    updateAgentLatenciesFromLogs(data.logs);
    renderLogs();
  } catch (err) {
    // quiet
  } finally {
    isLogsPollBusy = false;
  }
}

function updateAgentLatenciesFromLogs(logs) {
  const seen = new Set();
  for (let i = 0; i < logs.length; i++) {
    const l = logs[i];
    if (l.runtime_ms == null) continue;
    const src = (l.agent_id || l.source || "").toLowerCase();
    let targetId = null;
    if ((src.includes("rca") || src.includes("agent_1")) && !seen.has("rca")) { targetId = "agent-lat-rca"; seen.add("rca"); }
    else if ((src.includes("topo") || src.includes("agent_2")) && !seen.has("topo")) { targetId = "agent-lat-topo"; seen.add("topo"); }
    else if ((src.includes("plan") || src.includes("agent_3")) && !seen.has("plan")) { targetId = "agent-lat-plan"; seen.add("plan"); }
    else if ((src.includes("exec") || src.includes("agent_4")) && !seen.has("exec")) { targetId = "agent-lat-exec"; seen.add("exec"); }
    else if ((src.includes("guard") || src.includes("agent_5")) && !seen.has("guard")) { targetId = "agent-lat-guard"; seen.add("guard"); }
    else if ((src.includes("evo") || src.includes("agent_6")) && !seen.has("evo")) { targetId = "agent-lat-evo"; seen.add("evo"); }
    else if (src.includes("sdk") && !seen.has("sdk")) { targetId = "agent-lat-sdk"; seen.add("sdk"); }

    if (targetId) {
      const el = document.getElementById(targetId);
      if (el) el.textContent = `${Number(l.runtime_ms).toFixed(1)}ms`;
    }
  }
}

function renderLogs() {
  const container = document.getElementById("live-logs-container");
  if (!container) return;
  const filtered = (allCachedLogs || []).filter((log) => {
    if (currentLogFilter !== "all") {
      const aId = (log.agent_id || log.source || "").toLowerCase();
      if (!aId.includes(currentLogFilter)) return false;
    }
    if (currentLogSearch) {
      const msg = (log.message || "").toLowerCase();
      const src = (log.agent_id || log.source || "").toLowerCase();
      if (!msg.includes(currentLogSearch) && !src.includes(currentLogSearch)) return false;
    }
    return true;
  });

  const sig = `${currentLogFilter}|${currentLogSearch}|${filtered.length}|${filtered[0]?.id || ""}:${filtered[0]?.timestamp || ""}`;
  if (sig === lastLogsSig) return;
  lastLogsSig = sig;

  if (filtered.length === 0) {
    container.innerHTML = `<div style="color:var(--text-dim); font-size:0.74rem; padding:10px;">No matching live logs.</div>`;
    return;
  }

  container.innerHTML = filtered
    .map((log) => {
      const lat = log.runtime_ms != null ? `<span class="lat-chip">${Number(log.runtime_ms).toFixed(1)}ms</span>` : "";
      return `
        <div class="log-item">
          <div class="log-item-head">
            <strong style="font-size:0.68rem; color:var(--gold-bright);">${escapeHtml(log.source || log.agent_id)}</strong>
            <div style="display:flex; gap:6px; align-items:center;">
              ${lat}
              <span class="log-time">${escapeHtml(log.timestamp)}</span>
            </div>
          </div>
          <div class="log-msg-${escapeHtml(log.level || "INFO")}">${escapeHtml(log.message)}</div>
        </div>`;
    })
    .join("");
}

async function clearDashboardLogs() {
  await fetch("/api/system/clear-logs", { method: "POST" });
  pollLiveLogs();
}

// ============================================================================
// COUNCIL EXECUTION RENDERING
// ============================================================================
function renderCouncilRun(result) {
  if (!result) return;

  if (result.agent_1_rca && result.agent_1_rca.primary_causes?.length > 0) {
    const a1 = result.agent_1_rca;
    const cause = a1.primary_causes[0];
    document.getElementById("rca-dominant-bottleneck").textContent = cause.cause;
    document.getElementById("badge-rca-confidence").textContent = `CONFIDENCE: ${(a1.overall_confidence * 100).toFixed(1)}%`;
    document.getElementById("rca-code-pointer").textContent = `AST Pointer: ${cause.target_file || "config.py"}:${cause.line_number || 1}`;

    if (a1.correlated_signals) {
      const sigs = a1.correlated_signals;
      const pct = (s, defW) => (s ? Math.min(100, Math.round((s.confidence_contribution / (s.weight || defW)) * 100)) : 0);
      updateMeter("meter-ast-val", "meter-ast-bar", pct(sigs.signal_1_ast, 0.35));
      updateMeter("meter-telemetry-val", "meter-telemetry-bar", pct(sigs.signal_2_telemetry, 0.30));
      updateMeter("meter-config-val", "meter-config-bar", pct(sigs.signal_3_config, 0.20));
      updateMeter("meter-rag-val", "meter-rag-bar", pct(sigs.signal_4_rag, 0.15));

      const citations = sigs.signal_4_rag?.evidence?.citations || cause.supporting_signals?.rag_citations || [];
      const ragBox = document.getElementById("rca-rag-citations-box");
      if (ragBox && citations.length > 0) {
        ragBox.innerHTML = citations
          .map((c) => `<div style="margin-bottom:8px;"><strong style="color:#c084fc;">[${escapeHtml(c.repository)}]</strong> <span style="color:#fde68a;">${escapeHtml(c.file_path)}:${c.start_line || 1}</span> (RRF ${Number(c.rrf_score || 0).toFixed(5)})</div>`)
          .join("");
      }
    }

    const secPill = document.getElementById("rca-security-pill");
    const tempBox = document.getElementById("rca-temporal-box");
    if (a1.security_verdict && secPill) {
      const isAtk = a1.security_verdict.verdict === "SECURITY_ATTACK_DETECTED";
      secPill.textContent = a1.security_verdict.verdict || "BENIGN";
      secPill.className = isAtk ? "status-pill pill-critical" : "status-pill pill-healthy";
    }
    if (tempBox && a1.temporal_ordering) {
      tempBox.textContent = Object.entries(a1.temporal_ordering)
        .map(([k, v]) => `${k}: ${v}`)
        .join("\n") + (a1.security_verdict?.details ? `\n\nSecurity: ${a1.security_verdict.details}` : "");
    }

    const hypGrid = document.getElementById("competing-hypotheses-grid");
    const hyps = a1.competing_hypotheses || a1.primary_causes || [];
    if (hypGrid && hyps.length > 0) {
      hypGrid.innerHTML = hyps
        .slice(0, 6)
        .map((h, i) => `
          <div class="hyp-card ${i === 0 ? "top-rank" : ""}">
            <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:6px;">
              <strong style="font-size:0.78rem; color:${i === 0 ? "#fde68a" : "#e2d9f3"};">#${h.hypothesis_rank || i + 1} ${escapeHtml(h.hypothesis_id)}</strong>
              <span class="status-pill ${i === 0 ? "pill-cyan" : "pill-warning"}">${(Number(h.confidence) * 100).toFixed(1)}%</span>
            </div>
            <div style="font-size:0.75rem; margin-bottom:6px;">${escapeHtml(h.cause)}</div>
            <div style="font-size:0.69rem; color:#fde68a;"><strong>Supporting:</strong> ${(h.supporting_evidence || []).map(escapeHtml).join(" • ") || "None"}</div>
            <div style="font-size:0.69rem; color:#fb7185; margin-top:4px;"><strong>Contradicting:</strong> ${(h.contradicting_evidence || []).map(escapeHtml).join(" • ") || "None"}</div>
          </div>`)
        .join("");
    }
  }

  if (result.agent_2_topology?.blast_report) {
    const br = result.agent_2_topology.blast_report;
    const cardEl = document.getElementById("card-blast-metric");
    if (cardEl) cardEl.textContent = `${(br.blast_radius_score * 100).toFixed(0)}% (${br.impacted_node_ids.length}n)`;
  }

  if (result.agent_3_planner?.actions?.length > 0) {
    const act = result.agent_3_planner.actions[0];
    document.getElementById("card-tier-metric").textContent = act.risk_tier.replace("tier_", "T").split("_")[0].toUpperCase();
    renderDiffViewer(act);
  }

  if (result.agent_4_executor) {
    const a4 = result.agent_4_executor;
    const term = document.getElementById("executor-terminal");
    if (term) {
      term.style.display = "block";
      term.textContent = [
        `[AGENT 4 SANDBOXED EXECUTION & VERIFICATION]`,
        `Target File:   ${a4.target_file}`,
        `Status:        ${(a4.status || "applied").toUpperCase()}`,
        `Latency:       ${Number(a4.execution_time_ms || 0).toFixed(1)} ms`,
        `Verification:  ${a4.test_suite_passed ? "PASSED (0 Regression Errors)" : "FAILED (Rolled Back)"}`,
        `Rollback:      ${a4.rollback_executed ? "EXECUTED" : "Not Needed"}`,
        `Commit SHA:    ${a4.git_commit_sha || "auto-patch-applied"}`,
      ].join("\n");
    }
    document.getElementById("card-exec-metric").textContent = a4.test_suite_passed ? "100% PASS" : "ROLLBACK";
    document.getElementById("executor-summary-pill").innerHTML = `<span style="color:#fde68a;">✓ ${escapeHtml(a4.git_commit_sha || "Applied")}</span>`;
    document.getElementById("ide-status-badge").textContent = `CODE STATE: ${(a4.status || "APPLIED").toUpperCase()}`;
    document.getElementById("guardian-auth-status").innerHTML = `<span style="color:#fde68a;">✓ AUTHORIZED &amp; VERIFIED BY AGENT 4</span>`;
    if (a4.before_code || a4.unified_diff) renderDiffViewer(a4);
  }

  if (result.agent_6_evo?.evolution_experience) {
    const a6 = result.agent_6_evo;
    const exp = a6.evolution_experience;
    document.getElementById("badge-evo-reward").textContent = `REWARD: ${exp.reward >= 0 ? "+" : ""}${exp.reward.toFixed(1)}`;
    document.getElementById("card-evo-metric").textContent = `${exp.reward >= 0 ? "+" : ""}${exp.reward.toFixed(1)} R`;
    loadEvoConfig();
    if (a6.proactive_proposal) renderProactiveProposal(a6.proactive_proposal);
  }

  if (result.agent_latencies_ms) {
    const map = {
      agent_1_rca: "agent-lat-rca",
      agent_2_topology: "agent-lat-topo",
      agent_3_planner: "agent-lat-plan",
      agent_4_executor: "agent-lat-exec",
      agent_5_guardian: "agent-lat-guard",
      agent_6_evo: "agent-lat-evo",
    };
    Object.entries(map).forEach(([k, id]) => {
      if (result.agent_latencies_ms[k] != null) {
        const el = document.getElementById(id);
        if (el) el.textContent = `${Number(result.agent_latencies_ms[k]).toFixed(1)}ms`;
      }
    });
  }

  // Populate Tab 1 Live Backend Execution Proof panel
  const proofBox = document.getElementById("backend-proof-box");
  const proofPill = document.getElementById("backend-proof-status");
  if (proofBox) {
    const a1 = result.agent_1_rca?.primary_causes?.[0];
    const a2 = result.agent_2_topology?.blast_report;
    const a3 = result.agent_3_planner?.actions?.[0];
    const a4 = result.agent_4_executor;
    const a5 = result.agent_5_guardian;
    const a6 = result.agent_6_evo?.evolution_experience;
    if (proofPill) {
      const ok = a4 && a4.test_suite_passed;
      proofPill.textContent = ok ? "VERIFIED ON DISK" : (result.awaiting_hitl_approval ? "AWAITING HITL" : "PROCESSED");
      proofPill.className = ok ? "status-pill pill-healthy" : "status-pill pill-warning";
    }
    const verifyOut = a4?.stdout ? a4.stdout.trim().split("\n").slice(-3).join(" | ") : "";
    proofBox.textContent = [
      `Incident:     ${result.incident_id} (${result.service_name || "demo_booking_service"})`,
      `[A1 RCA]      ${a1 ? `${a1.hypothesis_id} (${(result.agent_1_rca.overall_confidence * 100).toFixed(1)}%) -> ${a1.cause}` : "--"}`,
      `[A2 Topo]     Root=${a2?.root_node_id || "--"} | Blast=${a2 ? (a2.blast_radius_score * 100).toFixed(1) : 0}% (${a2?.impacted_node_ids?.length ?? 0} nodes)`,
      `[A3 Plan]     ${a3 ? `${a3.action_id} [${a3.risk_tier}] -> ${a3.target_file}` : "--"}`,
      `[A5 Guard]    Approved=${a5?.approved} | ${a5?.reason || "--"}`,
      `[A4 Exec]     ${a4 ? `${a4.status.toUpperCase()} in ${Number(a4.execution_time_ms || 0).toFixed(1)}ms | Test Suite: ${a4.test_suite_passed ? "PASSED (exit 0)" : "FAILED"} | Commit: ${a4.git_commit_sha}` : "Pending HITL authorization"}`,
      verifyOut ? `[Verify Out]  ${verifyOut}` : null,
      `[A6 EVO]      ${a6 ? `SQLite Outcome Recorded | Reward: ${a6.reward >= 0 ? "+" : ""}${a6.reward.toFixed(1)} | Q-Weight: ${a6.learned_weight.toFixed(3)}` : "Waiting for execution outcome"}`,
    ].filter(Boolean).join("\n");
  }
}

function updateMeter(labelId, barId, pct) {
  const lbl = document.getElementById(labelId);
  const bar = document.getElementById(barId);
  if (lbl) lbl.textContent = `${pct}%`;
  if (bar) bar.style.width = `${pct}%`;
}

// ============================================================================
// IDE DIFF VIEWER & HITL GATE
// ============================================================================
async function loadInitialDiffPreview() {
  try {
    const res = await fetch("/api/council/diff-preview");
    const data = await res.json();
    renderDiffViewer(data);
  } catch (err) {
    console.warn("Diff preview error:", err);
  }
}

function switchDiffView(mode) {
  const split = document.getElementById("ide-split-container");
  const uni = document.getElementById("ide-unified-container");
  document.getElementById("btn-view-split")?.classList.toggle("active", mode === "split");
  document.getElementById("btn-view-unified")?.classList.toggle("active", mode !== "split");
  if (split) split.style.display = mode === "split" ? "grid" : "none";
  if (uni) uni.style.display = mode === "split" ? "none" : "block";
}

function renderDiffViewer(action) {
  if (!action) return;
  if (action.target_file) {
    const parts = action.target_file.split(/[\/\\]/);
    document.getElementById("ide-filename").textContent = parts[parts.length - 1];
    document.getElementById("ide-filepath").textContent = action.target_file;
  }
  if (action.risk_tier) document.getElementById("badge-risk-tier").textContent = action.risk_tier.toUpperCase();
  if (action.verification_command) document.getElementById("verification-cmd").textContent = action.verification_command;
  if (action.unified_diff) document.getElementById("ide-unified-container").textContent = action.unified_diff;

  const beforeLines = (action.before_code || "").split("\n");
  const afterLines = (action.after_code || "").split("\n");
  const afterSet = new Set(afterLines.map((l) => l.trim()));
  const beforeSet = new Set(beforeLines.map((l) => l.trim()));

  let dels = 0, adds = 0;
  document.getElementById("ide-before-body").innerHTML = beforeLines
    .map((line, i) => {
      const isDel = line.trim().length > 0 && (!afterSet.has(line.trim()) || afterLines[i]?.trim() !== line.trim());
      if (isDel) dels++;
      return `<div class="${isDel ? "ide-line ide-line-del" : "ide-line"}"><span class="ide-ln">${i + 1}</span><span>${isDel ? "- " : "  "}${escapeHtml(line)}</span></div>`;
    })
    .join("");
  document.getElementById("ide-after-body").innerHTML = afterLines
    .map((line, i) => {
      const isAdd = line.trim().length > 0 && (!beforeSet.has(line.trim()) || beforeLines[i]?.trim() !== line.trim());
      if (isAdd) adds++;
      return `<div class="${isAdd ? "ide-line ide-line-add" : "ide-line"}"><span class="ide-ln">${i + 1}</span><span>${isAdd ? "+ " : "  "}${escapeHtml(line)}</span></div>`;
    })
    .join("");
  document.getElementById("ide-line-stats").innerHTML = `<span style="color:#fb7185;">-${dels}</span> <span style="color:#fde68a;">+${adds}</span>`;
}

async function approveAndExecute(grant = true) {
  try {
    const res = await fetch("/api/council/approve-action", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ action_id: "ACT-HITL", grant_approval: grant }),
    });
    const result = await res.json();
    if (!grant) {
      showToast("Remediation rejected by operator. No files mutated.", "info");
    } else {
      renderCouncilRun(result);
      showToast("Patch authorized, verified, and applied by Agent 4!", "success");
    }
    await refreshSystemStatus();
    await pollLiveLogs();
  } catch (err) {
    showToast("HITL execution error: " + err, "error");
  }
}

// ============================================================================
// AGENT 6 EVO, BENCHMARK, OUTCOMES & POLICY ROLLBACK
// ============================================================================
async function loadEvoConfig() {
  try {
    const res = await fetch("/api/evo/config");
    const data = await res.json();
    const s = data.stats || {};
    const modeSel = document.getElementById("evo-mode-select");
    if (modeSel && s.bandit_mode) modeSel.value = s.bandit_mode;
    const statusEvo = document.getElementById("agent-status-evo");
    if (statusEvo && s.bandit_mode) statusEvo.textContent = s.bandit_mode.toUpperCase();

    const box = document.getElementById("evo-stats-box");
    if (box) {
      box.textContent = [
        `Bandit Mode:       ${(s.bandit_mode || "shadow").toUpperCase()}`,
        `Active Version:    ${s.active_policy_version || "v1.0.0-initial"}`,
        `Total Experiences: ${s.total_experiences ?? 0} | Success Rate: ${s.success_rate_pct ?? 0}%`,
        `Bandit Updates:    ${s.bandit_total_updates ?? 0} | Arms: ${(s.bandit_arms || []).join(", ") || "cold-start"}`,
      ].join("\n");
    }
  } catch (err) {
    // quiet
  }
}

async function onBanditModeChange() {
  const mode = document.getElementById("evo-mode-select")?.value || "shadow";
  const res = await fetch("/api/evo/set-mode", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ mode }),
  });
  if (res.ok) {
    showToast(`Agent 6 Bandit mode switched to ${mode.toUpperCase()}.`, "success");
    loadEvoConfig();
    refreshSystemStatus();
  }
}

async function onTimeFrameChange() {
  const val = document.getElementById("evo-timeframe-select")?.value || "24h";
  const res = await fetch("/api/evo/set-window", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ time_frame: val }),
  });
  const data = await res.json();
  if (data.proposal) renderProactiveProposal(data.proposal);
  else {
    document.getElementById("evo-proposal-box").textContent = `Window ${val}: Awaiting sufficient stress events before recommending proactive refactor.`;
    document.getElementById("btn-approve-evo").style.display = "none";
  }
}

function renderProactiveProposal(prop) {
  const box = document.getElementById("evo-proposal-box");
  const btn = document.getElementById("btn-approve-evo");
  if (box) {
    box.innerHTML = `<strong style="color:#fbbf24;">${escapeHtml(prop.proposal_id)}</strong><br>${escapeHtml(prop.justification)}<pre style="color:#c084fc; margin-top:6px;">${escapeHtml(prop.unified_diff || "")}</pre>`;
  }
  if (btn) btn.style.display = "inline-flex";
}

async function approveEvolution() {
  const res = await fetch("/api/evo/approve", { method: "POST" });
  const data = await res.json();
  showToast(data.message || "Evolution merged.", "success");
  document.getElementById("btn-approve-evo").style.display = "none";
  refreshSystemStatus();
}

async function loadPolicyVersionsList() {
  const box = document.getElementById("policy-versions-box");
  if (!box) return;
  try {
    const res = await fetch("/api/evo/policy-versions");
    const data = await res.json();
    if (!data.versions || data.versions.length === 0) {
      box.textContent = `Active: ${data.active_version || "v1.0.0-initial"} (${data.mode || "shadow"})\nNo saved policy snapshots in OutcomeStore yet.`;
      return;
    }
    box.innerHTML = data.versions
      .map((v) => {
        const isAct = v.version_tag === data.active_version;
        return `<div style="display:flex; justify-content:space-between; align-items:center; padding:4px 0; border-bottom:1px solid rgba(192,132,252,0.12);">
          <span><strong style="color:${isAct ? "#fde68a" : "#e2d9f3"};">${escapeHtml(v.version_tag)}</strong> (${v.total_samples_trained ?? 0} samples)</span>
          ${isAct ? `<span class="status-pill pill-healthy">ACTIVE</span>` : `<button class="btn-cyber" style="padding:2px 8px; font-size:0.66rem;" onclick="rollbackToPolicyVersion('${escapeHtml(v.version_tag)}')">Rollback</button>`}
        </div>`;
      })
      .join("");
  } catch (err) {
    box.textContent = "Failed to load policy versions.";
  }
}

async function rollbackToPolicyVersion(versionTag) {
  const res = await fetch("/api/evo/rollback", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ version_tag: versionTag }),
  });
  if (res.ok) {
    showToast(`Rolled back Agent 6 policy to ${versionTag}`, "success");
    loadPolicyVersionsList();
    loadEvoConfig();
  }
}

async function refreshEvoBenchmark() {
  const box = document.getElementById("evo-benchmark-box");
  if (!box) return;
  try {
    const res = await fetch("/api/evo/benchmark");
    const data = await res.json();
    if (data.comparison) {
      const c = data.comparison;
      const sigma = data.held_out_evaluation?.learned_policy?.epistemic_uncertainty?.mean?.toFixed(3) ?? "N/A";
      box.textContent = [
        `Held-Out Recovery: ${(c.recovery_success_rate.learned * 100).toFixed(1)}% (Baseline ${(c.recovery_success_rate.baseline * 100).toFixed(1)}%)`,
        `Mean Latency:      ${c.mean_latency_ms.learned.toFixed(1)}ms (Baseline ${c.mean_latency_ms.baseline.toFixed(1)}ms)`,
        `Unsafe Rejection:  ${(c.unsafe_rejection_rate.learned * 100).toFixed(1)}% | Epistemic σ: ${sigma}`,
        `Scenarios:         ${data.scenarios_evaluated} (Train + Held-Out Zero-Leakage)`,
      ].join("\n");
    } else {
      box.textContent = data.message || "Run evaluate_policy.py to populate benchmark.";
    }
  } catch (err) {
    // quiet
  }
}

async function loadEvoOutcomes() {
  const tbody = document.getElementById("evo-outcomes-tbody");
  if (!tbody) return;
  try {
    const res = await fetch("/api/evo/outcomes?limit=15");
    const data = await res.json();
    if (!data.outcomes || data.outcomes.length === 0) {
      tbody.innerHTML = `<tr><td colspan="6" style="color:var(--text-dim);">No outcomes recorded in SQLite yet.</td></tr>`;
      return;
    }
    tbody.innerHTML = data.outcomes
      .map(
        (o) => `<tr>
        <td><code>${escapeHtml(o.outcome_id)}</code></td>
        <td>${escapeHtml(o.selected_action_id)}</td>
        <td>${escapeHtml(o.guardian_risk_tier)}</td>
        <td><span class="status-pill ${o.verified_recovery ? "pill-healthy" : "pill-critical"}">${o.verified_recovery ? "PASS" : "FAIL"}</span></td>
        <td>${Number(o.recovery_latency_ms || 0).toFixed(1)} ms</td>
        <td style="color:${o.reward >= 0 ? "#fde68a" : "#fb7185"}; font-weight:700;">${o.reward >= 0 ? "+" : ""}${Number(o.reward).toFixed(1)}</td>
      </tr>`
      )
      .join("");
  } catch (err) {
    // quiet
  }
}

// ============================================================================
// HYBRID RAG, GENESIS DNA CAPSULES & INCIDENT HISTORY
// ============================================================================
async function searchRAG(overrideQuery) {
  const input = document.getElementById("rag-search-input");
  const q = overrideQuery || input?.value || "connection pool timeout exhaustion";
  if (input && !overrideQuery) input.value = q;
  try {
    const res = await fetch(`/api/rag/search?query=${encodeURIComponent(q)}&top_k=6`);
    const data = await res.json();
    const meta = document.getElementById("rag-meta-line");
    if (meta && data.total_chunks_indexed) {
      meta.textContent = `Indexed Corpus: ${Number(data.total_chunks_indexed).toLocaleString()} chunks | Query Latency: ${data.search_time_ms} ms | Dual-Stream BM25 + FAISS RRF`;
    }
    const container = document.getElementById("rag-results-container");
    if (!data.hits || data.hits.length === 0) {
      container.innerHTML = `<div class="code-console">No matching chunks found.</div>`;
      return;
    }
    container.innerHTML = data.hits
      .map(
        (h) => `<div class="code-console" style="max-height:175px; overflow-y:auto;">
          <strong style="color:#c084fc;">[${escapeHtml(h.repository)}]</strong><br>
          <span style="color:#fde68a;">${escapeHtml(h.file_path)}:${h.start_line || 1}-${h.end_line || 1}</span><br>
          <span style="color:#b4a5d6; font-size:0.68rem;">RRF: ${h.rrf_score} | BM25 #${h.bm25_rank ?? "-"} | Vec #${h.vector_rank ?? "-"}</span><br>
          <div style="margin-top:6px;">${escapeHtml(h.preview)}</div>
        </div>`
      )
      .join("");
  } catch (err) {
    showToast("RAG search error: " + err, "error");
  }
}

async function loadCapsuleRegistry() {
  const box = document.getElementById("capsule-list-box");
  if (!box) return;
  try {
    const res = await fetch("/api/capsule/list");
    const data = await res.json();
    if (!data.capsules || data.capsules.length === 0) {
      box.textContent = "No DNA capsules archived yet.";
      return;
    }
    box.innerHTML = data.capsules
      .slice(0, 8)
      .map(
        (c) => `<div style="padding:4px 0; border-bottom:1px solid rgba(192,132,252,0.12);">
          <strong style="color:#fde68a;">${escapeHtml(c.archive_name)}</strong> (${c.size_kb} KB, ${c.total_files ?? "?"} files)<br>
          <span style="color:#b4a5d6; font-size:0.67rem;">SHA-256: ${escapeHtml((c.master_sha256 || "").slice(0, 24))}...</span>
        </div>`
      )
      .join("");
  } catch (err) {
    // quiet
  }
}

async function createDNACapsule() {
  const box = document.getElementById("capsule-status-box");
  if (box) box.textContent = "Packaging System DNA Capsule with SHA-256 verification...";
  const res = await fetch("/api/capsule/create", { method: "POST" });
  const data = await res.json();
  if (box) {
    box.textContent = `Capsule Created: ${data.capsule_id}\nSize: ${(data.archive_bytes / 1024).toFixed(1)} KB | Files: ${data.total_files}\nSHA-256: ${data.master_sha256}`;
  }
  showToast(`DNA Capsule ${data.capsule_id} sealed!`, "success");
  loadCapsuleRegistry();
}

async function resurrectFromCapsule() {
  const box = document.getElementById("capsule-status-box");
  if (box) box.textContent = "Executing bare-metal Genesis resurrection & SHA-256 verification...";
  const res = await fetch("/api/capsule/restore", { method: "POST" });
  const data = await res.json();
  if (box) {
    box.textContent = `RESURRECTED from ${data.capsule_source} in ${data.resurrection_time_ms} ms\nArtifacts: ${data.total_artifacts_restored}\nRAG: ${data.subsystem_health?.central_hybrid_rag} | EVO: ${data.subsystem_health?.agent_6_evolution_memory} | DB: ${data.subsystem_health?.relational_database}`;
  }
  showToast(`Genesis resurrection completed in ${data.resurrection_time_ms} ms!`, "success");
  refreshSystemStatus();
}

async function loadIncidentHistory() {
  const box = document.getElementById("incident-history-box");
  if (!box) return;
  try {
    const res = await fetch("/api/incidents/history?limit=15");
    const data = await res.json();
    if (!data.incidents || data.incidents.length === 0) {
      box.textContent = "No incidents recorded in current session yet.";
      return;
    }
    box.innerHTML = data.incidents
      .map(
        (inc) => `<div style="padding:5px 0; border-bottom:1px solid rgba(192,132,252,0.12);">
          <strong style="color:#c084fc;">${escapeHtml(inc.incident_id)}</strong> [${escapeHtml(inc.service_name)}] — <span style="color:#fde68a;">${escapeHtml(inc.status)}</span><br>
          <span style="color:#e2d9f3;">${escapeHtml(inc.cause)}</span> (Conf ${(Number(inc.confidence || 0) * 100).toFixed(0)}%, Blast ${(Number(inc.blast_radius_score || 0) * 100).toFixed(0)}%)
        </div>`
      )
      .join("");
  } catch (err) {
    // quiet
  }
}

function escapeHtml(str) {
  if (str == null) return "";
  return String(str).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
}

// ============================================================================
// CINEMATIC 3D UMBRELLA CORNER-ASSEMBLY LANDING ENGINE
// ============================================================================
let introRafId = null;
let introRenderer = null;
let introDismissed = false;
let introWatchdogTimer = null;

function dismissCinematicIntro() {
  if (introDismissed) return;
  introDismissed = true;
  if (introWatchdogTimer) {
    clearTimeout(introWatchdogTimer);
    introWatchdogTimer = null;
  }

  const overlay = document.getElementById("umbrella-cinematic-intro");
  const appShell = document.getElementById("app-shell");

  // Start dashboard hydration right as we reveal
  hydrateDashboardOnce();

  requestAnimationFrame(() => {
    if (appShell) appShell.classList.remove("intro-hidden");
    if (overlay) overlay.classList.add("is-exiting");
  });

  if (overlay) {
    setTimeout(() => {
      overlay.classList.add("is-gone");
      if (introRafId !== null) {
        cancelAnimationFrame(introRafId);
        introRafId = null;
      }
      if (introRenderer) {
        try { introRenderer.dispose(); } catch {}
        introRenderer = null;
      }
      if (typeof resizeThreeViewport === "function") resizeThreeViewport();
    }, 820);
  }
}

function replayCinematicIntro() {
  const overlay = document.getElementById("umbrella-cinematic-intro");
  const appShell = document.getElementById("app-shell");
  const typo = document.getElementById("intro-typography");
  const statusLine = document.getElementById("intro-status-line");
  if (!overlay) return;
  introDismissed = false;
  if (typo) typo.classList.remove("is-visible");
  if (statusLine) statusLine.textContent = "CONVERGING SYSTEM COMPONENTS";
  overlay.classList.remove("is-gone", "is-exiting");
  if (appShell) appShell.classList.add("intro-hidden");
  startCinematicUmbrellaIntro();
}

function startCanvas2DUmbrellaIntroFallback(canvas, typo, statusLine) {
  const ctx = canvas.getContext("2d");
  if (!ctx) {
    dismissCinematicIntro();
    return;
  }
  const w = (canvas.width = window.innerWidth || 1440);
  const h = (canvas.height = window.innerHeight || 900);
  const cx = w * 0.5;
  const cy = h * 0.44;
  const radius = Math.min(w, h) * 0.21;
  const gores = Array.from({ length: 8 }, (_, k) => ({
    angle: (k / 8) * Math.PI * 2,
    ox: (k % 2 === 0 ? -1 : 1) * (w * 0.52),
    oy: (k < 4 ? -1 : 1) * (h * 0.48),
  }));
  let start = null;
  let typoShown = false;

  const drawFallback = (now) => {
    if (introDismissed) return;
    if (start === null) start = now;
    const elapsed = (now - start) / 1000.0;
    const t = Math.min(1, elapsed / 1.85);
    const e = 1 - Math.pow(2, -10 * t);
    ctx.clearRect(0, 0, w, h);

    // Subtle royal backdrop glow
    const rg = ctx.createRadialGradient(cx, cy, 10, cx, cy, radius * 2.2);
    rg.addColorStop(0, "rgba(168, 85, 247, 0.25)");
    rg.addColorStop(1, "rgba(4, 1, 10, 0)");
    ctx.fillStyle = rg;
    ctx.fillRect(0, 0, w, h);

    // Shaft & J-handle converging from bottom-left
    const sx = cx + (1 - e) * (-w * 0.35);
    const sy = cy + (1 - e) * (h * 0.38);
    ctx.strokeStyle = "#fbbf24";
    ctx.lineWidth = 4;
    ctx.beginPath();
    ctx.moveTo(sx, sy - radius * 0.55);
    ctx.lineTo(sx, sy + radius * 0.95);
    ctx.arc(sx - 18, sy + radius * 0.95, 18, 0, Math.PI, false);
    ctx.stroke();

    // Canopy wedges flying in from corners
    gores.forEach((g, idx) => {
      const gx = cx + (1 - e) * g.ox;
      const gy = cy + (1 - e) * g.oy;
      const a0 = -Math.PI + (idx / 8) * Math.PI;
      const a1 = -Math.PI + ((idx + 1) / 8) * Math.PI;
      ctx.beginPath();
      ctx.moveTo(gx, gy - radius * 0.15);
      ctx.arc(gx, gy + radius * 0.22, radius, a0, a1);
      ctx.closePath();
      ctx.fillStyle = idx % 2 === 0 ? "rgba(109, 40, 217, 0.92)" : "rgba(76, 29, 149, 0.94)";
      ctx.fill();
      ctx.strokeStyle = "#fbbf24";
      ctx.lineWidth = 2;
      ctx.stroke();
    });

    if (elapsed >= 1.65 && !typoShown) {
      typoShown = true;
      if (typo) typo.classList.add("is-visible");
      if (statusLine) statusLine.textContent = "6-AGENT COUNCIL ARMED • GENOME LOCKED";
    }
    if (elapsed >= 3.0) {
      dismissCinematicIntro();
      return;
    }
    introRafId = requestAnimationFrame(drawFallback);
  };
  introRafId = requestAnimationFrame(drawFallback);
}

function startCinematicUmbrellaIntro() {
  const overlay = document.getElementById("umbrella-cinematic-intro");
  const canvas = document.getElementById("intro-3d-canvas");
  const typo = document.getElementById("intro-typography");
  const statusLine = document.getElementById("intro-status-line");

  if (!overlay || !canvas) {
    dismissCinematicIntro();
    return;
  }

  introDismissed = false;
  if (introWatchdogTimer) clearTimeout(introWatchdogTimer);
  // Guarantee reveal within 4.8s even if a background browser tab pauses rAF
  introWatchdogTimer = setTimeout(() => {
    dismissCinematicIntro();
  }, 4800);

  if (introRafId !== null) cancelAnimationFrame(introRafId);
  if (introRenderer) {
    try { introRenderer.dispose(); } catch {}
    introRenderer = null;
  }

  if (typeof THREE === "undefined") {
    startCanvas2DUmbrellaIntroFallback(canvas, typo, statusLine);
    return;
  }

  const w = window.innerWidth || 1440;
  const h = window.innerHeight || 900;

  let scene, camera;
  try {
    scene = new THREE.Scene();
    camera = new THREE.PerspectiveCamera(40, w / h, 0.1, 250);
    camera.position.set(0, 1.35, 24.5);
    camera.lookAt(0, -0.25, 0);

    introRenderer = new THREE.WebGLRenderer({
      canvas,
      antialias: true,
      alpha: true,
      powerPreference: "high-performance",
    });
  } catch (webglErr) {
    console.warn("WebGL intro unavailable, using 2D Canvas fallback:", webglErr);
    startCanvas2DUmbrellaIntroFallback(canvas, typo, statusLine);
    return;
  }

  introRenderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 1.75));
  introRenderer.setSize(w, h);
  if (THREE.ACESFilmicToneMapping) {
    introRenderer.toneMapping = THREE.ACESFilmicToneMapping;
    introRenderer.toneMappingExposure = 1.28;
  }

  // Balanced low-overhead studio lighting (zero clearcoat shader stall)
  scene.add(new THREE.HemisphereLight(0xfde68a, 0x2e1065, 0.85));
  const keyLight = new THREE.DirectionalLight(0xfffbeb, 1.85);
  keyLight.position.set(10, 18, 14);
  scene.add(keyLight);

  const goldRim = new THREE.PointLight(0xfbbf24, 2.6, 58);
  goldRim.position.set(-14, 6, 10);
  scene.add(goldRim);

  const purpleRim = new THREE.PointLight(0xa855f7, 2.5, 58);
  purpleRim.position.set(14, -4, 8);
  scene.add(purpleRim);

  // Fast PBR Materials (Royal Silk + 24k Brushed Gold + Obsidian Carbon)
  const silkPurpleMat = new THREE.MeshStandardMaterial({
    color: new THREE.Color("#6d28d9"),
    emissive: new THREE.Color("#240b4d"),
    metalness: 0.38,
    roughness: 0.22,
    side: THREE.DoubleSide,
  });

  const silkDeepMat = new THREE.MeshStandardMaterial({
    color: new THREE.Color("#4c1d95"),
    emissive: new THREE.Color("#160533"),
    metalness: 0.44,
    roughness: 0.18,
    side: THREE.DoubleSide,
  });

  const goldMat = new THREE.MeshStandardMaterial({
    color: new THREE.Color("#fbbf24"),
    emissive: new THREE.Color("#78350f"),
    emissiveIntensity: 0.26,
    metalness: 0.94,
    roughness: 0.15,
  });

  const obsidianMat = new THREE.MeshStandardMaterial({
    color: new THREE.Color("#130924"),
    metalness: 0.65,
    roughness: 0.22,
  });

  const umbrellaRoot = new THREE.Group();
  umbrellaRoot.position.set(0, 0.65, 0);
  scene.add(umbrellaRoot);

  const parts = [];
  const cornerOrigins = [
    new THREE.Vector3(-27, 16.5, 9),
    new THREE.Vector3(27, 16.5, 9),
    new THREE.Vector3(-27, -15.5, 11),
    new THREE.Vector3(27, -15.5, 11),
    new THREE.Vector3(-23, 14.5, -13),
    new THREE.Vector3(23, 14.5, -13),
    new THREE.Vector3(-23, -14.5, -11),
    new THREE.Vector3(23, -14.5, -11),
  ];

  const registerPart = (obj, cornerIdx, stagger, arcLift = 3.2) => {
    const origin = cornerOrigins[cornerIdx % cornerOrigins.length].clone();
    origin.x += (Math.random() - 0.5) * 4.0;
    origin.y += (Math.random() - 0.5) * 3.0;
    origin.z += (Math.random() - 0.5) * 4.5;

    const mid = origin.clone().multiplyScalar(0.45);
    mid.y += (cornerIdx % 2 === 0 ? 1 : -1) * arcLift;
    mid.z += 3.8;

    const startRot = new THREE.Euler(
      (Math.random() - 0.5) * Math.PI * 2.0,
      (Math.random() - 0.5) * Math.PI * 2.0,
      (Math.random() - 0.5) * Math.PI * 1.4
    );
    obj.position.copy(origin);
    obj.rotation.copy(startRot);
    umbrellaRoot.add(obj);
    parts.push({ obj, origin, mid, startRot, stagger });
  };

  const R = 5.6;
  const H = 2.35;
  const APEX_Y = 2.95;
  const N_GORES = 8;

  const domeY = (rFrac, uFrac) => {
    const baseDrop = H * Math.pow(rFrac, 1.65);
    const tension = 0.14 * Math.sin(uFrac * Math.PI) * Math.pow(rFrac, 1.3);
    const hemLift = 0.16 * Math.sin(uFrac * Math.PI) * Math.pow(rFrac, 3.0);
    return APEX_Y - baseDrop - tension + hemLift;
  };

  const buildGoreGeometry = (goreIdx) => {
    const a0 = (goreIdx / N_GORES) * Math.PI * 2;
    const a1 = ((goreIdx + 1) / N_GORES) * Math.PI * 2;
    const segU = 7;
    const segR = 12;
    const positions = [];
    const indices = [];

    for (let ir = 0; ir <= segR; ir++) {
      const rFrac = ir / segR;
      const rad = R * rFrac;
      for (let iu = 0; iu <= segU; iu++) {
        const uFrac = iu / segU;
        const theta = a0 + (a1 - a0) * uFrac;
        positions.push(Math.cos(theta) * rad, domeY(rFrac, uFrac), Math.sin(theta) * rad);
      }
    }

    for (let ir = 0; ir < segR; ir++) {
      for (let iu = 0; iu < segU; iu++) {
        const row0 = ir * (segU + 1) + iu;
        const row1 = (ir + 1) * (segU + 1) + iu;
        indices.push(row0, row1, row0 + 1);
        indices.push(row0 + 1, row1, row1 + 1);
      }
    }

    const geom = new THREE.BufferGeometry();
    geom.setAttribute("position", new THREE.Float32BufferAttribute(positions, 3));
    geom.setIndex(indices);
    geom.computeVertexNormals();
    return geom;
  };

  for (let k = 0; k < N_GORES; k++) {
    registerPart(
      new THREE.Mesh(buildGoreGeometry(k), k % 2 === 0 ? silkPurpleMat : silkDeepMat),
      k,
      k * 0.015,
      4.0
    );
  }

  const tipGeo = new THREE.SphereGeometry(0.095, 10, 10);
  for (let k = 0; k < N_GORES; k++) {
    const theta = (k / N_GORES) * Math.PI * 2;
    const ribPts = [];
    for (let s = 0; s <= 12; s++) {
      const rf = s / 12;
      const rad = R * rf;
      ribPts.push(new THREE.Vector3(Math.cos(theta) * rad, domeY(rf, 0) + 0.025, Math.sin(theta) * rad));
    }
    const ribGroup = new THREE.Group();
    ribGroup.add(new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(ribPts), 20, 0.042, 7, false), goldMat));

    const tipSphere = new THREE.Mesh(tipGeo, goldMat);
    tipSphere.position.copy(ribPts[ribPts.length - 1]);
    ribGroup.add(tipSphere);

    const midPt = ribPts[7];
    const runnerPt = new THREE.Vector3(Math.cos(theta) * 0.14, 0.45, Math.sin(theta) * 0.14);
    ribGroup.add(new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3([runnerPt, midPt]), 4, 0.024, 6, false), goldMat));

    registerPart(ribGroup, (k + 3) % 8, 0.035 + k * 0.014, 2.6);
  }

  const shaftGroup = new THREE.Group();
  const shaftMesh = new THREE.Mesh(new THREE.CylinderGeometry(0.085, 0.085, 6.9, 16), goldMat);
  shaftMesh.position.y = -0.35;
  shaftGroup.add(shaftMesh);
  const runnerMesh = new THREE.Mesh(new THREE.CylinderGeometry(0.18, 0.18, 0.34, 16), obsidianMat);
  runnerMesh.position.y = 0.45;
  shaftGroup.add(runnerMesh);
  const runnerRing = new THREE.Mesh(new THREE.TorusGeometry(0.19, 0.035, 8, 22), goldMat);
  runnerRing.rotation.x = Math.PI / 2;
  runnerRing.position.y = 0.45;
  shaftGroup.add(runnerRing);
  registerPart(shaftGroup, 2, 0.05, 2.4);

  const spireGroup = new THREE.Group();
  const spireCone = new THREE.Mesh(new THREE.ConeGeometry(0.14, 0.95, 18), goldMat);
  spireCone.position.y = APEX_Y + 0.46;
  spireGroup.add(spireCone);
  const crownCollar = new THREE.Mesh(new THREE.TorusGeometry(0.28, 0.06, 10, 24), goldMat);
  crownCollar.rotation.x = Math.PI / 2;
  crownCollar.position.y = APEX_Y + 0.02;
  spireGroup.add(crownCollar);
  registerPart(spireGroup, 1, 0.10, 3.0);

  const handleGroup = new THREE.Group();
  const jPts = [
    new THREE.Vector3(0, -3.75, 0),
    new THREE.Vector3(0, -4.45, 0),
    new THREE.Vector3(-0.18, -5.05, 0),
    new THREE.Vector3(-0.68, -5.25, 0),
    new THREE.Vector3(-1.12, -4.95, 0),
    new THREE.Vector3(-1.16, -4.42, 0),
  ];
  handleGroup.add(new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(jPts), 24, 0.165, 12, false), obsidianMat));
  const capRing = new THREE.Mesh(new THREE.TorusGeometry(0.17, 0.04, 8, 18), goldMat);
  capRing.rotation.x = Math.PI / 2;
  capRing.position.set(0, -3.75, 0);
  handleGroup.add(capRing);
  const tipCap = new THREE.Mesh(new THREE.SphereGeometry(0.175, 12, 12), goldMat);
  tipCap.position.set(-1.16, -4.42, 0);
  handleGroup.add(tipCap);
  registerPart(handleGroup, 3, 0.08, 2.2);

  const lockRingMat = new THREE.MeshBasicMaterial({
    color: new THREE.Color("#fbbf24"),
    transparent: true,
    opacity: 0.0,
    side: THREE.DoubleSide,
  });
  const lockRing = new THREE.Mesh(new THREE.RingGeometry(0.8, 1.05, 48), lockRingMat);
  lockRing.rotation.x = Math.PI / 2;
  lockRing.position.y = 1.1;
  umbrellaRoot.add(lockRing);

  const dustCount = 150;
  const dustPos = new Float32Array(dustCount * 3);
  for (let i = 0; i < dustCount; i++) {
    dustPos[i * 3] = (Math.random() - 0.5) * 42;
    dustPos[i * 3 + 1] = (Math.random() - 0.5) * 24;
    dustPos[i * 3 + 2] = (Math.random() - 0.5) * 22;
  }
  const dustGeom = new THREE.BufferGeometry();
  dustGeom.setAttribute("position", new THREE.BufferAttribute(dustPos, 3));
  const dustPoints = new THREE.Points(
    dustGeom,
    new THREE.PointsMaterial({ color: 0xfde68a, size: 0.095, transparent: true, opacity: 0.52 })
  );
  scene.add(dustPoints);

  // Pre-compile WebGL shaders & perform 1 warmup render BEFORE timer starts (eliminates frame-1 hitch!)
  introRenderer.compile(scene, camera);
  introRenderer.render(scene, camera);

  const onResizeIntro = () => {
    if (!introRenderer) return;
    const nw = window.innerWidth || 1440;
    const nh = window.innerHeight || 900;
    camera.aspect = nw / nh;
    camera.updateProjectionMatrix();
    introRenderer.setSize(nw, nh);
  };
  window.addEventListener("resize", onResizeIntro, { passive: true });

  const easeExpoOut = (t) => (t >= 1 ? 1 : 1 - Math.pow(2, -10 * t));
  const quintic = (t) => t * t * t * (t * (t * 6 - 15) + 10);

  let startTime = null;
  let typoShown = false;
  let exitTriggered = false;

  function renderIntro(now) {
    if (introDismissed || !introRenderer) return;
    if (startTime === null) startTime = now;
    const elapsed = (now - startTime) / 1000.0;

    // Phase 1 (0 -> 1.85s): Exponentially smooth corner-gathering curved Bezier convergence
    const assembleDuration = 1.85;
    for (let i = 0; i < parts.length; i++) {
      const p = parts[i];
      const localT = Math.max(0, Math.min(1, (elapsed - p.stagger) / (assembleDuration - p.stagger * 0.5)));
      const e = easeExpoOut(localT);
      const inv = 1 - e;
      p.obj.position.set(
        inv * inv * p.origin.x + 2 * inv * e * p.mid.x,
        inv * inv * p.origin.y + 2 * inv * e * p.mid.y,
        inv * inv * p.origin.z + 2 * inv * e * p.mid.z
      );
      p.obj.rotation.set(p.startRot.x * inv, p.startRot.y * inv, p.startRot.z * inv);
    }

    const heroSpinT = Math.max(0, elapsed - 1.35);
    umbrellaRoot.rotation.y = heroSpinT * 0.46;
    umbrellaRoot.rotation.z = Math.sin(Math.min(1, elapsed / 2.0) * Math.PI * 0.5) * 0.11;

    if (elapsed >= 1.78) {
      const waveT = Math.min(1, (elapsed - 1.78) / 0.9);
      const scaleW = 1 + easeExpoOut(waveT) * 14.0;
      lockRing.scale.set(scaleW, scaleW, scaleW);
      lockRingMat.opacity = Math.max(0, (1 - waveT) * 0.62);

      if (!typoShown) {
        typoShown = true;
        if (typo) typo.classList.add("is-visible");
        if (statusLine) statusLine.textContent = "6-AGENT COUNCIL ARMED • GENOME LOCKED";
      }
    }

    goldRim.position.x = -14 + Math.sin(elapsed * 1.15) * 8;
    purpleRim.position.x = 14 - Math.cos(elapsed * 1.15) * 8;
    dustPoints.rotation.y = elapsed * 0.04;

    // Phase 3 (2.95s -> 3.65s): Silky camera dolly through canopy + GPU-only fade into dashboard
    if (elapsed >= 2.95) {
      const dollyT = Math.min(1, (elapsed - 2.95) / 0.78);
      const de = quintic(dollyT);
      camera.position.z = 24.5 - de * 14.5;
      camera.position.y = 1.35 - de * 0.85;
      if (!exitTriggered && elapsed >= 3.12) {
        exitTriggered = true;
        window.removeEventListener("resize", onResizeIntro);
        dismissCinematicIntro();
      }
    }

    introRenderer.render(scene, camera);
    introRafId = requestAnimationFrame(renderIntro);
  }

  introRafId = requestAnimationFrame(renderIntro);
}
