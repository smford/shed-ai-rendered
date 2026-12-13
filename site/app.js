import * as THREE from 'three';
import { OrbitControls } from 'three/addons/controls/OrbitControls.js';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';

// =============================================================================
// Coordinate helper: converts IngeTrazo model coords (X, Y, Z up) to glTF (X, Z, -Y)
// =============================================================================
const toGlTF = (x, y, z) => new THREE.Vector3(x, z, -y);

const MODEL_CONFIGS = {
  furnished: {
    label: 'Furnished Granny Annex',
    url: './furnished/exports/uk-garden-outbuilding-furnished.glb',
    meta: '36 BIM Layers · 1,129 Components',
  },
  shell: {
    label: 'Unfurnished Shell & Core',
    url: './exports/uk-garden-outbuilding.glb',
    meta: '26 BIM Layers · 927 Components',
  },
};

// Curated camera presets in exact building model coordinates (metres, Z-up, FFL = 0.231 m)
const PRESETS = {
  outside: {
    common: [
      {
        id: 'front-iso',
        label: 'Front Hero Iso',
        caption: 'Front Hero Isometric — Western Red Cedar, Anthracite Steel & Kingspan Roof',
        desc: 'Drag to orbit around the 8000 × 4000 × 3000 mm building envelope and 1000 mm site setbacks.',
        pos: [-3.2, -5.8, 3.6],
        target: [4.0, 1.8, 1.45],
        fov: 42,
      },
      {
        id: 'front-elev',
        label: 'Front Elevation',
        caption: 'Front Elevation — Symmetrical French Doors, Tall Windows & Clerestories',
        desc: 'Flush door/window heads at Z = 2331 mm, 220 mm Anthracite fascia topping out at exact Z = 3000 mm.',
        pos: [4.0, -9.2, 1.65],
        target: [4.0, 0.2, 1.50],
        fov: 34,
      },
      {
        id: 'rear-iso',
        label: 'Rear & Gutter (890 mm)',
        caption: 'Rear Isometric — 45 mm Kingspan Overhang, 110 mm Gutter & Services',
        desc: 'Verifies 890 mm clearance from rear gutter (Y = 4110 mm) to rear boundary (Y = 5000 mm), Part F cowls & G3 discharge.',
        pos: [11.5, 8.2, 4.0],
        target: [4.0, 2.2, 1.45],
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
        pos: [4.0, -5.2, 6.2],
        target: [4.0, 2.0, 1.0],
        fov: 44,
      },
      {
        id: 'plan',
        label: 'Top-Down Plan',
        caption: 'Top-Down Architectural Plan — 25.93 m² Net Internal Area',
        desc: 'Overhead plan showing 256 / 269 mm insulated wall stacks, staggered Egger Protect subfloor, and room clearances.',
        pos: [4.0, 1.98, 10.6],
        target: [4.0, 2.00, 0.5],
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
        desc: 'Drag in any direction to look around 360° from the main entrance across the living room, kitchen, and bathroom pocket door.',
        pos: [4.00, 0.65, 1.82],
        target: [3.10, 3.10, 1.35],
        fov: 68,
      },
      {
        id: 'lounge',
        label: 'Lounge (Sofa)',
        caption: 'Seated / Standing in Front-Left Lounge (Looking Toward TV & Kitchen)',
        desc: 'View from the 1800 mm left-wall sofa across the coffee table and dining area toward the 43" TV wall and 838 mm bedroom door.',
        pos: [1.05, 1.35, 1.48],
        target: [4.90, 2.05, 1.35],
        fov: 66,
      },
      {
        id: 'kitchen',
        label: 'Kitchen & 80 L Cylinder',
        caption: 'Standing at 2400 mm Galley Kitchen & Part G3 Hot Water System',
        desc: 'Inspect the sink, induction hob, 30 L/s ducted cooker hood, horizontal 80 L unvented cylinder, oak shelf, and visual G3 tundish.',
        pos: [3.30, 1.85, 1.80],
        target: [3.25, 3.70, 1.55],
        fov: 64,
      },
      {
        id: 'bedroom-entry',
        label: 'Bedroom (From Door)',
        caption: 'Stepping Through 838 mm Bedroom Door (9.04 m² Double Bedroom)',
        desc: 'Shows the UK Double bed (575 mm walk-around on both sides), bedside tables, wardrobe, and exposed sloped roof joists.',
        pos: [5.55, 0.95, 1.80],
        target: [6.50, 3.20, 1.15],
        fov: 68,
      },
      {
        id: 'bedroom-garden',
        label: 'Bedroom (Garden View)',
        caption: 'Standing by Bed Looking Out the 1000 × 1905 mm Escape Window',
        desc: 'Perspective from the rear-right bedside looking past the double bed and wardrobe through the Part B egress window.',
        pos: [7.35, 3.15, 1.75],
        target: [6.15, 0.25, 1.25],
        fov: 68,
      },
      {
        id: 'bath-shower',
        label: 'Bathroom (Shower & Vanity)',
        caption: 'Standing Inside Bathroom — 1200 × 800 mm Shower & 400 mm Vanity',
        desc: 'Look around 360° inside the 2100 × 1200 mm M4(1) bathroom: sliding Part K glass shower, rain head, vanity, and mirror.',
        pos: [2.05, 3.15, 1.78],
        target: [0.75, 2.95, 1.25],
        fov: 70,
      },
      {
        id: 'bath-wc',
        label: 'Bathroom (WC & Door)',
        caption: 'Standing by Shower Looking at M4(1) Back-to-Wall WC & 838 mm Pocket Door',
        desc: 'Verifies the 780 mm frontal WC clearance, recessed dual-flush plate, and unobstructed 838 mm pocket doorway.',
        pos: [1.25, 3.05, 1.75],
        target: [2.35, 3.15, 1.05],
        fov: 72,
      },
    ],
    shell: [
      {
        id: 'shell-entry',
        label: 'French Door Entry',
        caption: 'Standing at French Door Entry — Unfurnished 25.93 m² Workshop Shell',
        desc: 'Drag to look 360° across the Egger Protect floorplate, vertical butt-jointed OSB3 walls, unlined joists, and bathroom enclosure.',
        pos: [4.00, 0.65, 1.82],
        target: [2.60, 2.90, 1.35],
        fov: 68,
      },
      {
        id: 'shell-right',
        label: 'Right Wing → Front',
        caption: 'Standing in Rear-Right Workshop Corner Looking Toward Front Glazing',
        desc: 'Diagonal view across the full open workshop floor toward the French doors, tall windows, clerestories, and bathroom partition.',
        pos: [6.95, 3.15, 1.82],
        target: [2.60, 0.45, 1.45],
        fov: 68,
      },
      {
        id: 'shell-left',
        label: 'Front-Left → Full Length',
        caption: 'Standing Near Front-Left Window Looking Down the Full 7462 mm Span',
        desc: 'Shows the uninterrupted workshop/gym length, 50 mm skirting-to-sill clearance, and sloped 4.0° roof framing.',
        pos: [1.15, 1.25, 1.82],
        target: [7.20, 2.20, 1.40],
        fov: 68,
      },
      {
        id: 'shell-bath',
        label: 'Bathroom Shell (Inside)',
        caption: 'Standing Inside the 2100 × 1200 mm Bathroom Shell',
        desc: 'Inspect the vertical OSB3 wall lining, 145 mm skirting, exposed roof joists, and pocket sliding door frame.',
        pos: [1.95, 3.15, 1.78],
        target: [0.60, 3.00, 1.35],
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
const resetCameraBtn = document.getElementById('reset-camera');
const downloadGlb = document.getElementById('download-glb');

let renderer;
try {
  renderer = new THREE.WebGLRenderer({ canvas, antialias: true, powerPreference: 'high-performance' });
} catch (err) {
  loadingText.textContent = `WebGL 3D rendering is unavailable in this browser (${err.message}). View the full renders below.`;
  const spinner = loadingEl.querySelector('.spinner');
  if (spinner) spinner.hidden = true;
  throw err;
}
renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2));
renderer.outputColorSpace = THREE.SRGBColorSpace;
renderer.toneMapping = THREE.ACESFilmicToneMapping;
renderer.toneMappingExposure = 0.94;

const scene = new THREE.Scene();
scene.background = new THREE.Color(0xe5eaef);

const camera = new THREE.PerspectiveCamera(42, 16 / 9, 0.05, 80);

// Exterior + warm interior architectural lighting (keeps cedar rich and rooms bright with roof ON)
const hemiLight = new THREE.HemisphereLight(0xf4f7fc, 0xb8aa96, 0.85);
scene.add(hemiLight);

const sunLight = new THREE.DirectionalLight(0xfff6e6, 1.15);
sunLight.position.set(-7, 12, 9);
scene.add(sunLight);

const fillLight = new THREE.DirectionalLight(0xdce8f8, 0.45);
fillLight.position.set(12, 8, -10);
scene.add(fillLight);

// Soft interior ceiling lights positioned cleanly inside each zone (model -> glTF coords)
const interiorLightPositions = [
  [2.2, 1.3, 2.35, 2.4, 7.0],   // Living lounge
  [3.9, 2.4, 2.30, 2.6, 7.0],   // Dining & kitchen
  [6.4, 2.0, 2.35, 2.4, 6.5],   // Double bedroom
  [1.4, 3.1, 2.25, 2.0, 4.5],   // Bathroom
];
for (const [x, y, z, intensity, dist] of interiorLightPositions) {
  const pt = new THREE.PointLight(0xfff5e4, intensity, dist, 1.4);
  pt.position.copy(toGlTF(x, y, z));
  scene.add(pt);
}

// Subtle ground reference plane just below Z = 0
const ground = new THREE.Mesh(
  new THREE.PlaneGeometry(46, 46),
  new THREE.MeshStandardMaterial({ color: 0xdcdad4, roughness: 0.96, metalness: 0.0 })
);
ground.rotation.x = -Math.PI / 2;
ground.position.set(4.0, -0.004, -2.0);
scene.add(ground);

// OrbitControls for Outside & Cutaway modes
const orbit = new OrbitControls(camera, canvas);
orbit.enableDamping = true;
orbit.dampingFactor = 0.08;
orbit.maxPolarAngle = Math.PI * 0.495;
orbit.minDistance = 1.0;
orbit.maxDistance = 26.0;

// Shared edge-line material for crisp IngeTrazo architectural edges
const edgeMat = new THREE.LineBasicMaterial({
  color: 0x1b1e24,
  transparent: true,
  opacity: 0.28,
});

// =============================================================================
// Viewer State (Variants, Modes, Presets, First-Person Look-Around & Transitions)
// =============================================================================
const loader = new GLTFLoader();
const modelCache = new Map();

let currentVariant = 'furnished';
let currentMode = 'outside';
let currentPreset = null;
let roofHidden = false;
let activeRoot = null;
let activeRoofNodes = [];

// First-person look-around state (used when currentMode === 'inside')
const fp = {
  active: false,
  dragging: false,
  pointerId: null,
  lastX: 0,
  lastY: 0,
  yaw: 0,
  pitch: 0,
};

// Smooth camera fly-to transition
let transition = null;

function isRoofNodeName(name) {
  return name.startsWith('Roof_') || name.startsWith('Kingspan_') || name.startsWith('PartB_LD2_');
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
  const endPos = toGlTF(...preset.pos);
  const endTarget = toGlTF(...preset.target);
  const endFov = preset.fov;

  // Update active preset pill highlight
  for (const btn of presetStrip.querySelectorAll('.preset-btn')) {
    btn.classList.toggle('is-active', btn.dataset.presetId === preset.id);
  }

  const cfg = MODEL_CONFIGS[currentVariant];
  captionEl.textContent = `${cfg.label} — ${preset.caption}`;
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
    duration: 520,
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

  // Update mode buttons
  for (const btn of document.querySelectorAll('[data-view-mode]')) {
    const active = btn.dataset.viewMode === mode;
    btn.classList.toggle('is-active', active);
    btn.setAttribute('aria-selected', String(active));
  }

  // Roof auto-visibility per mode (user can still override anytime with Hide/Show Roof chip)
  setRoofHidden(mode === 'cutaway');

  if (mode === 'outside') {
    hudBadge.textContent = 'Outside · Orbit';
    hudHint.textContent = 'Drag to orbit · Scroll to zoom · Right-drag to pan';
  } else if (mode === 'cutaway') {
    hudBadge.textContent = 'Inside Cutaway · Roof Hidden';
    hudHint.textContent = 'Drag to orbit inside · Scroll to zoom · Right-drag to pan';
  } else {
    hudBadge.textContent = 'Inside · Person Eye-Level';
    hudHint.textContent = 'Drag to look around 360° · Scroll to adjust zoom · Pick any room above';
  }

  renderPresetButtons(false);
  const first = getPresetsFor(currentVariant, currentMode)[0];
  if (first) goToPreset(first, instant);
}

// First-person pointer look-around handlers (for Inside mode)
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
// GLB Model Loading & Crisp Architectural Edge Pass
// =============================================================================
function prepareModel(gltfScene) {
  const roofNodes = [];
  gltfScene.traverse((obj) => {
    if (obj.name && isRoofNodeName(obj.name)) {
      roofNodes.push(obj);
    }
    if (obj.isMesh && obj.geometry) {
      const mat = obj.material;
      if (mat) {
        // Keep interior and thin surfaces cleanly visible from inside rooms
        if (mat.transparent) {
          mat.depthWrite = false;
          mat.side = THREE.DoubleSide;
        }
      }
      // Add crisp subtle architectural edge lines on box/planar geometry (skip transparent glass)
      const isGlass = mat && mat.transparent && mat.opacity < 0.7;
      const vertCount = obj.geometry.attributes?.position?.count || 0;
      if (!isGlass && vertCount <= 120) {
        const edges = new THREE.EdgesGeometry(obj.geometry, 32);
        const line = new THREE.LineSegments(edges, edgeMat);
        line.raycast = () => {};
        obj.add(line);
      }
    }
  });
  return { root: gltfScene, roofNodes };
}

async function loadVariant(variant, isInitial = false) {
  currentVariant = variant;
  const cfg = MODEL_CONFIGS[variant];
  downloadGlb.setAttribute('href', cfg.url);

  for (const btn of document.querySelectorAll('[data-model-variant]')) {
    const active = btn.dataset.modelVariant === variant;
    btn.classList.toggle('is-active', active);
    btn.setAttribute('aria-selected', String(active));
  }

  if (activeRoot) {
    activeRoot.visible = false;
  }

  let entry = modelCache.get(variant);
  if (!entry) {
    loadingText.textContent = `Loading ${cfg.label} (${cfg.meta})…`;
    loadingEl.hidden = false;
    try {
      const gltf = await loader.loadAsync(cfg.url);
      entry = prepareModel(gltf.scene);
      scene.add(entry.root);
      modelCache.set(variant, entry);
    } catch (err) {
      loadingText.textContent = `Could not load 3D model (${err.message})`;
      return;
    } finally {
      loadingEl.hidden = true;
    }
  }

  activeRoot = entry.root;
  activeRoofNodes = entry.roofNodes;
  activeRoot.visible = true;
  setRoofHidden(currentMode === 'cutaway');

  renderPresetButtons(false);
  const presets = getPresetsFor(currentVariant, currentMode);
  const matched = currentPreset && presets.find((p) => p.id === currentPreset.id);
  goToPreset(matched || presets[0], isInitial);
}

// =============================================================================
// UI Event Bindings
// =============================================================================
for (const btn of document.querySelectorAll('[data-model-variant]')) {
  btn.addEventListener('click', () => {
    const next = btn.dataset.modelVariant;
    if (next !== currentVariant) loadVariant(next, false);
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

resetCameraBtn.addEventListener('click', () => {
  if (currentPreset) goToPreset(currentPreset, false);
});

// Resize observer for crisp HiDPI canvas sizing
function resizeRenderer() {
  const w = stage.clientWidth;
  const h = stage.clientHeight;
  if (w === 0 || h === 0) return;
  renderer.setSize(w, h, false);
  camera.aspect = w / h;
  camera.updateProjectionMatrix();
}
new ResizeObserver(resizeRenderer).observe(stage);
resizeRenderer();

// Animation loop
function animate(now) {
  requestAnimationFrame(animate);

  if (transition) {
    const tRaw = Math.min(1, (now - transition.startTime) / transition.duration);
    const t = 1 - Math.pow(1 - tRaw, 3); // easeOutCubic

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
requestAnimationFrame(animate);

// Boot with Furnished Granny Annex in Outside mode (and pre-set HUD cleanly)
setViewMode('outside', true);
loadVariant('furnished', true);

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

// Fallback for browsers without native closedby="any" support (e.g. Safari)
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
