/* V2.5 — récits en page dédiée, retour au médaillon, zoom partagé. */
function rcMedAnchor(m){return 'medaillon-'+(slugify(String(m.id))||'recit')+'-'+crc32(rcEnc.encode(String(m.id))).toString(16)}
const rcBasePageHTML=pageHTML;
pageHTML=function(l,paths,stories,slug){
 const doc=rcParse(rcBasePageHTML(l,paths,stories,slug));
 const articles=[...doc.querySelectorAll('article.art-row')];
 data.works.forEach((w,i)=>{
  const article=articles[i];if(!article)return;
  article.id='oeuvre-'+(slugify(String(w.id))||i+1);
  [...article.querySelectorAll('.med-icons a')].forEach((link,j)=>{
   const m=w.medallions[j];if(!m)return;
   link.id=rcMedAnchor(m);link.removeAttribute('onclick');link.removeAttribute('target');
   link.setAttribute('aria-label',(l==='en'?'Read: ':'Lire : ')+t(m,'title',l));
  });
 });
 const style=doc.createElement('style');style.textContent='.med-icons a[id]{scroll-margin-top:100px}';doc.head.append(style);
 return rcSerialize(doc);
};
const rcBaseStoryHTML=storyHTML;
storyHTML=function(m,l,imagePath,iconPath,preview=false,context={}){
 const doc=rcParse(rcBaseStoryHTML(m,l,imagePath,iconPath,preview));
 const en=l==='en',prefix=en?'../':'',slug=context.slug||slugify(data.slug||data.title_fr);
 // Story and main page live in the SAME language directory. The ../ prefix
 // is only for shared assets, never for the return link of the English story.
 const anchor=context.anchor||rcMedAnchor(m),back=slug+'.html#'+anchor;
 const backLabel=en?'Back to the medallion':'Retour au médaillon';
 doc.querySelector('.close')?.remove();
 const nav=rcParse(SITE_HEADER).querySelector('header');
 if(nav){
  if(en){
   const translations={'Parcours':'Renaissance Journey','Artistes':'Artists','Regards croisés':'Art in Dialogue','Lieux & musées':'Places & Museums','Écouter & regarder':'Listen & Watch','Carnets de visites':'Travel Journals','À propos':'About'};
   nav.querySelectorAll('.ra-links a').forEach(a=>a.textContent=translations[a.textContent]||a.textContent);
   nav.querySelector('nav')?.setAttribute('aria-label','Main navigation');
  }
  const file=context.storyFile;
  nav.querySelectorAll('.ra-languages a').forEach(a=>{
   const lang=a.getAttribute('lang');a.removeAttribute('aria-current');if(lang===l)a.setAttribute('aria-current','page');
   if(file)a.setAttribute('href',(lang==='fr'?(en?'../':''):(en?'':'en/'))+file);
   else a.setAttribute('href',back);
  });
  doc.body.prepend(nav);
 }
 const bar=doc.createElement('nav');bar.className='rc-story-toolbar';bar.setAttribute('aria-label',en?'Return to the work':'Retour à l’œuvre');
 bar.innerHTML=`<a class="rc-story-back" href="${esc(back)}">← ${backLabel}</a><a class="rc-story-close" href="${esc(back)}" aria-label="${en?'Close the story and return to the medallion':'Fermer le récit et revenir au médaillon'}">×</a>`;
 const main=doc.querySelector('main.story');doc.body.insertBefore(bar,main);
 const bottom=doc.createElement('p');bottom.className='rc-story-bottom';bottom.innerHTML=`<a href="${esc(back)}">← ${backLabel}</a>`;main.append(bottom);
 const css=doc.createElement('style');css.textContent=SITE_HEADER_CSS+`
 html{background:#faf8f4}body{padding:0;background:#faf8f4}.story{margin:18px auto 32px}.rc-story-toolbar{position:sticky;top:0;z-index:1002;max-width:760px;margin:0 auto;padding:12px 18px;display:flex;align-items:center;justify-content:space-between;gap:14px;background:#faf8f4;box-sizing:border-box}.rc-story-back,.rc-story-bottom a{color:#173a59;font-family:Tahoma,Arial,sans-serif;text-decoration:none}.rc-story-back:hover,.rc-story-bottom a:hover{text-decoration:underline}.rc-story-close{display:inline-flex;align-items:center;justify-content:center;flex-shrink:0;width:38px;height:38px;border-radius:5px;background:#b12b32;color:white;font:28px/1 Tahoma,Arial,sans-serif;text-decoration:none}.rc-story-bottom{border-top:1px solid #d9d2c7;margin-top:25px;padding-top:15px}.story figure img[data-zoom]{cursor:zoom-in;max-width:100%;height:auto;object-fit:contain}@media(max-width:700px){.story{margin:10px 10px 25px;box-sizing:border-box}.rc-story-toolbar{padding:10px}.rc-story-back{font-size:13px}}
 `;doc.head.append(css);
 const photo=main.querySelector('figure img');
 if(photo){
  photo.setAttribute('data-zoom','story');photo.setAttribute('data-caption',main.querySelector('figcaption')?.textContent||'');photo.setAttribute('tabindex','0');photo.setAttribute('role','button');
  const link=doc.createElement('link');link.rel='stylesheet';link.href=prefix+'assets/artwork-viewer.css';doc.head.append(link);
  const viewerDoc=rcParse(viewer),dialog=viewerDoc.querySelector('dialog');
  if(en){dialog.setAttribute('aria-label','Explore the artwork');dialog.querySelector('[data-action="minus"]').setAttribute('aria-label','Zoom out');dialog.querySelector('[data-action="plus"]').setAttribute('aria-label','Zoom in');dialog.querySelector('[data-action="reset"]').textContent='Full image';dialog.querySelector('[data-action="close"]').setAttribute('aria-label','Close')}
  doc.body.append(dialog);
  const script=doc.createElement('script');script.src=prefix+'assets/artwork-viewer.js';script.defer=true;doc.body.append(script);
 }
 if(preview){
  // The editor preview is a modal, while exported stories use ordinary links.
  doc.querySelectorAll('.rc-story-toolbar a,.rc-story-bottom a').forEach(a=>a.setAttribute('data-rc-preview-return',anchor));
  const script=doc.createElement('script');
  script.textContent="document.querySelectorAll('[data-rc-preview-return]').forEach(a=>a.addEventListener('click',e=>{e.preventDefault();parent.postMessage({type:'rc-return-medallion',anchor:a.dataset.rcPreviewReturn},'*')}));";
  // Assets normally live on the site; embed the same viewer for offline srcdoc.
  doc.querySelector('link[href$="artwork-viewer.css"]')?.remove();doc.querySelector('script[src$="artwork-viewer.js"]')?.remove();
  const style=doc.createElement('style');style.textContent=RC_VIEWER_ASSETS['assets/artwork-viewer.css'];doc.head.append(style);
  const zoomScript=doc.createElement('script');zoomScript.textContent=RC_VIEWER_ASSETS['assets/artwork-viewer.js'];doc.body.append(zoomScript);
  doc.body.append(script);
 }
 return rcSerialize(doc);
};
const rcStoryPreview=document.createElement('dialog');rcStoryPreview.id='rc-story-preview';
rcStoryPreview.setAttribute('aria-label','Aperçu du récit');
rcStoryPreview.innerHTML='<iframe title="Aperçu du récit" sandbox="allow-scripts allow-same-origin"></iframe>';
document.body.append(rcStoryPreview);
let rcActivePreviewAnchor='';
function rcReturnPreview(){
 rcStoryPreview.close();const target=document.getElementById(rcActivePreviewAnchor);target?.scrollIntoView({block:'center'});target?.focus({preventScroll:true});
}
rcStoryPreview.addEventListener('click',e=>{if(e.target===rcStoryPreview)rcReturnPreview()});
rcStoryPreview.addEventListener('cancel',e=>{e.preventDefault();rcReturnPreview()});
window.addEventListener('message',e=>{if(e.source!==rcStoryPreview.querySelector('iframe').contentWindow)return;if(e.data?.type==='rc-return-medallion'&&e.data.anchor===rcActivePreviewAnchor)rcReturnPreview()});
const rcBaseRenderPreview=renderPreview;
renderPreview=function(){
 rcBaseRenderPreview();
 qa('[data-preview-med]').forEach(a=>{
  const m=data.works.flatMap(w=>w.medallions).find(m=>m.id===a.dataset.previewMed);if(!m)return;
  a.id=rcMedAnchor(m);
  a.onclick=e=>{
   e.preventDefault();rcActivePreviewAnchor=rcMedAnchor(m);
   rcStoryPreview.querySelector('iframe').srcdoc=storyHTML(m,language,m.image,'images/'+medTypes[m.type][2],true,{anchor:rcActivePreviewAnchor});
   rcStoryPreview.showModal();
  };
 });
};
renderPreview();
