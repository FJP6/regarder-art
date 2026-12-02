/* Regarder l’Art — shared bilingual footer. Edit navigation here. */
(function () {
  'use strict';
  function mount() {
    if (!document.body || document.querySelector('#ra-common-footer')) return;
    if (/\/(?:atelier-|_atelier\/)/i.test(location.pathname)) return;
    var english = /^en(?:-|$)/i.test(document.documentElement.lang) || /\/en\//i.test(location.pathname);
    var prefix = english ? '/en/' : '/';
    var labels = english ? {
      motto: 'Learn to see, dare to look.', nav: 'Footer navigation',
      news: 'What’s new', about: 'About', credits: 'Sources & credits', contact: 'Contact'
    } : {
      motto: 'Apprendre à voir, oser regarder.', nav: 'Navigation de pied de page',
      news: 'Nouveautés', about: 'À propos', credits: 'Sources & crédits', contact: 'Contact'
    };
    var links = [
      [prefix + 'nouveautes.html', labels.news],
      [prefix + 'a-propos.html', labels.about],
      [prefix + 'credits.html', labels.credits],
      ['/contact.html', labels.contact]
    ];
    var footer = document.createElement('footer');
    footer.id = 'ra-common-footer';
    var wrap = document.createElement('div');
    wrap.className = 'ra-footer-inner';
    var brand = document.createElement('div');
    brand.className = 'ra-footer-brand';
    var home = document.createElement('a');
    home.href = prefix + 'index.html';
    home.textContent = 'REGARDER L’ART';
    var motto = document.createElement('p');
    motto.textContent = labels.motto;
    brand.append(home, motto);
    var nav = document.createElement('nav');
    nav.setAttribute('aria-label', labels.nav);
    links.forEach(function (item) {
      var a = document.createElement('a');
      a.href = item[0];
      a.textContent = item[1];
      if (location.pathname === item[0]) a.setAttribute('aria-current', 'page');
      nav.appendChild(a);
    });
    wrap.append(brand, nav);
    footer.appendChild(wrap);
    var old = Array.from(document.querySelectorAll('footer')).find(function (f) {
      return !f.closest('article, aside, section, figure, dialog, template, [role="dialog"]');
    });
    if (old) {
      // Preserve useful links or special content in non-standard footers.
      var standard = Array.from(old.querySelectorAll('a[href]')).every(function(a) {
        return /(?:^|\/)(?:index|nouveautes|a-propos|credits|contact)\.html(?:[#?].*)?$/i.test(a.getAttribute('href'));
      });
      var genericText = /Regarder\s+l[’'‘ ]?Art|Apprendre à voir|Apprendre à regarder|Comprendre les œuvres|Learn to see|Learning to look|Understanding artworks/i.test(old.textContent);
      if (standard && genericText) old.replaceWith(footer);
      else old.insertAdjacentElement('afterend', footer);
    } else document.body.appendChild(footer);
    var style = document.createElement('style');
    style.id = 'ra-common-footer-style';
    style.textContent = '#ra-common-footer{display:block!important;position:relative!important;clear:both!important;width:100%!important;max-width:none!important;margin:48px 0 0!important;padding:0!important;border:0!important;border-radius:0!important;background:#303c46!important;color:#f5f6f7!important;text-align:left!important;font:14px/1.6 Tahoma,Arial,sans-serif!important;box-sizing:border-box!important}#ra-common-footer .ra-footer-inner{display:flex!important;flex-wrap:wrap!important;align-items:center!important;justify-content:space-between!important;gap:24px!important;max-width:1160px!important;margin:0 auto!important;padding:30px 28px!important;box-sizing:border-box!important}#ra-common-footer .ra-footer-brand{min-width:0!important}#ra-common-footer a{color:#f5f6f7!important;text-decoration:none!important;background:transparent!important;border:0!important;padding:0!important;margin:0!important;font:inherit!important}#ra-common-footer .ra-footer-brand>a{font-weight:700!important;letter-spacing:.07em!important}#ra-common-footer p{margin:4px 0 0!important;color:#d5dbe0!important;font:13px/1.6 Tahoma,Arial,sans-serif!important}#ra-common-footer nav{display:flex!important;flex-wrap:wrap!important;gap:12px 22px!important;align-items:center!important;width:auto!important;max-width:none!important;margin:0!important;padding:0!important;background:transparent!important;border:0!important}#ra-common-footer nav a{white-space:normal!important;font-size:13px!important}#ra-common-footer a:hover,#ra-common-footer a:focus-visible,#ra-common-footer a[aria-current=page]{text-decoration:underline!important;text-underline-offset:4px!important}#ra-common-footer a:focus-visible{outline:2px solid #fff!important;outline-offset:4px!important}@media(max-width:640px){#ra-common-footer .ra-footer-inner{display:block!important;padding:24px 20px!important}#ra-common-footer nav{border-top:1px solid #63717c!important;margin-top:18px!important;padding-top:16px!important}}';
    document.head.appendChild(style);

    // Keep About exclusively in the footer, without touching in-page links.
    document.querySelectorAll('header nav a[href], header.ra-site-header .ra-links a[href]').forEach(function (a) {
      if (a.closest('footer, article, aside, section, dialog')) return;
      var target;
      try { target = new URL(a.getAttribute('href'), location.href); } catch (e) { return; }
      if (target.origin === location.origin && /\/(?:en\/)?a-propos\.html$/i.test(target.pathname)) {
        a.remove();
      }
    });

  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', mount, { once: true });
  else mount();
})();
