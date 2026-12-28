/* Test d'intégration : option native, textes intacts, lecture et export FR/EN. */
const {chromium}=require('playwright');
const fs=require('node:fs');const path=require('node:path');const http=require('node:http');const assert=require('node:assert/strict');
const root=path.resolve(__dirname,'..');
const output=path.join(root,'livraisons/giorgione/concentree');fs.mkdirSync(output,{recursive:true});
const fixture=JSON.parse(fs.readFileSync(path.join(root,'livraisons/giorgione/artiste-giorgione-FR-EN.json')));
const original=JSON.stringify(fixture);
const port=3097,origin='http://127.0.0.1:'+port;
(async()=>{
 const server=http.createServer((req,res)=>{
  try{
   const p=path.join(root,decodeURIComponent(req.url.split('?')[0]));
   res.setHeader('Content-Type',p.endsWith('.html')?'text/html; charset=utf-8':p.endsWith('.png')?'image/png':p.endsWith('.jpg')?'image/jpeg':'application/octet-stream');
   res.end(fs.readFileSync(p));
  }catch{res.statusCode=404;res.end();}
 });
 await new Promise(resolve=>server.listen(port,'127.0.0.1',resolve));
 let browser;
 const report={checks:[],export:[],javascriptErrors:[]};
 try{
  browser=await chromium.launch({executablePath:'/usr/bin/chromium',headless:true,args:['--no-sandbox']});
  const page=await browser.newPage({viewport:{width:1440,height:1000}});
  page.on('pageerror',e=>report.javascriptErrors.push(e.message));page.on('dialog',d=>d.accept());
  await page.goto(origin+'/atelier/atelier-artistes-charte-2027.html');
  await page.locator('#importJSON').setInputFiles(path.join(root,'livraisons/giorgione/artiste-giorgione-FR-EN.json'));
  await page.waitForSelector('.site-preview');
  await page.evaluate(origin=>{
   for(const w of d.library)previewImageUrls.set(w.image,origin+'/'+w.image);
   previewImageUrls.set(d.artist.portrait,origin+'/'+d.artist.portrait);
   for(const m of d.medallions)if(m.icon)previewImageUrls.set(m.icon,origin+'/'+m.icon);
   render();
  },origin);
  // Aucune présentation n'est repliée sans choix explicite de la nouvelle option.
  assert.equal(await page.locator('.ra-concentrated-observation').count(),0);
  await page.locator('[data-tab="sections"]').click();
  for(let i=1;i<=6;i++){
   assert.equal(await page.locator(`[data-path="sections.${i}.look"]`).count(),1);
   assert.equal(await page.locator(`select[data-path="sections.${i}.layout"] option[value="concentrated"]`).textContent(),'Disposition concentrée · rubriques à déplier');
  }
  await page.locator('select[data-path="sections.1.layout"]').selectOption('concentrated');
  await page.locator('[data-tab="apercu"]').click();
  const selected=await page.evaluate(()=>JSON.parse(JSON.stringify(d)));
  const expected=JSON.parse(original);expected.sections[1].layout='concentrated';
  // La migration native peut ajouter des valeurs par défaut ; le changement de
  // disposition ne doit ni raccourcir ni réécrire les textes ou les annotations.
  for(let i=1;i<=6;i++){
   assert.equal(selected.sections[i].type,'oeuvre');
   for(const key of ['look','lookEN','understand','understandEN','guidedSteps'])assert.deepEqual(selected.sections[i][key],expected.sections[i][key]);
  }
  assert.equal(selected.sections[1].layout,'concentrated');
  assert.equal(selected.sections[2].layout,fixture.sections[2].layout);
  const notes=page.locator('#section-1 .site-notes');
  assert.equal(await notes.locator('.ra-concentrated-observation').count(),4);
  assert.equal(await notes.locator('details[open]').count(),0);
  assert.ok(await notes.getByText('Une Vierge à l’Enfant domine',{exact:false}).isVisible());
  assert.ok(await notes.locator('.understand').isVisible());
  const first=notes.locator('details').nth(0),second=notes.locator('details').nth(1);
  await first.locator('summary').focus();await page.keyboard.press('Enter');
  await page.waitForFunction(()=>document.querySelector('#section-1 details').open);
  assert.ok(await first.locator('.ra-concentrated-body').isVisible());
  await second.locator('summary').click();
  await page.waitForFunction(()=>!document.querySelector('#section-1 details').open);
  assert.ok(await notes.locator('.understand').isVisible());
  report.checks.push('Option par œuvre, choix conservés pour les autres œuvres, textes FR/EN et repères intacts, clavier et une seule rubrique ouverte, À comprendre visible.');
  // Sans intertitre : un texte court reste visible même dans la nouvelle disposition.
  await page.evaluate(()=>{d.sections[2].layout='concentrated';d.sections[2].look='Un texte court sans intertitre.';render();});
  assert.equal(await page.locator('#section-2 details.ra-concentrated-observation').count(),0);
  assert.ok(await page.getByText('Un texte court sans intertitre.',{exact:true}).isVisible());
  await page.evaluate(s=>{d.sections[2]=s;render();save();},selected.sections[2]);
  report.checks.push('Texte sans intertitre conservé intégralement visible.');
  // Sauvegarde/rechargement : le JSON conserve bien le choix natif.
  await page.reload();await page.waitForSelector('[data-tab="apercu"]');
  assert.equal(await page.evaluate(()=>d.sections[1].layout),'concentrated');
  await page.locator('[data-tab="apercu"]').click();
  await page.evaluate(origin=>{for(const w of d.library)previewImageUrls.set(w.image,origin+'/'+w.image);previewImageUrls.set(d.artist.portrait,origin+'/'+d.artist.portrait);for(const m of d.medallions)if(m.icon)previewImageUrls.set(m.icon,origin+'/'+m.icon);render();},origin);
  // Le choix est réversible : l'ancien rendu redevient entièrement déplié.
  await page.evaluate(()=>{d.sections[1].layout='masaccio-two-columns';render();});
  assert.equal(await page.locator('#section-1 details.ra-concentrated-observation').count(),0);
  assert.ok(await page.locator('#section-1').getByText('Suivez l’axe vertical',{exact:false}).isVisible());
  await page.evaluate(()=>{d.sections[1].layout='concentrated';d.sections[3].layout='concentrated';save();render();});
  report.checks.push('Sauvegarde/rechargement et retour à la disposition habituelle vérifiés.');
  const files=await page.evaluate(()=>({fr:exportedPage('fr'),en:exportedPage('en'),json:JSON.stringify(d,null,2)}));
  for(const lang of ['fr','en'])fs.writeFileSync(path.join(output,lang+'.html'),files[lang]);
  fs.writeFileSync(path.join(output,'exemple-giorgione-disposition-concentree.json'),files.json+'\n');
  // Les sorties sont servies à la racine pour conserver les chemins images et en/.
  await page.route('**/concentree-fr.html',r=>r.fulfill({contentType:'text/html',body:files.fr}));
  await page.route('**/en/concentree-en.html',r=>r.fulfill({contentType:'text/html',body:files.en}));
  for(const lang of ['fr','en'])for(const width of [1440,390]){
   await page.setViewportSize({width,height:900});await page.goto(origin+(lang==='en'?'/en':'')+'/concentree-'+lang+'.html');
   await page.evaluate(async()=>{for(const img of document.images)if(img.getAttribute('src'))img.loading='eager';await Promise.all([...document.images].filter(img=>img.getAttribute('src')).map(img=>img.decode().catch(()=>{})));});
   const layout=page.locator('#section-1 .site-art');
   const details=layout.locator('details.ra-concentrated-observation');
   assert.equal(await details.count(),4);
   const titles=await details.locator('summary').allTextContents();
   assert.equal(titles[0].trim(),lang==='fr'?'Un trône inhabituel':'An unusual throne');
   await details.nth(0).locator('summary').focus();await page.keyboard.press('Enter');
   await page.waitForFunction(()=>document.querySelector('#section-1 details').open);
   await details.nth(1).locator('summary').click();
   await page.waitForFunction(()=>!document.querySelector('#section-1 details').open);
   assert.ok(await layout.locator('.understand').isVisible());
   const geometry=await layout.evaluate(el=>({figurePosition:getComputedStyle(el.querySelector('figure')).position,figure:el.querySelector('figure').getBoundingClientRect().toJSON(),notes:el.querySelector('.site-notes').getBoundingClientRect().toJSON()}));
   assert.equal(geometry.figurePosition,width>760?'sticky':'static');
   if(width===390)assert.ok(geometry.notes.top>=geometry.figure.bottom-1);
   const status=await page.evaluate(()=>({overflow:document.documentElement.scrollWidth>innerWidth,broken:[...document.images].filter(i=>i.getAttribute('src')&&(!i.complete||!i.naturalWidth)).map(i=>i.getAttribute('src'))}));
   assert.equal(status.overflow,false);assert.deepEqual(status.broken,[]);
   const sky=page.locator('#section-3 [data-trace-step="0"]');await sky.click();
   assert.ok(await page.locator('#section-3 .ra-step-frame').evaluate(f=>f.clientWidth>0&&f.clientHeight>0));
   await page.locator('#section-3 [data-trace-step="-1"]').click();
   await layout.scrollIntoViewIfNeeded();
   await page.screenshot({path:path.join(output,`apercu-${lang}-${width}.png`),fullPage:false});
   report.export.push({lang,width,rubrics:titles.length,understandingVisible:true,nativeArtwork:true,focusedCropVisible:true,...status});
  }
  assert.deepEqual(report.javascriptErrors,[]);
  fs.writeFileSync(path.join(output,'verification.json'),JSON.stringify(report,null,2)+'\n');
  console.log(JSON.stringify(report,null,2));
 }finally{if(browser)await browser.close();await new Promise(r=>server.close(r));}
})().catch(e=>{console.error(e);process.exit(1)});
