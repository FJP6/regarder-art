/* Keep image annotations inside their authored frames at every image size. */
(() => {
  const observed = new WeakSet();
  let pending = false;
  function fit() {
    pending = false;
    document.querySelectorAll('.ra-trace-stage').forEach(stage => {
      if (!observed.has(stage)) {
        observed.add(stage);
        resizeObserver?.observe(stage);
      }
      stage.querySelectorAll('.ra-trace-text').forEach(box => {
        if (!box.getClientRects().length) return;
        const content = box.querySelector('.ra-trace-text-content');
        if (!content) return;
        box.style.removeProperty('font-size');
        const style = getComputedStyle(box);
        const height = box.clientHeight - parseFloat(style.paddingTop) - parseFloat(style.paddingBottom);
        if (height <= 0) return;
        const fits = () => content.getBoundingClientRect().height <= height + .1 && content.scrollWidth <= content.clientWidth;
        if (fits()) return;
        let low = 0, high = parseFloat(style.fontSize);
        for (let i = 0; i < 12; i++) {
          const size = (low + high) / 2;
          box.style.fontSize = size + 'px';
          if (fits()) low = size;
          else high = size;
        }
        box.style.fontSize = Math.floor(low * 100) / 100 + 'px';
      });
    });
  }
  function schedule() {
    if (!pending) {
      pending = true;
      requestAnimationFrame(fit);
    }
  }
  const resizeObserver = typeof ResizeObserver === 'undefined' ? null : new ResizeObserver(schedule);
  new MutationObserver(schedule).observe(document.body, {subtree: true, childList: true, attributes: true, attributeFilter: ['hidden']});
  window.addEventListener('resize', schedule);
  document.fonts?.ready.then(schedule);
  schedule();
})();
