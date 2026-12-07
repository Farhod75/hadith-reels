import json,subprocess,re,os
os.chdir(r"C:\QA\Hadith verification AI app\hadith-reels")
FF=r'C:\ffmpeg\ffmpeg-master-latest-win64-gpl\bin\ffmpeg.exe'
T=json.load(open('out/hv-rajab-fake.json',encoding='utf-8'))
M={'en':["This is a fabricated","What is authentic","Check before"],'ru':["Это выдуманный","А достоверно","Проверяй"],'uz':["Бу тўқима","Саҳиҳи эса","Улашишдан"],'tj':["Ин ҳадиси сохта","Саҳеҳаш","Пеш аз"]}
L={'en':dict(k="Going around online:",tr="“Rajab is the month of Allah, Sha'ban is my month, and Ramadan is the month of my ummah.”",stamp="FABRICATED",dorarw="fabricated",authh="✓ Authentic",autht="The year has 12 months, four of them sacred: Dhul-Qa'dah, Dhul-Hijjah, Muharram and Rajab.",ref="Sahih al-Bukhari #3197",cta1="Check before you share"),
'ru':dict(k="Ходит в сети:",tr="«Раджаб — месяц Аллаха, Шаабан — мой месяц, а Рамадан — месяц моей уммы»",stamp="ВЫДУМАННЫЙ",dorarw="выдуманный",authh="✓ Достоверно",autht="В году 12 месяцев, четыре из них запретные: Зуль-Каада, Зуль-Хиджжа, Мухаррам и Раджаб.",ref="Сахих аль-Бухари №3197",cta1="Проверяй, прежде чем делиться"),
'uz':dict(k="Интернетда тарқалмоқда:",tr="«Ражаб — Аллоҳнинг ойи, Шаъбон — менинг ойим, Рамазон эса умматимнинг ойи»",stamp="ТЎҚИМА",dorarw="тўқима",authh="✓ Саҳиҳ",autht="Йил 12 ой, улардан тўрттаси ҳаром: Зул-қаъда, Зул-ҳижжа, Муҳаррам ва Ражаб.",ref="Саҳиҳ ал-Бухорий №3197",cta1="Улашишдан олдин текширинг"),
'tj':dict(k="Дар интернет паҳн шудааст:",tr="«Раҷаб моҳи Аллоҳ, Шаъбон моҳи ман ва Рамазон моҳи уммати ман аст»",stamp="СОХТА",dorarw="сохта",authh="✓ Саҳеҳ",autht="Сол 12 моҳ аст, ки чортояш ҳаром аст: Зулқаъда, Зулҳиҷҷа, Муҳаррам ва Раҷаб.",ref="Саҳеҳи Бухорӣ №3197",cta1="Пеш аз фиристодан санҷед")}
out={}
for l,t in T.items():
    mp3='out/work/adults/hv-rajab-fake/%s/adults-%s-hv-rajab-fake-story.mp3'%(l,l)
    e=subprocess.run([FF,'-i',mp3],capture_output=True,text=True).stderr
    h,m,s=re.search(r'Duration: (\d+):(\d+):([\d.]+)',e).groups(); D=int(h)*3600+int(m)*60+float(s)
    P=[round(t.index(x)/len(t)*D+0.4,2) for x in M[l]]
    out[l]={'L':L[l],'P':P,'D':round(D+0.4,2)}; print(l,round(D,1),P)
json.dump(out,open('out/hv-rajab-render.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
