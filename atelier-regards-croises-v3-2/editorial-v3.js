/* V3.0 — shared editorial style, visual comparisons and optional image annotations. */
'use strict';
const RC_V3_NAV=`
.ra-site-header.ra-site-header{background:#59313e!important;color:#fff!important}
.ra-site-header.ra-site-header nav.ra-nav{display:flex!important;align-items:center!important;justify-content:space-between!important;max-width:1280px!important;min-height:60px!important;padding:5px 28px!important;gap:22px!important;flex-wrap:nowrap!important}
.ra-site-header nav.ra-nav>a.ra-brand{font:700 15px/1.3 Tahoma,Arial,sans-serif!important;letter-spacing:.07em!important;text-transform:none!important;white-space:nowrap}
.ra-site-header nav.ra-nav>.ra-links{flex:1!important;justify-content:center!important;gap:16px!important;padding-top:10px!important;border-top:1px solid #ffffff40!important}
.ra-site-header nav.ra-nav>.ra-links a{font:400 12px/1.4 Tahoma,Arial,sans-serif!important;padding:5px 0!important}.ra-site-header nav.ra-nav>.ra-links a[aria-current=page]{border-bottom:1px solid white!important}
.ra-site-header nav.ra-nav>.ra-languages{display:flex!important;gap:6px!important;margin:0!important}.ra-site-header nav.ra-nav>.ra-languages a{width:32px!important;min-width:32px!important;height:32px!important;border:1px solid #ffffff70!important;border-radius:3px!important;font:700 11px/1 Tahoma,Arial,sans-serif!important}.ra-site-header nav.ra-nav>.ra-languages a[aria-current=page]{background:#fff!important;color:#59313e!important}
@media(max-width:1000px){.ra-site-header.ra-site-header nav.ra-nav{flex-wrap:wrap!important;padding:12px 20px!important;gap:12px!important}.ra-site-header nav.ra-nav>.ra-links{order:3!important;flex-basis:100%!important;flex-wrap:wrap!important;gap:8px 16px!important}}
`;
const RC_V3_STORY=`html,body{background:#f7f4ed!important}body{margin:0!important;padding:0!important;color:#243b4b;font:16px/1.65 Tahoma,Arial,sans-serif}header.ra-story-header{display:block;background:#142f43;padding:0 28px;color:#fff}header.ra-story-header a{color:#fff;text-decoration:none}.ra-story-top,.ra-story-bottom{max-width:1100px;margin:auto;display:grid;align-items:center;gap:16px}.ra-story-top{grid-template-columns:1fr auto 1fr;padding:17px 0}.ra-story-brand{grid-column:2;font:500 38px/1.05 "Cormorant Garamond",Georgia,serif;letter-spacing:-.04em}.ra-story-top nav{justify-self:end;display:flex;gap:12px;font:400 13px "Space Grotesk",Arial,sans-serif}.ra-story-top [aria-current]{border-bottom:1px solid white}.ra-story-bottom{grid-template-columns:1fr auto;border-top:1px solid #ffffff40;padding:10px 0;font:400 13px "Space Grotesk",Arial,sans-serif}.ra-story-bottom span{font-size:11px;letter-spacing:.12em}main.story{box-sizing:border-box;background:transparent!important;box-shadow:none!important;border-radius:0!important;max-width:780px!important;margin:30px auto!important;padding:20px 28px!important}main.story h1{font:500 clamp(36px,5vw,54px)/1.1 "Cormorant Garamond",Georgia,serif!important;margin:12px 0 25px}.ra-story-kicker{font:500 11px "Space Grotesk",Arial,sans-serif!important;letter-spacing:.13em;color:#80543e;text-transform:uppercase}main.story figure{margin:22px 0;text-align:center}main.story figure img{display:block;margin:auto;max-width:100%;max-height:min(470px,59vh);width:auto;height:auto;object-fit:contain}main.story figcaption{text-align:center;overflow-wrap:anywhere;font-size:12px}main.story p{white-space:pre-line}.rc-story-end a{color:#142f43;text-underline-offset:4px} @media(max-width:650px){header.ra-story-header{padding:0 16px}.ra-story-top{grid-template-columns:1fr auto}.ra-story-brand{grid-column:1;font-size:32px}.ra-story-bottom{gap:8px}main.story{padding:16px 20px!important;margin:20px auto!important}}`;
const RC_V3_IMAGES=`.rc-designed .credit{text-align:center;max-width:100%;margin:8px auto 0}.rc-designed .compare{background:#171717!important;color:#fffaf0!important;border:0!important;border-radius:0!important;padding:clamp(16px,3vw,30px)!important}.rc-designed .compare :is(h3,p,figcaption,a){color:#fffaf0!important}.rc-v3-compare-images{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,180px),1fr));align-items:start;gap:18px;margin:18px 0}.rc-v3-compare-images figure{margin:0;text-align:center;min-width:0}.rc-v3-compare-images img{display:block;width:100%;height:clamp(160px,25vw,340px);object-fit:contain;cursor:zoom-in}.rc-v3-compare-images figcaption{font-size:12px;margin:6px 0;overflow-wrap:anywhere}.rc-v3-mark-wrap{position:relative;display:inline-block;max-width:100%;vertical-align:top;line-height:0}.rc-v3-mark-wrap img{width:auto!important;max-width:100%!important;height:auto!important;margin:0!important}.rc-v3-mark-host{text-align:center}.rc-v3-overlay{position:absolute;inset:0;width:100%;height:100%;pointer-events:none;overflow:visible}.rc-v3-overlay[hidden]{display:none!important}.rc-v3-mark-btn{display:block;margin:10px auto 0;border:1px solid currentColor;background:transparent;color:inherit;border-radius:3px;padding:7px 12px;cursor:pointer;font:13px Tahoma,Arial,sans-serif}.rc-v3-mark-btn:focus-visible{outline:2px solid #b48a3e;outline-offset:3px}.rc-v3-mark-btn[aria-pressed=true]{background:#59313e;color:#fff}.rc-v3-overlay rect,.rc-v3-overlay line{stroke:#ffe06c;stroke-width:2.5;vector-effect:non-scaling-stroke;fill:none;filter:drop-shadow(0 0 1px #000)}.rc-v3-overlay text{font:4px Tahoma,Arial,sans-serif;fill:#fff;paint-order:stroke;stroke:#161616;stroke-width:1;stroke-linejoin:round}.rc-v3-annotations textarea{min-height:68px}.rc-v3-annotations summary{cursor:pointer}`;
function rcV3Style(doc,css){const el=doc.createElement('style');el.textContent=css;doc.head.append(el)}
function rcV3Font(doc){const link=doc.createElement('link');link.rel='stylesheet';link.href='https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;1,500&family=Space+Grotesk:wght@400;500&display=swap';doc.head.append(link)}
function rcV3Marks(obj){
 if(Array.isArray(obj?.annotations_v32))return obj.annotations_v32.filter(m=>m&&['cadre','trait','ellipse','fleche','libre','texte'].includes(m.type)&&[m.x,m.y,m.u,m.v].every(n=>Number.isFinite(n)&&n>=0&&n<=100));
 return String(obj?.annotations_v3||'').split(/\r?\n/).map(line=>{let a=line.trim().split(';');if(a.length<5||!['cadre','trait'].includes(a[0].trim()))return null;let nums=a.slice(1,5).map(x=>Number(x.trim()));if(nums.some(x=>!Number.isFinite(x)||x<0||x>100)||a.slice(1,5).some(x=>!x.trim()))return null;let [x,y,u,v]=nums;if(a[0].trim()==='cadre'&&(u<=0||v<=0||x+u>100.0001||y+v>100.0001))return null;return {type:a[0].trim(),x,y,u,v,fr:a[5]?.trim()||'',en:a[6]?.trim()||''}}).filter(Boolean)
}
function rcV3Svg(svg,tag,attrs){const el=svg.ownerDocument.createElementNS('http://www.w3.org/2000/svg',tag);for(const [k,v] of Object.entries(attrs))el.setAttribute(k,v);return el}
function rcV3DrawMark(svg,m,l){
 const g=rcV3Svg(svg,'g',{}), color=/^#[0-9a-f]{6}$/i.test(m.color||'')?m.color:'#ffe06c', width=Math.max(1,Math.min(8,Number(m.width)||2.5));
 const style={stroke:color,'stroke-width':width,'vector-effect':'non-scaling-stroke',fill:'none','stroke-linecap':'round','stroke-linejoin':'round',style:'stroke:'+color+';stroke-width:'+width+'px;fill:none;filter:drop-shadow(0 0 1px #000)'};
 const add=(tag,attrs)=>g.append(rcV3Svg(svg,tag,{...attrs,...style}));
 if(m.type==='cadre')add('rect',{x:m.x,y:m.y,width:m.u,height:m.v});
 if(m.type==='ellipse')add('ellipse',{cx:m.x+m.u/2,cy:m.y+m.v/2,rx:m.u/2,ry:m.v/2});
 if(m.type==='trait'||m.type==='fleche'){
 add('line',{x1:m.x,y1:m.y,x2:m.u,y2:m.v});
 if(m.type==='fleche'){const a=Math.atan2(m.v-m.y,m.u-m.x),d=Math.min(3,Math.hypot(m.u-m.x,m.v-m.y)*.45);add('polyline',{points:[ [m.u-d*Math.cos(a-.5),m.v-d*Math.sin(a-.5)],[m.u,m.v],[m.u-d*Math.cos(a+.5),m.v-d*Math.sin(a+.5)] ].map(p=>p.join(',')).join(' ')});}}
 if(m.type==='libre'&&Array.isArray(m.points))add('polyline',{points:m.points.filter(p=>Array.isArray(p)&&p.length===2&&p.every(n=>Number.isFinite(n)&&n>=0&&n<=100)).map(p=>p.join(',')).join(' ')});
 const label=l==='en'?m.en:m.fr;
 if(label){const x=Number.isFinite(m.lx)?m.lx:Math.min(85,m.x),y=Number.isFinite(m.ly)?m.ly:Math.max(5,m.y-2);const t=rcV3Svg(svg,'text',{x,y,'text-anchor':x>85?'end':'start',style:'font:4px Tahoma,Arial,sans-serif;fill:#fff;paint-order:stroke;stroke:#161616;stroke-width:1;stroke-linejoin:round'});t.textContent=label;g.append(t)}
 svg.append(g);return g
}
function rcV3Annotate(img,obj,l){const marks=rcV3Marks(obj);if(!img||!marks.length)return;const doc=img.ownerDocument,host=doc.createElement('div'),wrap=doc.createElement('span');host.className='rc-v3-mark-host';wrap.className='rc-v3-mark-wrap';img.before(host);host.append(wrap);wrap.append(img);const svg=rcV3Svg({ownerDocument:doc},'svg',{class:'rc-v3-overlay',viewBox:'0 0 100 100',preserveAspectRatio:'none','aria-hidden':'true',hidden:''});for(const m of marks)rcV3DrawMark(svg,m,l);wrap.append(svg);const b=doc.createElement('button');b.type='button';b.className='rc-v3-mark-btn';b.setAttribute('aria-pressed','false');b.textContent=l==='en'?'Show details and lines':'Afficher les repères et tracés';b.dataset.showLabel=b.textContent;b.dataset.hideLabel=l==='en'?'Hide details and lines':'Masquer les repères et tracés';host.append(b)}
function rcV3Toggle(e){const b=e.target.closest('.rc-v3-mark-btn');if(!b)return;const svg=b.parentElement.querySelector('.rc-v3-overlay'),on=b.getAttribute('aria-pressed')!=='true';b.setAttribute('aria-pressed',String(on));svg.toggleAttribute('hidden',!on);b.textContent=on?b.dataset.hideLabel:b.dataset.showLabel}
document.addEventListener('click',rcV3Toggle);
function rcV3ToggleScript(doc){const s=doc.createElement('script');s.textContent='document.addEventListener("click",'+rcV3Toggle.toString()+');';doc.body.append(s)}
function rcV3Comparisons(root,l,paths,preview){root.querySelectorAll('.compare').forEach((block,i)=>{let c=data.comparisons[i];if(!c)return;const doc=block.ownerDocument,grid=doc.createElement('div');grid.className='rc-v3-compare-images';for(const j of [...new Set(c.indices||[])]){let w=data.works[j],src=w&&(preview?w.image:paths?.get(w.id));if(!src)continue;const f=doc.createElement('figure'),img=doc.createElement('img'),caption=doc.createElement('figcaption');img.src=(!preview&&l==='en'?'../':'')+src;img.alt=t(w,'title',l);img.dataset.zoom='comparison-'+i+'-'+j;img.dataset.caption=t(w,'title',l);img.tabIndex=0;img.setAttribute('role','button');if(preview)img.onclick=()=>zoom(img.src);caption.textContent=[t(w,'artist',l),t(w,'title',l)].filter(Boolean).join(' · ');f.append(img,caption);grid.append(f)}if(grid.children.length)block.querySelector('h3')?.after(grid)})}
function rcV3Nav(doc,l,slug,preview=false){const existing=doc.querySelector('header.ra-site-header');if(!existing)return;const brand=existing.querySelector('.ra-brand');brand.innerHTML='Regarder <em>l’Art</em>';brand.setAttribute('href','index.html');existing.querySelectorAll('.ra-links a').forEach(a=>{const href=a.getAttribute('href').replace(/^\.\.\//,'');a.setAttribute('href',l==='en'&&href==='a-propos.html'?'../'+href:href);if(href==='regards-croises.html')a.setAttribute('aria-current','page')});existing.querySelectorAll('.ra-languages a').forEach(a=>{const lang=a.getAttribute('lang');a.removeAttribute('aria-current');if(lang===l)a.setAttribute('aria-current','page');a.href=(lang===l?'':lang==='fr'?'../':'en/')+slug+'.html'});}
const rcV3OldStory=storyHTML;
storyHTML=function(m,l,imagePath,iconPath,preview=false,context={}){const doc=rcParse(rcV3OldStory(m,l,imagePath,iconPath,preview,context)),en=l==='en',slug=context.slug||slugify(data.slug||data.title_fr),back=slug+'.html#'+(context.anchor||rcMedAnchor(m)),file=context.storyFile||'index.html',main=doc.querySelector('main.story');doc.querySelector('header.ra-site-header')?.remove();doc.querySelector('.rc-story-toolbar')?.remove();main.querySelector('.rc-story-bottom')?.remove();main.querySelector('img.icon')?.remove();const header=doc.createElement('header');header.className='ra-story-header';const frHref=(en?'../':'')+file,enHref=(en?'':'en/')+file;header.innerHTML=`<div class="ra-story-top"><a class="ra-story-brand" href="index.html">Regarder <em>l’Art</em></a><nav aria-label="${en?'Language':'Langue'}"><a href="${esc(frHref)}" ${en?'':'aria-current="page"'}>FR</a><a href="${esc(enHref)}" ${en?'aria-current="page"':''}>EN</a></nav></div><div class="ra-story-bottom"><a href="${esc(back)}" class="rc-v3-return">← ${en?'Back to the medallion':'Retour au médaillon'}</a><span>${en?'STORIES':'RÉCITS'}</span></div>`;doc.body.prepend(header);const kicker=doc.createElement('div');kicker.className='ra-story-kicker';kicker.textContent=(t(data,'title',l)|| (en?'Art in Dialogue':'Regards croisés'))+' · '+(en?'EXPLORING THE ARTWORK':'AU FIL DE L’ŒUVRE');main.prepend(kicker);const p=doc.createElement('p');p.className='rc-story-end';const a=doc.createElement('a');a.className='rc-v3-return';a.setAttribute('href',back);a.textContent=en?'← Back to the medallion':'← Retour au médaillon';p.append(a);main.append(p);if(preview){header.querySelectorAll('.ra-story-top a').forEach(a=>{a.removeAttribute('href');a.setAttribute('aria-disabled','true')});doc.querySelectorAll('.rc-v3-return').forEach(a=>a.dataset.rcPreviewReturn=context.anchor||rcMedAnchor(m));const s=doc.createElement('script');s.textContent="document.querySelectorAll('.rc-v3-return').forEach(a=>a.addEventListener('click',e=>{e.preventDefault();parent.postMessage({type:'rc-return-medallion',anchor:a.dataset.rcPreviewReturn},'*')}));";doc.body.append(s)}else rcV3Font(doc);rcV3Annotate(main.querySelector('figure img'),m,l);rcV3Style(doc,RC_V3_STORY+RC_V3_IMAGES);rcV3ToggleScript(doc);return rcSerialize(doc)};
const rcV3OldPage=pageHTML;
pageHTML=function(l,paths,stories,slug){const doc=rcParse(rcV3OldPage(l,paths,stories,slug));rcV3Nav(doc,l,slug);rcV3Comparisons(doc,l,paths,false);doc.querySelectorAll('article.art-row').forEach((row,i)=>rcV3Annotate(row.querySelector('img.work-image'),data.works[i],l));rcV3Font(doc);rcV3Style(doc,RC_V3_NAV+RC_V3_IMAGES);rcV3ToggleScript(doc);return rcSerialize(doc)};
const rcV3OldPreview=renderPreview;
renderPreview=function(){rcV3OldPreview();const root=$('preview');rcV3Comparisons(root,language,null,true);root.querySelectorAll('article.art-row').forEach((row,i)=>rcV3Annotate(row.querySelector('img.work-image'),data.works[i],language));let css=$('rc-v3-preview-css');if(!css){css=document.createElement('style');css.id='rc-v3-preview-css';document.head.append(css)}css.textContent=RC_V3_IMAGES+'#preview .site-head{background:#59313e;color:#fffaf0;font:700 15px/1.3 Tahoma,Arial,sans-serif;letter-spacing:.07em;padding:16px 20px}';};
function rcV3EditorField(obj,where,kind){let el=document.createElement('details');el.className='rc-v3-annotations';el.innerHTML='<summary>Repères et tracés (facultatif)</summary><p class="help">Une ligne par repère : cadre;x;y;largeur;hauteur;texte FR;texte EN<br>Ou : trait;x1;y1;x2;y2;texte FR;texte EN.<br>Coordonnées en % de l’image, depuis le coin supérieur gauche. Exemple : cadre;20;30;25;15;Le sourire;The smile</p><textarea aria-label="Repères et tracés" placeholder="cadre;20;30;25;15;Le sourire;The smile"></textarea>';const area=el.querySelector('textarea');area.value=obj.annotations_v3||'';area.addEventListener('input',()=>{obj.annotations_v3=area.value;renderPreview()});where.append(el)}
const rcV3OldEditor=renderEditor;
renderEditor=function(){rcV3OldEditor();data.works.forEach(w=>{const box=qa('#works > [data-work-id]').find(el=>el.dataset.workId===w.id);if(!box)return;rcV3EditorField(w,box,'work');w.medallions.forEach(m=>{const med=[...box.querySelectorAll('[data-med-id]')].find(el=>el.dataset.medId===m.id);if(med)rcV3EditorField(m,med,'med')})})};
renderEditor();renderPreview();

// Optional editorial fields for a chronological project.
function rcSequence(root,l){
 const rows=Array.from(root.querySelectorAll('article.art-row'));
 if(!rows.length || !data.works.some(w=>t(w,'focus',l)))return;
 const doc=rows[0].ownerDocument;
 function element(tag,text){
  const node=doc.createElement(tag);
  node.textContent=text||'';
  return node;
 }
 const nav=element('nav');
 nav.style.cssText='display:flex;flex-wrap:wrap;gap:12px;margin:1em auto 2em';
 rows[0].before(nav);
 rows.forEach((row,i)=>{
  const w=data.works[i], link=element('a'), photo=row.querySelector('img.work-image');
  row.id='oeuvre-'+(i+1);
  link.href='#'+row.id;
  link.style.cssText='flex:1 1 92px;text-align:center;color:inherit;font-size:13px';
  const thumb=element('img');
  thumb.src=photo.getAttribute('src');
  thumb.alt=t(w,'artist',l);
  thumb.style.cssText='display:block;width:100%;height:90px;object-fit:contain;margin-bottom:6px';
  link.append(thumb,w.date,element('br'),t(w,'artist',l));
  nav.append(link);
  const focus=element('h3',t(w,'focus',l));
  row.before(focus);
  if(t(w,'transition',l))row.after(element('p',t(w,'transition',l)));
 });
 const blocks=Array.from(root.querySelectorAll('.compare'));
 const heading=blocks[0]?.previousElementSibling;
 blocks.forEach((block,i)=>{
  const id=data.comparisons[i]?.after_id;
  if(id)rows[data.works.findIndex(w=>w.id===id)]?.after(block);
 });
 if(heading?.tagName==='H2' && blocks.every((b,i)=>data.comparisons[i]?.after_id && data.works.some(w=>w.id===data.comparisons[i].after_id)))heading.remove();
 if(t(data,'further_body',l)){
  const end=element('section');
  end.append(element('h2',t(data,'further_title',l)));
  t(data,'further_body',l).split('\n\n').forEach(p=>end.append(element('p',p)));
  const last=rows.at(-1);
  (last.nextElementSibling?.matches('.compare')?last.nextElementSibling:last).after(end);
 }
}
const rcSequencePage=pageHTML,rcSequencePreview=renderPreview;
pageHTML=function(l,...args){
 const html=rcSequencePage(l,...args);
 if(!data.works.some(w=>t(w,'focus',l)))return html;
 const doc=rcParse(html);
 rcSequence(doc,l);
 return rcSerialize(doc);
};
renderPreview=function(){rcSequencePreview();rcSequence($('preview'),language)};
