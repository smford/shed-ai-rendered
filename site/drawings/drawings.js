// Interactive Signpost Filtering & Native <dialog closedby="any"> Sheet / Render Viewer

const filterButtons = document.querySelectorAll('[data-pack-filter]');
const packCards = document.querySelectorAll('[data-pack-category]');

if (filterButtons.length && packCards.length) {
  filterButtons.forEach((btn) => {
    btn.addEventListener('click', () => {
      const cat = btn.dataset.packFilter;
      filterButtons.forEach((b) => {
        const active = b === btn;
        b.classList.toggle('is-active', active);
        b.setAttribute('aria-pressed', String(active));
      });
      packCards.forEach((card) => {
        card.hidden = cat !== 'all' && card.dataset.packCategory !== cat;
      });
    });
  });
}

// Native <dialog closedby="any"> Lightbox with Safari backdrop fallback
const dlg = document.getElementById('sheet-lightbox');
if (dlg) {
  const dlgImg = dlg.querySelector('[data-dlg-img]');
  const dlgTitle = dlg.querySelector('[data-dlg-title]');
  const dlgPdf = dlg.querySelector('[data-dlg-pdf]');
  const dlgSvg = dlg.querySelector('[data-dlg-svg]');
  const closeBtn = dlg.querySelector('[data-dlg-close]');

  document.querySelectorAll('[data-sheet-open]').forEach((trigger) => {
    trigger.addEventListener('click', () => {
      const svgUrl = trigger.dataset.sheetSvg || '';
      const pdfUrl = trigger.dataset.sheetPdf || '';
      dlgImg.src = svgUrl;
      dlgImg.alt = trigger.dataset.sheetTitle || 'Preview';
      dlgTitle.textContent = trigger.dataset.sheetTitle || 'Preview';
      if (dlgSvg) {
        dlgSvg.href = svgUrl || '#';
        dlgSvg.hidden = !svgUrl;
      }
      if (dlgPdf) {
        dlgPdf.href = pdfUrl || '#';
        dlgPdf.hidden = !pdfUrl;
      }
      dlg.showModal();
    });
  });

  if (closeBtn) {
    closeBtn.addEventListener('click', () => dlg.close());
  }

  // Fallback light-dismiss for browsers without closedby="any" support (Safari)
  if (!('closedBy' in HTMLDialogElement.prototype)) {
    const outside = (e) => {
      const r = dlg.getBoundingClientRect();
      return e.clientX < r.left || e.clientX > r.right || e.clientY < r.top || e.clientY > r.bottom;
    };
    let pressedOutside = false;
    dlg.addEventListener('pointerdown', (e) => {
      pressedOutside = outside(e);
    });
    dlg.addEventListener('pointerup', (e) => {
      if (pressedOutside && outside(e)) {
        dlg.close();
      }
    });
  }
}
