import * as THREE from 'three';
import { OrbitControls } from 'three/addons/controls/OrbitControls.js';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';

// =============================================================================
// Coordinate helper: converts IngeTrazo model coords (X, Y, Z up) to glTF (X, Z, -Y)
// =============================================================================
const toGlTF = (x, y, z) => new THREE.Vector3(x, z, -y);

const HEIGHT_CONFIGS = {
  '3.0m': {
    tag: '3.0m',
    shortName: '8×4×3.0m',
    label: '8×4×3.0 m Standard',
    extD: 4000,
    maxH: 3000,
    rearH: 2720,
    clearFront: 2508,
    clearRear: 2228,
    transomH: 108,
    clerH: 300,
    friezeH: 41,
    glazingM2: '9.81 m²',
    giaLabel: '25.93 m² (<30m²)',
    giaSub: 'Net GIA · 15 Screws · 838 mm Door',
    dz: 0.0,
    dy: 0.0,
    shellMeta: '27 BIM Layers · 947 Components (incl. 1.76 m UK Scale Figure)',
    furnishedMeta: '37 BIM Layers · 1,077 Components (incl. 1.76 m UK Scale Figure)',
    heroCaption: '8000 × 4000 × 3000 mm external envelope (25.93 m² GIA) with 1000 mm boundary setbacks, 220 mm fascia, and 300 mm clerestories.',
  },
  '3.5m': {
    tag: '3.5m',
    shortName: '8×4×3.5m',
    label: '8×4×3.5 m Mid-Loft',
    extD: 4000,
    maxH: 3500,
    rearH: 3220,
    clearFront: 3008,
    clearRear: 2728,
    transomH: 220,
    clerH: 600,
    friezeH: 129,
    glazingM2: '11.61 m²',
    giaLabel: '25.93 m² (<30m²)',
    giaSub: 'Net GIA · 15 Screws · 838 mm Door',
    dz: 0.5,
    dy: 0.0,
    shellMeta: '27 BIM Layers · 986 Components (incl. 1.76 m UK Scale Figure)',
    furnishedMeta: '37 BIM Layers · 1,116 Components (incl. 1.76 m UK Scale Figure)',
    heroCaption: '8000 × 4000 × 3500 mm Mid-Loft envelope (25.93 m² GIA) with 3.01 m clear front ceiling, 220 mm cedar transom, and 600 mm clerestories.',
  },
  '4.0m': {
    tag: '4.0m',
    shortName: '8×4×4.0m',
    label: '8×4×4.0 m Studio Loft',
    extD: 4000,
    maxH: 4000,
    rearH: 3720,
    clearFront: 3508,
    clearRear: 3228,
    transomH: 280,
    clerH: 950,
    friezeH: 219,
    glazingM2: '13.71 m²',
    giaLabel: '25.93 m² (<30m²)',
    giaSub: 'Net GIA · 15 Screws · 838 mm Door',
    dz: 1.0,
    dy: 0.0,
    shellMeta: '27 BIM Layers · 989 Components (incl. 1.76 m UK Scale Figure)',
    furnishedMeta: '37 BIM Layers · 1,119 Components (incl. 1.76 m UK Scale Figure)',
    heroCaption: '8000 × 4000 × 4000 mm Studio Loft envelope (25.93 m² GIA) with 3.51 m clear front ceiling, 280 mm cedar transom, and 950 mm studio clerestories.',
  },
  '8x4.5x3.5m': {
    tag: '8x4.5x3.5m',
    shortName: '8×4.5×3.5m',
    label: '8×4.5×3.5 m (<30m² Max)',
    extD: 4500,
    maxH: 3500,
    rearH: 3185,
    clearFront: 2964,
    clearRear: 2649,
    transomH: 220,
    clerH: 600,
    friezeH: 129,
    glazingM2: '11.61 m²',
    giaLabel: '29.66 m² (<30m²)',
    giaSub: 'Net GIA · 20 Screws · 150 mm Joists @ 600',
    dz: 0.5,
    dy: 0.5,
    shellMeta: '27 BIM Layers · 1,046 Components (incl. 1.76 m UK Scale Figure)',
    furnishedMeta: '37 BIM Layers · 1,179 Components (incl. 1.76 m UK Scale Figure)',
    heroCaption: '8000 × 4500 × 3500 mm maximum sub-30 m² envelope (29.66 m² GIA, 20 ground screws, 150 mm roof joists @ 600 c/c, 10.34 m² future bedroom).',
  },
  '8x5x3.5m': {
    tag: '8x5x3.5m',
    shortName: '8×5×3.5m',
    label: '8×5×3.5 m (33.4m² Expanded)',
    extD: 5000,
    maxH: 3500,
    rearH: 3150,
    clearFront: 2964,
    clearRear: 2614,
    transomH: 220,
    clerH: 600,
    friezeH: 129,
    glazingM2: '11.61 m²',
    giaLabel: '33.39 m² (>30m² BC)',
    giaSub: 'Net GIA · 20 Screws · 150 mm Joists @ 400',
    dz: 0.5,
    dy: 1.0,
    shellMeta: '27 BIM Layers · 1,070 Components (incl. 1.76 m UK Scale Figure)',
    furnishedMeta: '37 BIM Layers · 1,205 Components (incl. 1.76 m UK Scale Figure)',
    heroCaption: '8000 × 5000 × 3500 mm expanded studio (33.39 m² GIA > 30 m² mandatory BC, 20 screws, 150 mm joists @ 400 c/c, NDSS 11.64 m² double bedroom).',
  },
};

function getModelInfo(heightTag, variant) {
  const h = HEIGHT_CONFIGS[heightTag];
  if (variant === 'furnished') {
    return {
      key: `${heightTag}-furnished`,
      label: `${h.label} · Furnished Granny Annex`,
      url: `./variants/${heightTag}/furnished/uk-garden-outbuilding-${heightTag}-furnished.glb`,
      meta: h.furnishedMeta,
    };
  }
  return {
    key: `${heightTag}-shell`,
    label: `${h.label} · Unfurnished Shell & Core`,
    url: `./variants/${heightTag}/unfurnished/uk-garden-outbuilding-${heightTag}.glb`,
    meta: h.shellMeta,
  };
}

// Curated camera presets in exact building model coordinates (metres, Z-up, FFL = 0.231 m)
// (dz, dy) adapt cleanly for height (3.0/3.5/4.0 m) AND depth (4.0/4.5/5.0 m); eye-level stays fixed at 1.59 m above FFL!
const PRESETS = {
  outside: {
    common: [
      {
        id: 'front-iso',
        label: 'Front Hero Iso',
        caption: 'Front Hero Isometric — Western Red Cedar, Anthracite Steel & Kingspan Roof',
        desc: 'Drag to orbit around the building envelope and 1000 mm site boundary setbacks.',
        pos: (dz, dy) => [-3.4 - dz * 0.5 - dy * 0.45, -6.0 - dz * 0.6 - dy * 0.5, 3.6 + dz * 0.65 + dy * 0.2],
        target: (dz, dy) => [4.0, 1.8 + dy * 0.5, 1.45 + dz * 0.48],
        fov: 42,
      },
      {
        id: 'front-elev',
        label: 'Front Elevation',
        caption: 'Front Elevation — Symmetrical French Doors, Tall Windows & Proportioned Clerestories',
        desc: 'Flush lower heads at Z = 2331 mm, 220 mm Anthracite fascia, and height-proportioned clerestory band.',
        pos: (dz) => [4.0, -9.4 - dz * 1.1, 1.65 + dz * 0.45],
        target: (dz) => [4.0, 0.2, 1.50 + dz * 0.48],
        fov: 35,
      },
      {
        id: 'rear-iso',
        label: 'Rear & Gutter (890 mm)',
        caption: 'Rear Isometric — 45 mm Kingspan Overhang, 110 mm Gutter & Services',
        desc: 'Verifies 890 mm clearance from rear box gutter to rear boundary, Part F cowls & G3 copper discharge.',
        pos: (dz, dy) => [11.6 + dz * 0.4 + dy * 0.4, 8.4 + dz * 0.5 + dy * 1.15, 4.1 + dz * 0.6 + dy * 0.2],
        target: (dz, dy) => [4.0, 2.2 + dy * 0.6, 1.45 + dz * 0.48],
        fov: 42,
      },
    ],
  },
  cutaway: {
    common: [
      {
        id: 'dollhouse',
        label: '3D Dollhouse',
        caption: '3D Dollhouse Cutaway — Roof Hidden Live',
        desc: 'Roof panels, joists, and fascia hidden so you can orbit directly into every room from above.',
        pos: (dz, dy) => [4.0, -3.4 + dz * 0.5 - dy * 0.35, 8.2 + dz * 1.4 + dy * 0.95],
        target: (dz, dy) => [4.0, 2.1 + dy * 0.5, 0.95],
        fov: 46,
      },
      {
        id: 'plan',
        label: 'Top-Down Plan',
        caption: 'Top-Down Architectural Plan — Full Floorplate & Wall Stacks',
        desc: 'Overhead plan showing 256 / 269 mm insulated wall stacks, staggered Egger Protect subfloor, and room clearances.',
        pos: (dz, dy) => [4.0, 1.98 + dy * 0.5, 10.8 + dz * 0.8 + dy * 1.15],
        target: (dz, dy) => [4.0, 2.00 + dy * 0.5, 0.5],
        fov: 40,
      },
    ],
  },
  inside: {
    furnished: [
      {
        id: 'entry',
        label: 'French Door Entry',
        caption: 'Standing at French Door Entry (Eye Level 1.59 m above FFL)',
        desc: 'Drag in any direction to look 360° — switch Design Option above to feel height & depth grow live.',
        pos: () => [4.00, 0.65, 1.82],
        target: (dz, dy) => [3.10, 3.10 + dy, 1.40 + dz * 0.25],
        fov: 68,
      },
      {
        id: 'lounge',
        label: 'Lounge (Sofa)',
        caption: 'Seated / Standing in Front-Left Lounge (Looking Toward TV & Kitchen)',
        desc: 'View from the left-wall sofa across the coffee table and dining area toward the full-height bedroom partition.',
        pos: (dz, dy) => [1.05, 1.35 + dy * 0.35, 1.48],
        target: (dz, dy) => [4.90, 2.05 + dy * 0.55, 1.40 + dz * 0.25],
        fov: 66,
      },
      {
        id: 'kitchen',
        label: 'Kitchen & 80 L Cylinder',
        caption: 'Standing at 2400 mm Galley Kitchen & Part G3 Hot Water System',
        desc: 'Inspect the sink, induction hob, 30 L/s ducted cooker hood, horizontal 80 L unvented cylinder, oak shelf, and visual G3 tundish.',
        pos: (dz, dy) => [3.30, 1.85 + dy, 1.80],
        target: (dz, dy) => [3.25, 3.70 + dy, 1.60 + dz * 0.2],
        fov: 64,
      },
      {
        id: 'bedroom-entry',
        label: 'Bedroom (From Door)',
        caption: 'Stepping Through 838 mm Bedroom Door (9.04 → 11.64 m² Double Bedroom)',
        desc: 'Shows the UK Double bed (575 mm walk-around on both sides), bedside tables, wardrobe, and exposed sloped roof joists.',
        pos: () => [5.55, 0.95, 1.80],
        target: (dz, dy) => [6.50, 3.20 + dy, 1.25 + dz * 0.25],
        fov: 68,
      },
      {
        id: 'bedroom-garden',
        label: 'Bedroom (Garden View)',
        caption: 'Standing by Bed Looking Out the 1000 × 1905 mm Escape Window & Clerestory',
        desc: 'Perspective from the rear-right bedside looking past the double bed toward the Part B egress window and overhead clerestory.',
        pos: (dz, dy) => [7.35, 3.15 + dy, 1.75],
        target: (dz) => [6.15, 0.25, 1.45 + dz * 0.4],
        fov: 68,
      },
      {
        id: 'bath-shower',
        label: 'Bathroom (Shower & Vanity)',
        caption: 'Standing Inside Bathroom — 1200 × 800 mm Shower & 400 mm Vanity',
        desc: 'Look around 360° inside the full-height 2100 × 1200 mm M4(1) bathroom: sliding Part K glass shower, rain head, vanity, and mirror.',
        pos: (dz, dy) => [2.05, 3.15 + dy, 1.78],
        target: (dz, dy) => [0.75, 2.95 + dy, 1.28],
        fov: 70,
      },
      {
        id: 'bath-wc',
        label: 'Bathroom (WC & 838 Door)',
        caption: 'Standing by Shower Looking at M4(1) Back-to-Wall WC & 838 mm Pocket Door',
        desc: 'Verifies the 780 mm frontal WC clearance, recessed dual-flush plate, and unobstructed 838 mm pocket doorway.',
        pos: (dz, dy) => [1.25, 3.05 + dy, 1.75],
        target: (dz, dy) => [2.35, 3.15 + dy, 1.10],
        fov: 72,
      },
    ],
    shell: [
      {
        id: 'shell-right',
        label: 'Right Wing → Front Glazing',
        caption: 'Standing in Rear-Right Corner Looking Toward Front Glazing & Clerestories',
        desc: 'Best perspective for comparing all 5 options: watch clerestories grow and floor depth expand past the 1.76 m UK scale figure!',
        pos: (dz, dy) => [6.95, 3.15 + dy, 1.82],
        target: (dz) => [2.90, 0.35, 1.65 + dz * 0.45],
        fov: 68,
      },
      {
        id: 'shell-entry',
        label: 'French Door Entry',
        caption: 'Standing at French Door Entry — Unfurnished Workshop & Gym Shell',
        desc: 'Drag to look 360° across the Egger Protect floorplate, vertical butt-jointed OSB3 walls, unlined joists, and 838 mm bathroom enclosure.',
        pos: () => [4.00, 0.65, 1.82],
        target: (dz, dy) => [2.60, 2.90 + dy, 1.45 + dz * 0.25],
        fov: 68,
      },
      {
        id: 'shell-left',
        label: 'Front-Left → Full Length',
        caption: 'Standing Near Front-Left Window Looking Down the Full 7462 mm Span',
        desc: 'Shows the uninterrupted workshop/gym length, 50 mm skirting-to-sill clearance, and sloped 4.0° roof framing.',
        pos: (dz, dy) => [1.15, 1.25 + dy * 0.3, 1.82],
        target: (dz, dy) => [7.20, 2.20 + dy * 0.5, 1.50 + dz * 0.3],
        fov: 68,
      },
      {
        id: 'shell-bath',
        label: 'Bathroom Shell (Inside)',
        caption: 'Standing Inside the Full-Height 2100 × 1200 mm Bathroom Shell',
        desc: 'Inspect the vertical OSB3 wall lining, 145 mm skirting, exposed roof joists, and 838 mm pocket sliding door frame.',
        pos: (dz, dy) => [1.95, 3.15 + dy, 1.78],
        target: (dz, dy) => [0.60, 3.00 + dy, 1.40],
        fov: 70,
      },
    ],
  },
};

// =============================================================================
// Three.js Scene Setup
// =============================================================================
const canvas = document.getElementById('three-canvas');
const stage = document.getElementById('canvas-stage');
const loadingEl = document.getElementById('viewer-loading');
const loadingText = document.getElementById('loading-text');
const presetStrip = document.getElementById('preset-strip');
const captionEl = document.getElementById('viewer-caption');
const subcaptionEl = document.getElementById('viewer-subcaption');
const hudBadge = document.getElementById('hud-mode-badge');
const hudHint = document.getElementById('hud-hint');
const toggleRoofBtn = document.getElementById('toggle-roof');
const togglePersonBtn = document.getElementById('toggle-person');
const resetCameraBtn = document.getElementById('reset-camera');
const downloadGlb = document.getElementById('download-glb');

let renderer = null;
try {
  renderer = new THREE.WebGLRenderer({ canvas, antialias: true, powerPreference: 'high-performance' });
  renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2));
  renderer.outputColorSpace = THREE.SRGBColorSpace;
  renderer.toneMapping = THREE.ACESFilmicToneMapping;
  renderer.toneMappingExposure = 0.94;
} catch (err) {
  loadingText.textContent = `WebGL 3D rendering is unavailable in this browser (${err.message}). View the full renders below.`;
  const spinner = loadingEl.querySelector('.spinner');
  if (spinner) spinner.hidden = true;
}

const scene = new THREE.Scene();
scene.background = new THREE.Color(0xe5eaef);

const camera = new THREE.PerspectiveCamera(42, 16 / 9, 0.05, 80);

const hemiLight = new THREE.HemisphereLight(0xf4f7fc, 0xb8aa96, 0.85);
scene.add(hemiLight);

const sunLight = new THREE.DirectionalLight(0xfff6e6, 1.15);
sunLight.position.set(-7, 12, 9);
scene.add(sunLight);

const fillLight = new THREE.DirectionalLight(0xdce8f8, 0.45);
fillLight.position.set(12, 8, -10);
scene.add(fillLight);

// Soft interior ceiling lights that rise & deepen smoothly with building dimensions
const interiorLightSpecs = [
  [2.2, 1.3, 2.35, 2.4, 9.0, 0.35],
  [3.9, 2.4, 2.30, 2.6, 9.5, 0.70],
  [6.4, 2.0, 2.35, 2.4, 9.0, 0.55],
  [1.4, 3.1, 2.25, 2.0, 6.0, 1.00],
];
const interiorLights = interiorLightSpecs.map(([x, y, z, intensity, dist, yWeight]) => {
  const pt = new THREE.PointLight(0xfff5e4, intensity, dist, 1.4);
  pt.position.copy(toGlTF(x, y, z));
  scene.add(pt);
  return { pt, x, y, z, yWeight };
});

function updateInteriorLights(dz, dy = 0) {
  for (const item of interiorLights) {
    item.pt.position.copy(toGlTF(item.x, item.y + dy * item.yWeight, item.z + dz));
  }
}

const ground = new THREE.Mesh(
  new THREE.PlaneGeometry(46, 46),
  new THREE.MeshStandardMaterial({ color: 0xdcdad4, roughness: 0.96, metalness: 0.0 })
);
ground.rotation.x = -Math.PI / 2;
ground.position.set(4.0, -0.004, -2.0);
scene.add(ground);

const orbit = new OrbitControls(camera, canvas);
orbit.enableDamping = true;
orbit.dampingFactor = 0.08;
orbit.maxPolarAngle = Math.PI * 0.495;
orbit.minDistance = 1.0;
orbit.maxDistance = 28.0;

const edgeMat = new THREE.LineBasicMaterial({
  color: 0x1b1e24,
  transparent: true,
  opacity: 0.28,
});

// =============================================================================
// Viewer State (Height, Variant, Mode, Presets, First-Person & Transitions)
// =============================================================================
const loader = new GLTFLoader();
const modelCache = new Map();

const params = new URLSearchParams(window.location.search);
const initialHeight = HEIGHT_CONFIGS[params.get('height')] ? params.get('height') : '3.0m';
const initialVariant = params.get('variant') === 'shell' ? 'shell' : 'furnished';

let currentHeight = initialHeight;
let currentVariant = initialVariant;
let currentMode = 'outside';
let currentPreset = null;
let roofHidden = false;
let personHidden = false;
let activeRoot = null;
let activeRoofNodes = [];
let activePersonNodes = [];
let loadSeq = 0;

const fp = {
  active: false,
  dragging: false,
  pointerId: null,
  lastX: 0,
  lastY: 0,
  yaw: 0,
  pitch: 0,
};

let transition = null;

function isRoofNodeName(name) {
  return name.startsWith('Roof_') || name.startsWith('Kingspan_') || name.startsWith('PartB_LD2_');
}

function isPersonNodeName(name) {
  return name.startsWith('ScalePerson_');
}

function getPresetsFor(variant, mode) {
  if (mode === 'inside') return PRESETS.inside[variant];
  return PRESETS[mode].common;
}

function setRoofHidden(hidden) {
  roofHidden = hidden;
  for (const node of activeRoofNodes) {
    node.visible = !hidden;
  }
  toggleRoofBtn.setAttribute('aria-pressed', String(hidden));
  toggleRoofBtn.textContent = hidden ? 'Show Roof' : 'Hide Roof';
}

function setPersonHidden(hidden) {
  personHidden = hidden;
  for (const node of activePersonNodes) {
    node.visible = !hidden;
  }
  if (togglePersonBtn) {
    togglePersonBtn.setAttribute('aria-pressed', String(hidden));
    togglePersonBtn.textContent = hidden ? 'Show Person (1.76m)' : 'Hide Person (1.76m)';
  }
}

function syncFirstPersonAnglesFromLookAt(eyePos, targetPos) {
  const dir = targetPos.clone().sub(eyePos).normalize();
  fp.yaw = Math.atan2(-dir.x, -dir.z);
  fp.pitch = Math.asin(THREE.MathUtils.clamp(dir.y, -0.96, 0.96));
}

function applyFirstPersonCameraRotation() {
  camera.rotation.order = 'YXZ';
  camera.rotation.y = fp.yaw;
  camera.rotation.x = fp.pitch;
  camera.rotation.z = 0;
}

function goToPreset(preset, instant = false) {
  currentPreset = preset;
  const cfg = HEIGHT_CONFIGS[currentHeight];
  const endPos = toGlTF(...preset.pos(cfg.dz, cfg.dy));
  const endTarget = toGlTF(...preset.target(cfg.dz, cfg.dy));
  const endFov = preset.fov;

  for (const btn of presetStrip.querySelectorAll('.preset-btn')) {
    btn.classList.toggle('is-active', btn.dataset.presetId === preset.id);
  }

  const info = getModelInfo(currentHeight, currentVariant);
  captionEl.textContent = `${info.label} — ${preset.caption}`;
  subcaptionEl.textContent = preset.desc;

  if (instant) {
    transition = null;
    camera.position.copy(endPos);
    camera.fov = endFov;
    camera.updateProjectionMatrix();
    if (currentMode === 'inside') {
      syncFirstPersonAnglesFromLookAt(endPos, endTarget);
      applyFirstPersonCameraRotation();
    } else {
      orbit.target.copy(endTarget);
      orbit.update();
    }
    return;
  }

  const startPos = camera.position.clone();
  const forwardDir = new THREE.Vector3(0, 0, -1).applyQuaternion(camera.quaternion);
  const startTarget = fp.active
    ? camera.position.clone().add(forwardDir.multiplyScalar(3.0))
    : orbit.target.clone();

  transition = {
    startTime: performance.now(),
    duration: 500,
    startPos,
    endPos,
    startTarget,
    endTarget,
    startFov: camera.fov,
    endFov,
    targetMode: currentMode,
  };
}

function renderPresetButtons(autoSelectFirst = true) {
  const list = getPresetsFor(currentVariant, currentMode);
  presetStrip.innerHTML = '';
  for (const preset of list) {
    const btn = document.createElement('button');
    btn.type = 'button';
    btn.className = 'preset-btn';
    btn.dataset.presetId = preset.id;
    btn.textContent = preset.label;
    btn.addEventListener('click', () => goToPreset(preset, false));
    presetStrip.appendChild(btn);
  }
  if (autoSelectFirst && list.length > 0) {
    goToPreset(list[0], false);
  }
}

function setViewMode(mode, instant = false) {
  const prevWasInside = currentMode === 'inside';
  if (prevWasInside && mode !== 'inside') {
    const fwd = new THREE.Vector3(0, 0, -1).applyQuaternion(camera.quaternion);
    orbit.target.copy(camera.position).add(fwd.multiplyScalar(3.0));
  }
  currentMode = mode;
  fp.active = mode === 'inside';
  orbit.enabled = !fp.active;

  for (const btn of document.querySelectorAll('[data-view-mode]')) {
    const active = btn.dataset.viewMode === mode;
    btn.classList.toggle('is-active', active);
    btn.setAttribute('aria-selected', String(active));
  }

  setRoofHidden(mode === 'cutaway');

  if (mode === 'outside') {
    hudBadge.textContent = 'Outside · Orbit';
    hudHint.textContent = 'Drag to orbit · Scroll to zoom · Right-drag to pan';
  } else if (mode === 'cutaway') {
    hudBadge.textContent = 'Inside Cutaway · Roof Hidden';
    hudHint.textContent = 'Drag to orbit inside · Scroll to zoom · Right-drag to pan';
  } else {
    hudBadge.textContent = 'Inside · Person Eye-Level';
    hudHint.textContent = 'Drag to look 360° · Switch height above to compare ceiling volume live';
  }

  renderPresetButtons(false);
  const first = getPresetsFor(currentVariant, currentMode)[0];
  if (first) goToPreset(first, instant);
}

// First-person pointer handlers
canvas.addEventListener('pointerdown', (e) => {
  if (!fp.active) return;
  transition = null;
  fp.dragging = true;
  fp.pointerId = e.pointerId;
  fp.lastX = e.clientX;
  fp.lastY = e.clientY;
  canvas.setPointerCapture(e.pointerId);
});

canvas.addEventListener('pointermove', (e) => {
  if (!fp.active || !fp.dragging || e.pointerId !== fp.pointerId) return;
  const dx = e.clientX - fp.lastX;
  const dy = e.clientY - fp.lastY;
  fp.lastX = e.clientX;
  fp.lastY = e.clientY;

  const sensitivity = 0.0042;
  fp.yaw += dx * sensitivity;
  fp.pitch = THREE.MathUtils.clamp(fp.pitch + dy * sensitivity, -Math.PI * 0.42, Math.PI * 0.42);
  applyFirstPersonCameraRotation();
});

const endFpDrag = (e) => {
  if (fp.dragging && e.pointerId === fp.pointerId) {
    fp.dragging = false;
    fp.pointerId = null;
  }
};
canvas.addEventListener('pointerup', endFpDrag);
canvas.addEventListener('pointercancel', endFpDrag);

canvas.addEventListener('wheel', (e) => {
  if (!fp.active) return;
  e.preventDefault();
  camera.fov = THREE.MathUtils.clamp(camera.fov + e.deltaY * 0.03, 44, 86);
  camera.updateProjectionMatrix();
}, { passive: false });

// =============================================================================
// Sync Page Chrome, Hero, Metrics & Matched Render Gallery to Active Height
// =============================================================================
function syncHeightChrome(heightTag) {
  const h = HEIGHT_CONFIGS[heightTag];

  // Height switcher pills
  for (const btn of document.querySelectorAll('[data-height-option]')) {
    const active = btn.dataset.heightOption === heightTag;
    btn.classList.toggle('is-active', active);
    btn.setAttribute('aria-selected', String(active));
  }

  // URL query sync (shareable links without page reload)
  const url = new URL(window.location.href);
  url.searchParams.set('height', heightTag);
  url.searchParams.set('variant', currentVariant);
  window.history.replaceState(null, '', url.toString());

  // Header & Hero text
  const brandSub = document.getElementById('brand-sub');
  if (brandSub) brandSub.textContent = `CIAT Parametric BIM/CAD · 8000 × ${h.extD} × ${h.maxH} mm`;

  const heroEyebrow = document.getElementById('hero-eyebrow');
  if (heroEyebrow) heroEyebrow.textContent = `${h.label} · Hobby Workshop · Home Gym · Future Granny Annex`;

  const heroDrawings = document.getElementById('hero-drawings-cta');
  if (heroDrawings) {
    heroDrawings.href = `./drawings/${heightTag}/index.html`;
    heroDrawings.textContent = `${h.shortName} Drawing Packs (10)`;
  }

  const navDrawings = document.getElementById('nav-drawings-link');
  if (navDrawings) {
    navDrawings.href = `./drawings/${heightTag}/index.html`;
  }

  const docPrompt = document.getElementById('doc-prompt-link');
  if (docPrompt) {
    const sub = currentVariant === 'furnished' ? 'furnished' : 'unfurnished';
    docPrompt.href = `https://github.com/smford/shed-ai-rendered/blob/main/variants/${heightTag}/${sub}/PROMPT.md`;
  }

  // Hero render & lightbox
  const heroSrc = `./variants/${heightTag}/renders/01_exterior_front_iso.png`;
  const heroImg = document.getElementById('hero-img');
  const heroBtn = document.getElementById('hero-lightbox-btn');
  if (heroImg) heroImg.src = heroSrc;
  if (heroBtn) {
    heroBtn.dataset.lightboxSrc = heroSrc;
    heroBtn.dataset.lightboxTitle = `${h.label} — Exterior Front Isometric`;
    heroBtn.dataset.lightboxCaption = h.heroCaption;
  }

  // Metrics band
  const mHeight = document.getElementById('metric-height');
  const mHeightLabel = document.getElementById('metric-height-label');
  const mCeiling = document.getElementById('metric-ceiling');
  const mCler = document.getElementById('metric-clerestory');
  const mGia = document.getElementById('metric-gia');
  const mGiaLabel = document.getElementById('metric-gia-label');
  if (mHeight) mHeight.textContent = `${h.maxH} / ${h.rearH} mm`;
  if (mHeightLabel) mHeightLabel.innerHTML = `8000 × ${h.extD} mm · Roofline (<code>4.0°</code>)`;
  if (mCeiling) mCeiling.textContent = `${h.clearFront} → ${h.clearRear} mm`;
  if (mCler) mCler.textContent = `${h.clerH} mm · ${h.glazingM2}`;
  if (mGia) mGia.textContent = h.giaLabel;
  if (mGiaLabel) mGiaLabel.textContent = h.giaSub;

  // Gallery eyebrow & tab label + 6 matched renders
  const gEyebrow = document.getElementById('gallery-eyebrow');
  if (gEyebrow) gEyebrow.textContent = `Matched Architectural Render Plates · ${h.label}`;
  const gTab = document.getElementById('gallery-tab-active');
  if (gTab) gTab.textContent = `${h.shortName} Renders (6)`;

  for (const trigger of document.querySelectorAll('[data-variant-render]')) {
    const file = trigger.dataset.variantRender;
    const src = `./variants/${heightTag}/renders/${file}`;
    trigger.dataset.lightboxSrc = src;
    const baseTitle = trigger.dataset.baseTitle || trigger.dataset.lightboxTitle;
    trigger.dataset.baseTitle = baseTitle;
    trigger.dataset.lightboxTitle = `${h.label} — ${baseTitle}`;
    const img = trigger.querySelector('img');
    if (img) img.src = src;
  }

  updateInteriorLights(h.dz, h.dy);
}

// =============================================================================
// GLB Model Loading & Crisp Architectural Edge Pass
// =============================================================================
function prepareModel(gltfScene) {
  const roofNodes = [];
  const personNodes = [];
  gltfScene.traverse((obj) => {
    if (obj.name && isRoofNodeName(obj.name)) {
      roofNodes.push(obj);
    }
    if (obj.name && isPersonNodeName(obj.name)) {
      personNodes.push(obj);
    }
    if (obj.isMesh && obj.geometry) {
      const mat = obj.material;
      if (mat && mat.transparent) {
        mat.depthWrite = false;
        mat.side = THREE.DoubleSide;
      }
      const isGlass = mat && mat.transparent && mat.opacity < 0.7;
      const isPerson = isPersonNodeName(obj.name || '') || isPersonNodeName(obj.parent?.name || '');
      const vertCount = obj.geometry.attributes?.position?.count || 0;
      if (!isGlass && !isPerson && vertCount <= 120) {
        const edges = new THREE.EdgesGeometry(obj.geometry, 32);
        const line = new THREE.LineSegments(edges, edgeMat);
        line.raycast = () => {};
        obj.add(line);
      }
    }
  });
  return { root: gltfScene, roofNodes, personNodes };
}

async function loadModel(heightTag, variant, isInitial = false, preserveCamera = false) {
  const mySeq = ++loadSeq;
  currentHeight = heightTag;
  currentVariant = variant;
  syncHeightChrome(heightTag);

  const info = getModelInfo(heightTag, variant);
  downloadGlb.setAttribute('href', info.url);

  for (const btn of document.querySelectorAll('[data-model-variant]')) {
    const active = btn.dataset.modelVariant === variant;
    btn.classList.toggle('is-active', active);
    btn.setAttribute('aria-selected', String(active));
  }

  if (!renderer) return;

  if (activeRoot) {
    activeRoot.visible = false;
  }

  let entry = modelCache.get(info.key);
  if (!entry) {
    loadingText.textContent = `Loading ${info.label} (${info.meta})…`;
    loadingEl.hidden = false;
    try {
      const gltf = await loader.loadAsync(info.url);
      if (mySeq !== loadSeq) return; // superseded by rapid click
      entry = prepareModel(gltf.scene);
      scene.add(entry.root);
      modelCache.set(info.key, entry);
    } catch (err) {
      if (mySeq === loadSeq) {
        loadingText.textContent = `Could not load 3D model (${err.message})`;
      }
      return;
    } finally {
      if (mySeq === loadSeq) loadingEl.hidden = true;
    }
  } else {
    loadingEl.hidden = true;
  }

  activeRoot = entry.root;
  activeRoofNodes = entry.roofNodes;
  activePersonNodes = entry.personNodes;
  activeRoot.visible = true;
  setRoofHidden(roofHidden);
  setPersonHidden(personHidden);

  renderPresetButtons(false);
  const presets = getPresetsFor(currentVariant, currentMode);
  const matched = currentPreset && presets.find((p) => p.id === currentPreset.id);
  if (preserveCamera && currentMode === 'inside') {
    // Keep exact standing eye-level position & look angles so ceiling height change is dramatically visible!
    const activePreset = matched || presets[0];
    currentPreset = activePreset;
    for (const btn of presetStrip.querySelectorAll('.preset-btn')) {
      btn.classList.toggle('is-active', btn.dataset.presetId === activePreset.id);
    }
    captionEl.textContent = `${info.label} — ${activePreset.caption}`;
    subcaptionEl.textContent = activePreset.desc;
  } else {
    goToPreset(matched || presets[0], isInitial);
  }
}

// =============================================================================
// UI Event Bindings
// =============================================================================
for (const btn of document.querySelectorAll('[data-height-option]')) {
  btn.addEventListener('click', () => {
    const nextH = btn.dataset.heightOption;
    if (nextH !== currentHeight) {
      const sameDepth = HEIGHT_CONFIGS[nextH].extD === HEIGHT_CONFIGS[currentHeight].extD;
      loadModel(nextH, currentVariant, false, currentMode === 'inside' && sameDepth);
    }
  });
}

for (const btn of document.querySelectorAll('[data-model-variant]')) {
  btn.addEventListener('click', () => {
    const nextV = btn.dataset.modelVariant;
    if (nextV !== currentVariant) {
      loadModel(currentHeight, nextV, false, false);
    }
  });
}

for (const btn of document.querySelectorAll('[data-view-mode]')) {
  btn.addEventListener('click', () => {
    const nextMode = btn.dataset.viewMode;
    if (nextMode !== currentMode) setViewMode(nextMode, false);
  });
}

toggleRoofBtn.addEventListener('click', () => {
  setRoofHidden(!roofHidden);
});

if (togglePersonBtn) {
  togglePersonBtn.addEventListener('click', () => {
    setPersonHidden(!personHidden);
  });
}

resetCameraBtn.addEventListener('click', () => {
  if (currentPreset) goToPreset(currentPreset, false);
});

function resizeRenderer() {
  if (!renderer) return;
  const w = stage.clientWidth;
  const h = stage.clientHeight;
  if (w === 0 || h === 0) return;
  renderer.setSize(w, h, false);
  camera.aspect = w / h;
  camera.updateProjectionMatrix();
}
new ResizeObserver(resizeRenderer).observe(stage);
resizeRenderer();

function animate(now) {
  if (!renderer) return;
  requestAnimationFrame(animate);

  if (transition) {
    const tRaw = Math.min(1, (now - transition.startTime) / transition.duration);
    const t = 1 - Math.pow(1 - tRaw, 3);

    camera.position.lerpVectors(transition.startPos, transition.endPos, t);
    const lookTarget = new THREE.Vector3().lerpVectors(transition.startTarget, transition.endTarget, t);
    camera.fov = THREE.MathUtils.lerp(transition.startFov, transition.endFov, t);
    camera.updateProjectionMatrix();

    if (transition.targetMode === 'inside') {
      syncFirstPersonAnglesFromLookAt(camera.position, lookTarget);
      applyFirstPersonCameraRotation();
    } else {
      orbit.target.copy(lookTarget);
      orbit.update();
    }

    if (tRaw >= 1) {
      transition = null;
    }
  } else if (!fp.active) {
    orbit.update();
  }

  renderer.render(scene, camera);
}
if (renderer) requestAnimationFrame(animate);

// Boot with selected URL height & variant in Outside mode
syncHeightChrome(initialHeight);
setViewMode('outside', true);
loadModel(initialHeight, initialVariant, true, false);

// =============================================================================
// Render Gallery Stage Tabs & Native <dialog> Modal Lightbox
// =============================================================================
const galleryPanels = document.querySelectorAll('[data-gallery-panel]');
for (const btn of document.querySelectorAll('[data-gallery-filter]')) {
  btn.addEventListener('click', () => {
    const target = btn.dataset.galleryFilter;
    for (const sibling of btn.parentElement.querySelectorAll('[data-gallery-filter]')) {
      const active = sibling === btn;
      sibling.classList.toggle('is-active', active);
      sibling.setAttribute('aria-selected', String(active));
    }
    for (const panel of galleryPanels) {
      panel.hidden = panel.dataset.galleryPanel !== target;
    }
  });
}

const lightbox = document.getElementById('lightbox');
const lightboxTitle = document.getElementById('lightbox-title');
const lightboxImg = document.getElementById('lightbox-img');
const lightboxCaption = document.getElementById('lightbox-caption');

for (const trigger of document.querySelectorAll('[data-lightbox-src]')) {
  trigger.addEventListener('click', () => {
    lightboxTitle.textContent = trigger.dataset.lightboxTitle || 'Render Preview';
    lightboxImg.src = trigger.dataset.lightboxSrc;
    lightboxImg.alt = trigger.querySelector('img')?.alt || lightboxTitle.textContent;
    lightboxCaption.textContent = trigger.dataset.lightboxCaption || '';
    lightbox.showModal();
  });
}

lightbox.addEventListener('close', () => {
  lightbox.returnValue = '';
});

if (!('closedBy' in HTMLDialogElement.prototype)) {
  const outside = (e, dialog) => {
    const r = dialog.getBoundingClientRect();
    return e.clientX < r.left || e.clientX > r.right || e.clientY < r.top || e.clientY > r.bottom;
  };
  let pressedOutside = false;
  lightbox.addEventListener('pointerdown', (e) => {
    pressedOutside = outside(e, lightbox);
  });
  lightbox.addEventListener('pointerup', (e) => {
    if (pressedOutside && outside(e, lightbox)) {
      lightbox.close();
    }
  });
}
