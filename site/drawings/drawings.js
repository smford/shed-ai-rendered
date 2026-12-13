// Interactive Signpost Filtering & Native <dialog closedby="any"> Sheet Viewer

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
      dlgImg.src = trigger.dataset.sheetSvg;
      dlgImg.alt = trigger.dataset.sheetTitle;
      dlgTitle.textContent = trigger.dataset.sheetTitle;
      dlgPdf.href = trigger.dataset.sheetPdf;
      dlgSvg.href = trigger.dataset.sheetSvg;
      dlg.showModal();
    });
  });

  if (closeBtn) {
    closeBtn.addEventListener('click', () => dlg.close());
  }

  // Fallback light-dismiss for browsers without closedby="any" support
  dlg.addEventListener('click', (e) => {
    const rect = dlg.getBoundingClientRect();
    const inside =
      e.clientX >= rect.left &&
      e.clientX <= rect.right &&
      e.clientY >= rect.top &&
      e.clientY <= rect.bottom;
    if (!inside) {
      dlg.close();
    }
  });
}
