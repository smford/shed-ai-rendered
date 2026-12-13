// Interactive 3D model switcher, render gallery tabs, and native <dialog> lightbox

const viewer = document.getElementById('outbuilding-viewer');
const viewerCaption = document.getElementById('viewer-caption');
const downloadGlb = document.getElementById('download-glb');
const resetCameraBtn = document.getElementById('reset-camera');

const DEFAULT_ORBIT = '-38deg 68deg 11.5m';
const DEFAULT_FOV = '38deg';

// 1. Switch between Furnished Granny Annex and Unfurnished Shell 3D .glb exports
for (const btn of document.querySelectorAll('[data-model-src]')) {
  btn.addEventListener('click', () => {
    for (const sibling of btn.parentElement.querySelectorAll('[data-model-src]')) {
      const active = sibling === btn;
      sibling.classList.toggle('is-active', active);
      sibling.setAttribute('aria-selected', String(active));
    }
    viewer.setAttribute('src', btn.dataset.modelSrc);
    viewer.setAttribute('poster', btn.dataset.modelPoster);
    viewerCaption.textContent = btn.dataset.modelLabel;
    downloadGlb.setAttribute('href', btn.dataset.modelDownload);
  });
}

resetCameraBtn?.addEventListener('click', () => {
  viewer.cameraOrbit = DEFAULT_ORBIT;
  viewer.fieldOfView = DEFAULT_FOV;
  viewer.cameraTarget = 'auto auto auto';
});

// 2. Render gallery stage tabs (Furnished Annex vs Unfurnished Shell)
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

// 3. Native <dialog> modal lightbox with light-dismiss fallback for Safari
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
