const RC_VIEWER_ASSETS={"assets/artwork-viewer.css": "/* Scoped to the shared viewer; artwork page layouts stay independent. */\n#artist-zoom.ra-viewer{position:fixed;inset:0;margin:auto;border:1px solid #364650;border-radius:12px;padding:0;width:calc(100vw - 32px);max-width:1600px;height:94vh;height:94dvh;max-height:100dvh;background:#101c24;color:#f7f3ec;overflow:hidden;font:14px/1.5 Tahoma,Arial,sans-serif;box-shadow:0 20px 80px #0008}\n#artist-zoom.ra-viewer[open]{display:grid;grid-template-rows:auto minmax(0,1fr) auto}\n#artist-zoom.ra-viewer::backdrop{background:#081117ed}\n#artist-zoom .ra-view-bar{display:flex;align-items:center;gap:12px;padding:12px 14px;background:#192a35}\n#artist-zoom .ra-view-controls{display:flex;gap:8px;align-items:center;flex:1}\n#artist-zoom button{position:static;min-width:44px;min-height:44px;border:1px solid #63717b;border-radius:7px;padding:8px 12px;background:#263c49;color:#fff;font:14px Tahoma,Arial,sans-serif;cursor:pointer}\n#artist-zoom button:disabled{opacity:.4;cursor:default}\n#artist-zoom button:focus-visible,#artist-zoom .ra-view-stage:focus-visible{outline:3px solid #edc27a;outline-offset:-3px}\n#artist-zoom button[data-action=\"close\"]{border:0;border-radius:50%;background:#c62828;font-size:24px;font-weight:bold;padding:0;flex-shrink:0}\n#artist-zoom .ra-view-stage{position:relative;min-height:0;overflow:hidden;touch-action:none;user-select:none;-webkit-user-select:none;background:#101c24}\n#artist-zoom .ra-view-stage.is-zoomed{cursor:grab}\n#artist-zoom .ra-view-stage.is-dragging{cursor:grabbing}\n#artist-zoom .ra-view-image{position:absolute;left:50%;top:50%;display:block;max-width:none;max-height:none;margin:0;padding:0;border:0;border-radius:0;object-fit:contain;transform-origin:center;user-select:none;-webkit-user-drag:none;pointer-events:none}\n#artist-zoom .ra-view-footer{padding:8px 16px 12px;background:#192a35;min-height:0;max-height:24vh;overflow:auto}\n#artist-zoom .ra-view-hint{font-size:12px;color:#cbd6dc;margin:0 0 5px}\n#artist-zoom .ra-view-caption{font-size:12px;color:#fff;line-height:1.5;margin:0;white-space:pre-line}\n@media(max-width:600px){#artist-zoom.ra-viewer{width:100vw;height:100vh;height:100dvh;max-width:none;border:0;border-radius:0}#artist-zoom .ra-view-bar{gap:8px;padding:8px 10px;padding-top:max(8px,env(safe-area-inset-top))}#artist-zoom .ra-view-footer{padding-bottom:max(12px,env(safe-area-inset-bottom))}#artist-zoom .ra-view-controls{gap:6px}#artist-zoom button{padding:8px 10px}}\n", "assets/artwork-viewer.js": "/* Regarder l’Art — shared artwork viewer, no external dependency. */\n(()=>{'use strict';\nconst dialog=document.getElementById('artist-zoom');if(!dialog)return;\nconst stage=dialog.querySelector('.ra-view-stage'),image=dialog.querySelector('.ra-view-image'),caption=dialog.querySelector('.ra-view-caption'),hint=dialog.querySelector('.ra-view-hint'),minus=dialog.querySelector('[data-action=\"minus\"]'),plus=dialog.querySelector('[data-action=\"plus\"]'),reset=dialog.querySelector('[data-action=\"reset\"]'),close=dialog.querySelector('[data-action=\"close\"]');\nconst english=document.documentElement.lang==='en',instructions=english?'Zoom, then drag to explore details.':'Zoomez puis faites glisser pour explorer les détails.';\nlet scale=1,x=0,y=0,w=0,h=0,last=null,previousOverflow='',ready=false;\nconst pointers=new Map();\nfunction draw(){const maxX=Math.max(0,(w*scale-stage.clientWidth)/2),maxY=Math.max(0,(h*scale-stage.clientHeight)/2);x=Math.max(-maxX,Math.min(maxX,x));y=Math.max(-maxY,Math.min(maxY,y));image.style.width=w+'px';image.style.height=h+'px';image.style.transform=`translate(calc(-50% + ${x}px),calc(-50% + ${y}px)) scale(${scale})`;minus.disabled=!ready||scale<=1.001;plus.disabled=!ready||scale>=8;reset.disabled=!ready;stage.classList.toggle('is-zoomed',scale>1.001);}\nfunction fit(){if(!ready)return;const ratio=Math.min(stage.clientWidth/image.naturalWidth,stage.clientHeight/image.naturalHeight);w=image.naturalWidth*ratio;h=image.naturalHeight*ratio;scale=1;x=y=0;draw();}\nfunction zoom(next,px=stage.clientWidth/2,py=stage.clientHeight/2){if(!ready)return;next=Math.max(1,Math.min(8,next));const ratio=next/scale,dx=px-stage.clientWidth/2,dy=py-stage.clientHeight/2;x=dx-(dx-x)*ratio;y=dy-(dy-y)*ratio;scale=next;draw();}\nfunction open(trigger){const original=document.getElementById(trigger.dataset.zoom)||trigger;if(!original.src)return;last=trigger;ready=false;scale=1;x=y=0;image.style.visibility='hidden';image.alt=original.alt||'';caption.textContent=original.dataset.caption||original.alt||'';hint.textContent=english?'Loading image…':'Chargement de l’image…';previousOverflow=document.body.style.overflow;dialog.showModal();document.body.style.overflow='hidden';draw();image.onload=()=>{ready=true;image.style.visibility='visible';hint.textContent=instructions;fit();};image.onerror=()=>{hint.textContent=english?'The image could not be loaded. Close and try again.':'L’image n’a pas pu être chargée. Fermez puis réessayez.';};image.src=original.dataset.full||original.currentSrc||original.src;}\ndocument.querySelectorAll('[data-zoom]').forEach(el=>{el.addEventListener('click',()=>open(el));if(el.tagName==='IMG')el.addEventListener('keydown',e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();open(el);}});});\nplus.addEventListener('click',()=>zoom(scale*1.5));minus.addEventListener('click',()=>zoom(scale/1.5));reset.addEventListener('click',fit);close.addEventListener('click',()=>dialog.close());\nstage.addEventListener('wheel',e=>{e.preventDefault();const rect=stage.getBoundingClientRect();zoom(scale*Math.exp(-Math.max(-100,Math.min(100,e.deltaY))*.003),e.clientX-rect.left,e.clientY-rect.top);},{passive:false});\nstage.addEventListener('pointerdown',e=>{if(!ready||e.button>0)return;e.preventDefault();stage.setPointerCapture(e.pointerId);pointers.set(e.pointerId,{x:e.clientX,y:e.clientY});stage.classList.add('is-dragging');});\nstage.addEventListener('pointermove',e=>{if(!pointers.has(e.pointerId))return;e.preventDefault();const old=[...pointers.values()];const prev=pointers.get(e.pointerId);pointers.set(e.pointerId,{x:e.clientX,y:e.clientY});const next=[...pointers.values()];if(next.length===1){x+=e.clientX-prev.x;y+=e.clientY-prev.y;draw();}else if(next.length===2&&old.length===2){const before={x:(old[0].x+old[1].x)/2,y:(old[0].y+old[1].y)/2},after={x:(next[0].x+next[1].x)/2,y:(next[0].y+next[1].y)/2},distance=Math.hypot(old[0].x-old[1].x,old[0].y-old[1].y),rect=stage.getBoundingClientRect();if(distance>0)zoom(scale*Math.hypot(next[0].x-next[1].x,next[0].y-next[1].y)/distance,before.x-rect.left,before.y-rect.top);x+=after.x-before.x;y+=after.y-before.y;draw();}});\nfunction release(e){pointers.delete(e.pointerId);if(!pointers.size)stage.classList.remove('is-dragging');}\n['pointerup','pointercancel','lostpointercapture'].forEach(type=>stage.addEventListener(type,release));image.addEventListener('dragstart',e=>e.preventDefault());\ndialog.addEventListener('keydown',e=>{if(!ready)return;if(e.key==='+'||e.key==='='){e.preventDefault();zoom(scale*1.5);}else if(e.key==='-'){e.preventDefault();zoom(scale/1.5);}else if(e.key==='0'){e.preventDefault();fit();}else if(['ArrowLeft','ArrowRight','ArrowUp','ArrowDown'].includes(e.key)){e.preventDefault();x+=e.key==='ArrowLeft'?60:e.key==='ArrowRight'?-60:0;y+=e.key==='ArrowUp'?60:e.key==='ArrowDown'?-60:0;draw();}});\ndialog.addEventListener('close',()=>{pointers.clear();stage.classList.remove('is-dragging');document.body.style.overflow=previousOverflow;last?.focus({preventScroll:true});});\nnew ResizeObserver(()=>{if(dialog.open)fit();}).observe(stage);\n})();\n"};
/* Atelier Regards croisés V2.4 — publication depuis les données de l'Atelier. */
let rcSiteFiles=[],rcLooseFiles=[],rcBusy=false,rcCardChoices=[];
const rcEnc=new TextEncoder(),rcDec=new TextDecoder();
const rcDate=()=>new Intl.DateTimeFormat('sv-SE',{timeZone:'Europe/Paris',year:'numeric',month:'2-digit',day:'2-digit'}).format(new Date());
const rcNorm=s=>String(s||'').normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase().replace(/[^a-z0-9]/g,'');
const rcParse=s=>new DOMParser().parseFromString(s,'text/html');
const rcSerialize=doc=>'<!doctype html>\n'+doc.documentElement.outerHTML;
const rcSame=(a,b)=>a.length===b.length&&a.every((v,i)=>v===b[i]);
function rcOptions(){return data.publication=Object.assign({credits:true,card:'none',card_target:'',news:'none',date:rcDate(),description_fr:'',description_en:'',sitemap:true},data.publication||{})}
function rcDescription(l){return rcOptions()['description_'+l]||data['subtitle_'+l]||data['intro_'+l]||''}
function rcURL(s){try{return /^https?:$/.test(new URL(s).protocol)}catch{return false}}
function rcCreditText(obj){return obj.personal?'Photographie : auteur du site Regarder l’Art — collection personnelle':obj.credit||''}
function rcSourceText(obj){if(obj.personal)return 'Collection personnelle';if(obj.source_name)return obj.source_name;if(rcURL(obj.source))return new URL(obj.source).hostname;return ''}
function rcPersonal(obj){if(obj.personal){obj.credit='Photographie : auteur du site Regarder l’Art — collection personnelle';if(!obj.licence)obj.licence='Tous droits réservés';obj.source_name='Collection personnelle'}}
const rcOriginalRenderEditor=renderEditor;
renderEditor=function(){
 rcOriginalRenderEditor();
 for(const w of data.works){
  const box=[...$('works').querySelectorAll('[data-work-id]')].find(el=>el.dataset.workId===w.id);
  if(!box)continue;
  const panel=document.createElement('div');panel.className='rc-credit-options';
  panel.innerHTML=`<label><input type="checkbox" data-rc-credit="${esc(w.id)}" ${w.publish_credit!==false?'checked':''}> Ajouter aux crédits du site</label><label><input type="checkbox" data-rc-personal="${esc(w.id)}" ${w.personal?'checked':''}> Photographie personnelle (auteur du site)</label><label>Source — nom, si aucune URL n’est renseignée</label><input data-rc-source="${esc(w.id)}" value="${esc(w.source_name||'')}" placeholder="Collection du musée, livre…">`;
  const heading=box.querySelector('h4');box.insertBefore(panel,heading);
  for(const m of w.medallions){
   const med=[...box.querySelectorAll('[data-med-id]')].find(el=>el.dataset.medId===m.id);
   if(med)med.insertAdjacentHTML('beforeend',`<div class="rc-credit-options"><label><input type="checkbox" data-rc-credit="${esc(m.id)}" ${m.publish_credit!==false?'checked':''}> Ajouter cette photographie aux crédits du site</label><label><input type="checkbox" data-rc-personal="${esc(m.id)}" ${m.personal?'checked':''}> Photographie personnelle</label><label>URL de la source</label><input data-rc-med-url="${esc(m.id)}" value="${esc(m.source||'')}"><label>Source — nom, si aucune URL</label><input data-rc-source="${esc(m.id)}" value="${esc(m.source_name||'')}"></div>`);
  }
 }
}
function rcObject(id){return data.works.flatMap(w=>[w,...w.medallions]).find(x=>x.id===id)}
$('works').addEventListener('change',e=>{
 const el=e.target;
 if(el.dataset.rcCredit){rcObject(el.dataset.rcCredit).publish_credit=el.checked}
 if(el.dataset.rcPersonal){const obj=rcObject(el.dataset.rcPersonal);obj.personal=el.checked;rcPersonal(obj);renderEditor();renderPreview()}
});
$('works').addEventListener('input',e=>{
 const el=e.target;
 if(el.dataset.rcSource)rcObject(el.dataset.rcSource).source_name=el.value;
 if(el.dataset.rcMedUrl)rcObject(el.dataset.rcMedUrl).source=el.value;
});
function rcMount(){
 const panel=document.createElement('details');panel.id='rc-publication';panel.open=true;
 panel.innerHTML=`<summary>7 · Publier sur GitHub</summary><div class="body"><p class="help">L’Atelier fait foi. Le site importé sert à préserver les autres contenus et à détecter ce qui est déjà publié.</p>
 <h3>Le site actuel</h3><label>Choisir le dossier du site</label><input id="rc-folder" type="file" webkitdirectory directory multiple><label>Ou choisir les pages et fichiers de publication séparément</label><input id="rc-files" type="file" accept=".html,.htm,.json,.xml,.css,.js" multiple><p class="help" id="rc-file-count">Aucun fichier du site chargé.</p>
 <h3>Les éléments à mettre à jour</h3><label><input type="checkbox" data-rc-option="credits"> Mettre à jour les crédits FR et EN</label><p class="help">Seules les photographies cochées dans Œuvres et Médaillons sont concernées. Décocher ne supprime aucun crédit publié.</p>
 <label>Cartouche dans Regards croisés — FR et EN</label><select data-rc-option="card"><option value="none">Ne rien modifier</option><option value="add">Ajouter ou actualiser le cartouche</option></select><label>Cartouche existant à rendre disponible, si nécessaire</label><select data-rc-option="card_target" id="rc-card-target"><option value="">Repérer le même lien / créer un nouveau cartouche</option></select><p class="help">Pour Halloween, choisissez le cartouche « Monstres, sorcières et autres créatures » après avoir chargé le site. Les autres thèmes restent conservés.</p>
 <label>Cartouche dans Nouveautés</label><select data-rc-option="news"><option value="none">Ne pas publier dans les nouveautés</option><option value="new">Nouvelle fiche</option><option value="updated">Fiche mise à jour</option></select><label>Date de publication</label><input type="date" data-rc-option="date"><div class="two"><div><label>Texte court FR (facultatif si sous-titre renseigné)</label><textarea rows="3" data-rc-option="description_fr" placeholder="Le sous-titre de la fiche est réutilisé par défaut."></textarea></div><div><label>Short text EN</label><textarea rows="3" data-rc-option="description_en" placeholder="The page subtitle is used by default."></textarea></div></div><p class="help">Le titre et le lien viennent de la fiche. Les anciennes annonces sont conservées dans assets/nouveautes.json.</p>
 <label><input type="checkbox" data-rc-option="sitemap"> Actualiser le sitemap s’il est fourni</label><button type="button" id="rc-check" class="subtle">Vérifier avant export</button><button type="button" id="rc-export" class="gold">Télécharger le ZIP des fichiers modifiés</button><div id="rc-status" role="status" aria-live="polite">Chargez le site et vérifiez la fiche avant publication.</div></div>`;
 q('aside.editor').append(panel);
 panel.addEventListener('input',e=>{const el=e.target;if(el.dataset.rcOption)rcOptions()[el.dataset.rcOption]=el.type==='checkbox'?el.checked:el.value});
 panel.addEventListener('change',e=>{const el=e.target;if(el.dataset.rcOption)rcOptions()[el.dataset.rcOption]=el.type==='checkbox'?el.checked:el.value});
 $('rc-folder').onchange=async e=>{rcSiteFiles=Array.from(e.target.files||[]);await rcRefreshSources()};
 $('rc-files').onchange=async e=>{rcLooseFiles=Array.from(e.target.files||[]);await rcRefreshSources()};
 $('rc-check').onclick=()=>rcRun(false);$('rc-export').onclick=()=>rcRun(true);
 $('export').onclick=()=>rcRun(true);
 $('validate').onclick=()=>rcRun(false);
 $('validate').hidden=true;
 // Keep the legacy status node available to old handlers, but centralize display.
 $('validation').hidden=true;
 rcSyncOptions();
}
function rcSyncOptions(){const p=rcOptions();qa('[data-rc-option]').forEach(el=>{const v=p[el.dataset.rcOption];if(el.type==='checkbox')el.checked=!!v;else el.value=v??''})}
const rcOriginalLoad=$('load').onchange;
$('load').onchange=async e=>{await rcOriginalLoad(e);rcSyncOptions();await rcRefreshSources()};
async function rcSources(alerts){
 const groups=new Map();
 async function add(file,folder){
  let raw=(folder?file.webkitRelativePath.split('/').slice(1).join('/'):file.name).replaceAll('\\','/');
  if(raw.split('/').some(v=>/^(?:\.git|node_modules|SAUVEGARDE-Regarder-Art(?:-|$)|ARCHIVE-Pages-Regarder-Art(?:-|$))/.test(v)))return;
  let path=raw;
  if(!folder){
   path=path.replace(/^(credits|regards-croises|nouveautes)\s*\(\d+\)(\.html)$/i,'$1$2').replace(/^sitemap\s*\(\d+\)(\.xml)$/i,'sitemap$1');
   if(/\.html?$/i.test(path)&&rcParse(await file.text()).documentElement.lang.toLowerCase().startsWith('en'))path='en/'+path;
   if(path==='nouveautes.json')path='assets/'+path;
  }
  if(!path||path.split('/').includes('..')){alerts.errors.push('Chemin importé incorrect : '+raw);return}
  if(!groups.has(path))groups.set(path,[]);groups.get(path).push({file,raw,exact:folder||path===raw||path==='en/'+raw||raw==='nouveautes.json'});
 }
 for(const f of rcSiteFiles)await add(f,!!f.webkitRelativePath);
 for(const f of rcLooseFiles)await add(f,false);
 const map=new Map();
 for(const [path,items]of groups){
  const exact=items.filter(x=>x.exact),candidates=exact.length?exact:items,chosen=candidates[0];
  let different=false;
  for(const other of candidates.slice(1))if(!rcSame(new Uint8Array(await chosen.file.arrayBuffer()),new Uint8Array(await other.file.arrayBuffer())))different=true;
  if(different)alerts.errors.push('Deux contenus différents pour '+path+' : '+candidates.map(x=>x.file.webkitRelativePath||x.raw).join(' ; '));
  else{map.set(path,chosen.file);if(items.length>1)alerts.warnings.push('Sélections regroupées pour '+path+' ; version au nom exact prioritaire.');if(!chosen.exact)alerts.warnings.push('Nom de téléchargement reconnu : '+chosen.raw+' → '+path)}
 }
 return map;
}
async function rcRefreshSources(){
 const alerts={errors:[],warnings:[]},sources=await rcSources(alerts);
 $('rc-file-count').textContent=rcSiteFiles.length+' fichier(s) du dossier et '+rcLooseFiles.length+' fichier(s) séparé(s). '+sources.size+' chemin(s) disponibles.';
 rcCardChoices=[];
 if(sources.has('regards-croises.html')){
  const doc=rcParse(await sources.get('regards-croises.html').text());
  rcCardChoices=[...doc.querySelectorAll('.ra-theme-card')].map((el,index)=>({index,title:el.querySelector('h3')?.textContent||'',label:el.querySelector('.ra-theme-meta > span')?.textContent||''}));
 }
 $('rc-card-target').innerHTML='<option value="">Repérer le même lien / créer un nouveau cartouche</option>'+rcCardChoices.map(c=>`<option value="${c.index}">${esc(c.label+' · '+c.title)}</option>`).join('');
 rcSyncOptions();
 $('rc-status').textContent=alerts.errors.length?alerts.errors.join('\n'):'Fichiers chargés. Cliquez sur Vérifier avant export.';
}
function rcImage(obj,where,alerts){
 if(!/^data:image\/(png|jpeg|webp|gif);base64,/i.test(obj.image||'')){alerts.errors.push(where+' : importez la photographie dans l’Atelier (PNG, JPEG, WebP ou GIF).');return null}
 try{const b=bytesFromDataURL(obj.image);if(!b.bytes.length)throw Error();return b}catch{alerts.errors.push(where+' : photographie illisible.');return null}
}
function rcCreditRows(paths,medImages){
 const rows=[];
 data.works.forEach(w=>{
  if(w.publish_credit!==false)rows.push({obj:w,work:w,path:paths.get(w.id),title_fr:w.title_fr,title_en:w.title_en});
  w.medallions.forEach(m=>{if(m.publish_credit!==false){if(m.reuse_work_image_v31===true){if(w.publish_credit===false&&!rows.some(r=>r.path===paths.get(w.id)))rows.push({obj:w,work:w,path:paths.get(w.id),title_fr:w.title_fr,title_en:w.title_en});}else rows.push({obj:m,work:w,path:medImages.get(m.id),title_fr:m.title_fr,title_en:m.title_en})}});
 });return rows;
}
function rcMergeCredits(source,en,rows,alerts){
 const doc=rcParse(source),main=doc.querySelector('main');if(!main)throw Error('Structure de crédits non reconnue (main absent).');
 const lang=en?'en':'fr',seen=new Set();
 for(const row of rows){
  const obj=row.obj,artist=t(row.work,'artist',lang),title=row['title_'+lang],key=row.path;
  if(seen.has(key))continue;seen.add(key);
  let section=[...main.querySelectorAll('section.credit-artiste')].find(s=>rcNorm(s.querySelector('h2')?.textContent)===rcNorm(artist));
  if(!section){section=doc.createElement('section');section.className='credit-artiste';section.id='rc-credit-'+slugify(artist)+'-'+crc32(rcEnc.encode(artist)).toString(16);section.innerHTML='<h2>'+esc(artist)+'</h2><ul></ul>';main.append(section);
   const index=doc.querySelector('nav.credits-index');if(index){const a=doc.createElement('a');a.href='#'+section.id;a.textContent=artist;index.append(a)}
  }
  const sourceURL=rcURL(obj.source)?new URL(obj.source).href:'';
  // Path or stable Atelier id is authoritative; a precise source file URL can
  // also identify an image already credited in a different section.
  const exactFileURL=sourceURL&&(/\/wiki\/File:|\.(?:jpe?g|png|webp)(?:[?#]|$)/i.test(sourceURL));
  const matches=[...main.querySelectorAll('li')].filter(li=>li.dataset.raImage===key||li.dataset.rcWork===obj.id||(exactFileURL&&[...li.querySelectorAll('a[href]')].some(a=>{try{return new URL(a.getAttribute('href')).href===sourceURL}catch{return false}})));
  if(matches.length>1){alerts.errors.push('Crédits : plusieurs entrées pour la photographie '+title+'. Aucun regroupement automatique incertain.');continue}
  if(!matches.length&&[...section.querySelectorAll('li')].some(li=>{
   const heading=rcNorm(li.querySelector('strong')?.textContent);
   return heading&&[rcNorm(title),rcNorm(artist+' '+title)].includes(heading);
  })){
   alerts.errors.push('Crédits : '+artist+' — '+title+' est déjà cité sans identification certaine de la photographie. Vérifiez le crédit existant ou décochez cette photographie ; aucune deuxième ligne ne sera ajoutée.');continue;
  }
  const li=matches[0]||doc.createElement('li');
  li.dataset.raImage=key;li.dataset.rcWork=obj.id;
  li.innerHTML=`<strong>${esc(artist+' — '+title)}</strong> · <code>${esc(key)}</code> — ${esc(en&&obj.personal?'Photograph by the author of Regarder l’Art — personal collection':rcCreditText(obj))} · ${esc(rcSourceText(obj))} · ${esc(obj.licence)}${sourceURL?` · <a href="${esc(sourceURL)}" rel="noopener noreferrer">Source ↗</a>`:''}`;
  if(!matches.length){let ul=section.querySelector('ul');if(!ul){ul=doc.createElement('ul');section.append(ul)}ul.append(li)}
 }
 return rcSerialize(doc);
}
function rcMergeCard(source,en,slug){
 const doc=rcParse(source),grid=doc.querySelector('.ra-themes-grid');if(!grid)throw Error('Grille Regards croisés non reconnue.');
 const cards=[...grid.querySelectorAll('.ra-theme-card')],l=en?'en':'fr',p=rcOptions();
 const linked=cards.filter(c=>[...c.querySelectorAll('a[href]')].some(a=>a.getAttribute('href')===slug+'.html'));
 if(linked.length>1)throw Error('Plusieurs cartouches pointent déjà vers cette fiche.');
 let card=linked[0];
 if(!card&&p.card_target!==''){
  const index=Number(p.card_target);card=cards[index];if(!card)throw Error('Cartouche sélectionné introuvable : rechargez le site.');
  if(card.querySelector('a[href]'))throw Error('Le cartouche sélectionné est déjà publié pour une autre fiche.');
  const expected=rcCardChoices[index]?.label;
  if(en&&rcNorm(expected)==='halloween'&&rcNorm(card.querySelector('.ra-theme-meta > span')?.textContent)!=='halloween')throw Error('Le cartouche Halloween anglais ne correspond pas au cartouche français.');
 }
 if(!card){card=doc.createElement('article');card.className='ra-theme-card';card.innerHTML='<div class="ra-theme-meta"><span>'+(en?'ART IN DIALOGUE':'REGARDS CROISÉS')+'</span></div><h3></h3><p></p>';grid.append(card)}
 card.dataset.rcSlug=slug;card.dataset.published=p.date;
 card.querySelector('.ra-theme-soon')?.remove();
 let h=card.querySelector('h3');if(!h){h=doc.createElement('h3');card.append(h)}h.innerHTML=`<a href="${esc(slug)}.html">${esc(t(data,'title',l))}</a>`;
 let description=card.querySelector('p');if(!description){description=doc.createElement('p');card.append(description)}description.textContent=rcDescription(l);
 const count=doc.querySelector('.ra-themes-count');if(count)count.textContent=grid.querySelectorAll('.ra-theme-card').length+(en?' THEMES':' THÈMES');
 const section=grid.closest('section');if(section){section.setAttribute('aria-label',en?'Themes to explore':'Thèmes à explorer');const heading=section.querySelector('.ra-themes-head h2');if(heading)heading.textContent=en?'Explore the themes':'Explorer les thèmes';const foot=section.querySelector('.ra-theme-foot');if(foot)foot.textContent=en?'Choose an available theme. More comparisons will be published gradually.':'Choisissez un thème disponible. Les autres comparaisons seront publiées progressivement.'}
 return rcSerialize(doc);
}
function rcMergeNews(source,slug){
 const rows=JSON.parse(source);if(!Array.isArray(rows))throw Error('Le fichier des nouveautés doit être un tableau JSON.');
 const p=rcOptions(),url=slug+'.html';
 const sameEvent=x=>x&&x.date===p.date&&[x.fr?.url,x.en?.url].some(u=>String(u||'').replace(/^\.?\/?en\//,'').replace(/^\.\//,'')===url);
 const old=rows.find(sameEvent)||{};
 const entry={...old,date:p.date,type:p.news,fr:{...(old.fr||{}),title:data.title_fr,description:rcDescription('fr'),url},en:{...(old.en||{}),title:data.title_en,description:rcDescription('en'),url}};
 return JSON.stringify([entry,...rows.filter(x=>!sameEvent(x))],null,2)+'\n';
}
function rcMergeSitemap(source,slug){
 const doc=new DOMParser().parseFromString(source,'application/xml');if(doc.querySelector('parsererror')||doc.documentElement.localName!=='urlset')throw Error('Sitemap XML non reconnu.');
 const root=doc.documentElement,ns=root.namespaceURI;
 for(const relative of [slug+'.html','en/'+slug+'.html']){
  const href='https://regarder-art.fr/'+relative;
  let entry=[...root.children].find(el=>[...el.children].some(x=>x.localName==='loc'&&x.textContent===href));
  if(!entry){entry=doc.createElementNS(ns,'url');const loc=doc.createElementNS(ns,'loc');loc.textContent=href;entry.append(loc);root.append(entry)}
  let last=[...entry.children].find(x=>x.localName==='lastmod');if(!last){last=doc.createElementNS(ns,'lastmod');entry.append(last)}last.textContent=rcOptions().date;
 }
 return new XMLSerializer().serializeToString(doc);
}
async function rcBuild(){
 const alerts=validate(),p=rcOptions(),sources=await rcSources(alerts),all=new Map(),paths=new Map(),medImages=new Map(),stories=[];
 const slug=slugify(data.slug||data.title_fr),add=(name,content)=>all.set(name,typeof content==='string'?rcEnc.encode(content):content);
 const ids=data.works.flatMap(w=>[w.id,...w.medallions.map(m=>m.id)]);
 if(ids.some(id=>!id)||new Set(ids).size!==ids.length)alerts.errors.push('Identifiants des œuvres ou médaillons absents ou en double dans le JSON.');
 if(!slug||/^(?:index|credits|regards-croises|nouveautes|artistes|parcours|lieux|ressources|contact|a-propos)$/.test(slug))alerts.errors.push('Identifiant URL vide ou réservé à une page du site.');
 if(!/^\d{4}-\d{2}-\d{2}$/.test(p.date)||isNaN(Date.parse(p.date+'T12:00:00Z'))||new Date(p.date+'T12:00:00Z').toISOString().slice(0,10)!==p.date)alerts.errors.push('Date de publication incorrecte.');
 if(p.news!=='none'||p.card!=='none')for(const l of ['fr','en'])if(!rcDescription(l).trim())alerts.errors.push('Cartouche : texte court '+l.toUpperCase()+' manquant (sous-titre ou texte de publication).');
 const dir='assets/images/regards-croises/'+slug+'/';
 data.works.forEach((w,i)=>{
  const b=rcImage(w,'Œuvre '+(i+1),alerts);if(b){const path=dir+'oeuvre-'+(i+1)+'.'+b.ext;add(path,b.bytes);paths.set(w.id,path)}
  w.medallions.forEach((m,j)=>{
   const b2=rcImage(m,'Œuvre '+(i+1)+', médaillon '+(j+1),alerts);if(!b2)return;
   if(!medTypes[m.type]){alerts.errors.push('Type de médaillon inconnu.');return}
   const reuse=m.reuse_work_image_v31===true&&paths.has(w.id),image=reuse?paths.get(w.id):dir+'recit-'+(i+1)+'-'+(j+1)+'.'+b2.ext,icon=dir+medTypes[m.type][2],base='recit-'+slug+'-'+(i+1)+'-'+(j+1)+'.html';
   if(!reuse)add(image,b2.bytes);add(icon,ICON_BYTES[m.type]);medImages.set(m.id,image);
   const st={id:m.id,icon,path:{fr:base,en:'en/'+base}};stories.push(st);
   const context={slug,storyFile:base,anchor:rcMedAnchor(m)};add(base,storyHTML(m,'fr',image,icon,false,context));add('en/'+base,storyHTML(m,'en','../'+image,'../'+icon,false,context));
  });
 });
 if(typeof rcAddBannerAsset==='function')rcAddBannerAsset(add,paths,dir,alerts);
 const rows=rcCreditRows(paths,medImages);
 if(p.credits)for(const row of rows){const obj=row.obj,missing=[];if(!rcCreditText(obj).trim())missing.push('photographe');if(!obj.licence?.trim())missing.push('licence');if(!rcSourceText(obj).trim())missing.push('source');if(missing.length)alerts.errors.push('Crédits : '+row.title_fr+' — '+missing.join(', ')+' manquant(s).');if(obj.source&&!rcURL(obj.source))alerts.errors.push('Crédits : URL incorrecte pour '+row.title_fr)}
 if(alerts.errors.length)return {alerts,entries:new Map(),sources,slug};
 for(const l of ['fr','en']){
  const path=(l==='en'?'en/':'')+slug+'.html';
  if(sources.has(path)){
   const old=rcParse(await sources.get(path).text());
   if(!old.querySelector('meta[name="rc-project"]')&&!rcNorm(old.querySelector('.hero > p')?.textContent).includes(l==='en'?'artindialogue':'regardscroises')){alerts.errors.push(path+' existe déjà et ne ressemble pas à une fiche Regards croisés.');continue}
  }
  const doc=rcParse(pageHTML(l,paths,stories,slug)),marker=doc.createElement('meta');marker.name='rc-project';marker.content=slug;doc.head.append(marker);
  if(l==='en'){
   doc.querySelector('.ra-brand')?.setAttribute('href','index.html');
   doc.querySelectorAll('.ra-links a').forEach(a=>{const href=a.getAttribute('href').replace(/^\.\.\//,'');a.setAttribute('href',href==='a-propos.html'?'../'+href:href)});
  }
  add(path,rcSerialize(doc));
 }
 for(const [path,content]of Object.entries(RC_VIEWER_ASSETS))if(!sources.has(path))add(path,content);
 async function merge(path,fn){
  if(!sources.has(path)){alerts.errors.push('Fichier actuel indispensable absent : '+path);return}
  try{add(path,fn(await sources.get(path).text()))}catch(e){alerts.errors.push(path+' : '+e.message)}
 }
 if(p.credits&&rows.length){
  await merge('credits.html',s=>rcMergeCredits(s,false,rows,alerts));
  if(sources.has('en/credits.html'))await merge('en/credits.html',s=>rcMergeCredits(s,true,rows,alerts));
  else if(sources.has('credits.html')){
   const doc=rcParse(await sources.get('credits.html').text());doc.documentElement.lang='en';doc.querySelectorAll('script').forEach(el=>el.remove());doc.body.innerHTML='<main class="wrap"><h1>Sources &amp; credits</h1><p><a href="../credits.html">Complete site credits in French →</a></p></main>';
   add('en/credits.html',rcMergeCredits(rcSerialize(doc),true,rows,alerts));alerts.warnings.push('en/credits.html sera créée pour ces œuvres, avec un lien vers les crédits complets en français.');
  }
 }
 if(p.card!=='none')for(const en of [false,true])await merge((en?'en/':'')+'regards-croises.html',s=>rcMergeCard(s,en,slug));
 if(p.news!=='none')await merge('assets/nouveautes.json',s=>rcMergeNews(s,slug));
 if(p.sitemap){if(sources.has('sitemap.xml'))await merge('sitemap.xml',s=>rcMergeSitemap(s,slug));else alerts.warnings.push('Sitemap non fourni : il ne sera pas modifié.')}
 const entries=new Map();
 for(const [path,bytes]of all){const previous=sources.get(path);if(!previous||!rcSame(bytes,new Uint8Array(await previous.arrayBuffer())))entries.set(path,bytes)}
 await rcCheckLinks(all,sources,alerts);
 return {alerts,entries,sources,slug};
}
async function rcCheckLinks(all,sources,alerts){
 const documents=new Map();
 async function docAt(path){if(!documents.has(path)){const s=all.has(path)?rcDec.decode(all.get(path)):sources.has(path)?await sources.get(path).text():null;documents.set(path,s===null?null:rcParse(s))}return documents.get(path)}
 const seen=new Set();
 for(const [path,bytes]of all){
  if(!path.endsWith('.html'))continue;
  const doc=await docAt(path);
  for(const el of doc.querySelectorAll('[href],[src]')){
   const raw=el.getAttribute('src')||el.getAttribute('href');if(!raw||/^(?:https?:|mailto:|tel:|data:|blob:|javascript:)/i.test(raw))continue;
   let u;try{u=new URL(raw,'https://atelier.invalid/'+path)}catch{alerts.errors.push('Lien incorrect : '+path+' → '+raw);continue}
   if(u.origin!=='https://atelier.invalid')continue;
   let dest;try{dest=decodeURIComponent(u.pathname.slice(1))}catch{alerts.errors.push('Lien mal encodé : '+path+' → '+raw);continue}
   const key=path+'→'+dest+u.hash;if(seen.has(key))continue;seen.add(key);
   let inherited=false;
   if(sources.has(path)){
    const original=rcParse(await sources.get(path).text());
    inherited=[...original.querySelectorAll('[href],[src]')].some(el=>(el.getAttribute('src')||el.getAttribute('href'))===raw);
   }
   if(!all.has(dest)&&!sources.has(dest)){
    (rcSiteFiles.length&&!inherited?alerts.errors:alerts.warnings).push((inherited?'Lien déjà introuvable dans le site fourni : ':'Fichier interne introuvable : ')+path+' → '+raw);continue;
   }
   if(u.hash&&dest.endsWith('.html')){const target=await docAt(dest);let anchor;try{anchor=decodeURIComponent(u.hash.slice(1))}catch{anchor=''}if(!target?.getElementById(anchor)&&![...(target?.querySelectorAll('a[name]')||[])].some(a=>a.getAttribute('name')===anchor))(inherited?alerts.warnings:alerts.errors).push((inherited?'Ancre déjà absente dans le site fourni : ':'Ancre absente : ')+path+' → '+raw)}
  }
 }
}
async function rcRun(exporting){
 if(rcBusy)return;rcBusy=true;
 const buttons=[$('export'),$('rc-check'),$('rc-export')];buttons.forEach(b=>b.disabled=true);$('rc-status').textContent='Vérification en cours…';
 try{
  const r=await rcBuild(),lines=[...r.alerts.errors.map(s=>'⛔ ERREUR : '+s),...r.alerts.warnings.map(s=>'⚠ AVERTISSEMENT : '+s)];
  if(r.alerts.errors.length){lines.push('Export bloqué. Corrigez les erreurs ci-dessus.');$('rc-publication').open=true;$('rc-publication').scrollIntoView({block:'start'})}
  else{
   lines.push('Contrôles terminés : '+r.entries.size+' fichier(s) ajouté(s) ou modifié(s).',...[...r.entries.keys()].map(p=>'• '+p));
   if(exporting&&r.entries.size){download('github-regard-croise-'+r.slug+'.zip',packZIP([...r.entries]));lines.push('ZIP téléchargé. Le JSON de travail se sauvegarde séparément avec Enregistrer JSON.')}
   else if(!r.entries.size)lines.push('Le site fourni contient déjà ces fichiers : aucun ZIP nécessaire.');
  }
  $('rc-status').textContent=lines.join('\n');return r;
 }catch(e){$('rc-status').textContent='⛔ ERREUR : '+e.message+'\nAucun export généré.';console.error(e)}
 finally{rcBusy=false;buttons.forEach(b=>b.disabled=false)}
}
rcMount();renderEditor();
