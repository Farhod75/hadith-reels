// render.js <slug> <lang> - renders page.html frame by frame (window.render(t)) at 24 fps from out/<slug>-render.json
// (written by hv_short.py cfg), then mixes voice 1.4 + bed 0.10, loudnorm -24 LUFS. Called by hv_short.py render.
const {chromium}=require('playwright'); const fs=require('fs'); const path=require('path'); const {execFileSync}=require('child_process');
const root=path.resolve(__dirname,'..','..');
const FF='C:\\ffmpeg\\ffmpeg-master-latest-win64-gpl\\bin\\ffmpeg.exe';
const slug=process.argv[2], lang=process.argv[3]; const FPS=24;
const cfg=JSON.parse(fs.readFileSync(path.join(root,'out',slug+'-render.json'),'utf8')); const c=cfg.langs[lang];
(async()=>{
  const html=fs.readFileSync(path.join(__dirname,'page.html'),'utf8')
    .replace('AMIRI_URL','file:///'+path.join(root,'out','fonts','amiri-arabic-400.ttf').replace(/\\/g,'/'));
  const tmp=path.join(root,'out',slug+'-'+lang+'.html'); fs.writeFileSync(tmp,html);
  const b=await chromium.launch(); const p=await b.newPage({viewport:{width:1080,height:1920}});
  await p.addInitScript(([L,P,C])=>{window.L=L;window.P=P;window.C=C;},[c.L,c.P,{claim_ar:cfg.claim_ar,grade_ar:cfg.grade_ar}]);
  await p.goto('file:///'+tmp.replace(/\\/g,'/')); await p.waitForTimeout(800);
  const dir=path.join(root,'out',slug+'-frames-'+lang); fs.rmSync(dir,{recursive:true,force:true}); fs.mkdirSync(dir);
  const N=Math.ceil((c.D+1.2)*FPS);
  for(let i=0;i<N;i++){ await p.evaluate(t=>window.render(t), i/FPS); await p.screenshot({path:path.join(dir,String(i).padStart(5,'0')+'.jpg'),type:'jpeg',quality:90}); }
  await b.close();
  const wd=path.join(root,'out','work','adults',slug,lang);
  const out=path.join(wd,slug+'-'+lang+'.mp4');
  const voice=path.join(wd,'adults-'+lang+'-'+slug+'-story.mp3');
  const bed=path.join(root,'out','backgrounds',cfg.bed);
  execFileSync(FF,['-v','error','-y','-framerate',String(FPS),'-i',path.join(dir,'%05d.jpg'),'-i',voice,'-stream_loop','-1','-i',bed,
   '-filter_complex','[1:a]adelay=400|400,volume=1.4,apad=pad_dur=2[v];[2:a]volume=0.10,afade=t=out:st='+(c.D+0.4)+':d=0.8[m];[v][m]amix=inputs=2:duration=first:dropout_transition=0,loudnorm=I=-24:TP=-2[a]',
   '-map','0:v','-map','[a]','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest',out]);
  console.log('done',lang,out);
})();
