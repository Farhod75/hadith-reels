const {chromium}=require('playwright'); const fs=require('fs'); const path=require('path'); const {execFileSync}=require('child_process');
const root='C:\\QA\\Hadith verification AI app\\hadith-reels';
const FF='C:\\ffmpeg\\ffmpeg-master-latest-win64-gpl\\bin\\ffmpeg.exe';
const cfg=JSON.parse(fs.readFileSync(path.join(root,'out','hv-rajab-render.json'),'utf8'));
const lang=process.argv[2]; const c=cfg[lang]; const FPS=24;
(async()=>{
  const html=fs.readFileSync(path.join(root,'out','hv-rajab-page.html'),'utf8')
    .replace('AMIRI_URL','file:///'+path.join(root,'out','fonts','amiri-arabic-400.ttf').replace(/\\/g,'/'))
    .replace('LOGO_URL','file:///'+'C:/QA/Hadith verification AI app/hadith-verifier/public/icon-512.png');
  const tmp=path.join(root,'out','hv-rajab-'+lang+'.html'); fs.writeFileSync(tmp,html);
  const b=await chromium.launch(); const p=await b.newPage({viewport:{width:1080,height:1920}});
  await p.addInitScript(([L,P])=>{window.L=L;window.P=P;},[c.L,c.P]);
  await p.goto('file:///'+tmp.replace(/\\/g,'/')); await p.waitForTimeout(800);
  const dir=path.join(root,'out','hvr-frames-'+lang); fs.rmSync(dir,{recursive:true,force:true}); fs.mkdirSync(dir);
  const N=Math.ceil((c.D+1.2)*FPS);
  for(let i=0;i<N;i++){ await p.evaluate(t=>window.render(t), i/FPS); await p.screenshot({path:path.join(dir,String(i).padStart(5,'0')+'.jpg'),type:'jpeg',quality:90}); }
  await b.close();
  const out=path.join(root,'out','work','adults','hv-rajab-fake',lang,'hv-rajab-fake-'+lang+'.mp4');
  const voice=path.join(root,'out','work','adults','hv-rajab-fake',lang,'adults-'+lang+'-hv-rajab-fake-story.mp3');
  const bed=path.join(root,'out','backgrounds','aswati-Gentle-Reflection.mp3');
  execFileSync(FF,['-v','error','-y','-framerate',String(FPS),'-i',path.join(dir,'%05d.jpg'),'-i',voice,'-stream_loop','-1','-i',bed,
   '-filter_complex','[1:a]adelay=400|400,volume=1.4,apad=pad_dur=2[v];[2:a]volume=0.10,afade=t=out:st='+(c.D+0.4)+':d=0.8[m];[v][m]amix=inputs=2:duration=first:dropout_transition=0,loudnorm=I=-24:TP=-2[a]',
   '-map','0:v','-map','[a]','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest',out]);
  console.log('done',lang,out);
})();
