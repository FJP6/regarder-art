const {chromium}=require('playwright');
const fs=require('node:fs');const path=require('node:path');
const root=path.resolve(__dirname,'../..');const out=path.join(__dirname,'export');fs.mkdirSync(path.join(out,'en'),{recursive:true});
(async()=>{
 const server=require('node:http').createServer((req,res)=>{let p=path.join(root,decodeURIComponent(req.url.split('?')[0]));try{let mime=p.endsWith('.html')?'text/html':p.endsWith('.png')?'image/png':p.endsWith('.jpg')?'image/jpeg':'application/octet-stream';res.setHeader('Content-Type',mime);res.end(fs.readFileSync(p));}catch{res.statusCode=404;res.end();}});await new Promise(r=>server.listen(3000,'127.0.0.1',r));
 const browser=await chromium.launch({executablePath:'/usr/bin/chromium',headless:true,args:['--allow-file-access-from-files','--no-sandbox']});
 const page=await browser.newPage({viewport:{width:1440,height:1000}});
 const errors=[];page.on('pageerror',e=>errors.push(e.message));page.on('dialog',d=>d.accept());
 await page.goto('http://127.0.0.1:3000/atelier/atelier-artistes-charte-2027.html');
 await page.locator('#importJSON').setInputFiles(path.join(__dirname,'artiste-giorgione-FR-EN.json'));
 await page.waitForSelector('.site-preview');
 const report=await page.evaluate(async(root)=>{
  for(const w of d.library)previewImageUrls.set(w.image,'http://127.0.0.1:3000/'+w.image);
  previewImageUrls.set(d.artist.portrait,'http://127.0.0.1:3000/'+d.artist.portrait);
  render();
  const validation=[];validateRich209(e=>validation.push(e));
  return {version:d.version,artist:d.artist.name,sections:d.sections.length,medallions:d.medallions.length,translationsMissing:translationMissingCount(),richValidation:validation,headings:[...document.querySelectorAll('.site-preview h2')].map(e=>e.textContent),images:[...document.querySelectorAll('.site-preview img')].map(i=>({src:i.getAttribute('src'),alt:i.alt}))};
 },root);
 for(const lang of ['fr','en']){
  const files=await page.evaluate(lang=>{const f={};f[(lang==='en'?'en/':'')+'giorgione.html']=exportedPage(lang);for(const m of d.medallions)f[(lang==='en'?'en/':'')+storyFilename(m,false)]=storyPage(m,lang);return f;},lang);
  for(const [name,html]of Object.entries(files))fs.writeFileSync(path.join(out,name),html);
 }
 await page.screenshot({path:path.join(__dirname,'sources','atelier-import.png'),fullPage:false});
 // Read back the actual exported pages and exercise their controls at two widths.
 report.export=[];
 for(const lang of ['fr','en'])for(const width of [1440,390]){
  await page.setViewportSize({width,height:900});await page.goto('http://127.0.0.1:3000/livraisons/giorgione/export/'+(lang==='en'?'en/':'')+'giorgione.html');await page.waitForTimeout(300);
  await page.evaluate(async()=>{for(const i of document.images)if(i.getAttribute('src'))i.loading='eager';await Promise.all([...document.images].filter(i=>i.getAttribute('src')).map(i=>i.decode().catch(()=>{})));});
  const before=await page.evaluate(()=>({overflow:document.documentElement.scrollWidth>innerWidth,broken:[...document.images].filter(i=>i.getAttribute('src')&&(!i.complete||!i.naturalWidth)).map(i=>i.getAttribute('src')),steps:document.querySelectorAll('[data-trace-step]').length,medallions:document.querySelectorAll('.ra-reveal-link').length}));
  const btn=page.locator('[data-trace-step]').filter({hasText:lang==='fr'?'Le ciel':'The sky'}).first();
  if(await btn.count()){await btn.click();before.crop=await page.locator('.ra-step-frame').count();before.pressed=await btn.getAttribute('aria-pressed');before.geometry=await page.locator('.ra-step-frame').first().evaluate(f=>[f,...[f.parentElement,f.parentElement.parentElement]].map(e=>({tag:e.tagName,cls:e.className,w:e.getBoundingClientRect().width,h:e.getBoundingClientRect().height,display:getComputedStyle(e).display})));}
  const figure=btn.locator('xpath=ancestor::figure');
  if(await figure.count()){
   await figure.screenshot({path:path.join(__dirname,'sources',`tempete-ciel-${lang}-${width}.png`)});
   before.sixCrops=[];
   for(let n=0;n<6;n++){await figure.locator(`[data-trace-step="${n}"]`).click();before.sixCrops.push(await figure.locator('.ra-step-frame').evaluate(f=>f.clientWidth>0&&f.clientHeight>0));}
   await figure.locator('[data-trace-enlarge]').click();before.annotatedZoom=await page.locator('#ra-trace-zoom2026:visible').count();await page.keyboard.press('Escape');
   await figure.locator('[data-trace-step="-1"]').click();before.resetToFull=await figure.locator('.ra-step-frame').count()===0;
  }
  before.medallionPages=[];
  for(const href of await page.locator('.ra-reveal-link').evaluateAll(a=>a.map(a=>a.href))){const response=await page.request.get(href);before.medallionPages.push(response.status());}
  report.export.push({lang,width,...before});
  await page.screenshot({path:path.join(__dirname,'sources',`export-${lang}-${width}.png`),fullPage:false});
 }
 report.javascriptErrors=errors;fs.writeFileSync(path.join(__dirname,'verification-technique.json'),JSON.stringify(report,null,2));
 console.log(JSON.stringify({version:report.version,translationsMissing:report.translationsMissing,richValidation:report.richValidation,export:report.export,errors},null,2));await browser.close();server.close();
})().catch(e=>{console.error(e);process.exit(1)});
