import json,urllib.request,os
os.chdir(r"C:\QA\Hadith verification AI app\hadith-reels")
T={
'en':"Going around online: “Rajab is the month of Allah, Sha'ban is my month, and Ramadan is the month of my ummah.” This is a fabricated hadith — the Prophet, peace be upon him, never said it. What is authentic: the year has twelve months, four of them sacred — Dhul-Qa'dah, Dhul-Hijjah, Muharram and Rajab. Sahih al-Bukhari. Check before you share — on Hadith Verifier.",
'ru':"Ходит в сети: «Раджаб — месяц Аллаха, Шаабан — мой месяц, а Рамадан — месяц моей уммы». Это выдуманный хадис — Пророк, мир ему и благословение Аллаха, этого не говорил. А достоверно вот что: в году двенадцать месяцев, четыре из них запретные — Зуль-Каада, Зуль-Хиджжа, Мухаррам и Раджаб. Сахих аль-Бухари. Проверяй, прежде чем делиться, — на Hadith Verifier.",
'uz':"Интернетда тарқалмоқда: «Ражаб — Аллоҳнинг ойи, Шаъбон — менинг ойим, Рамазон эса умматимнинг ойи». Бу тўқима ҳадис — Пайғамбар соллаллоҳу алайҳи ва саллам буни айтмаганлар. Саҳиҳи эса шу: йил ўн икки ой, улардан тўрттаси ҳаром — Зул-қаъда, Зул-ҳижжа, Муҳаррам ва Ражаб. Саҳиҳ ал-Бухорий. Улашишдан олдин текширинг — Hadith Verifier'да.",
'tj':"Дар интернет паҳн шудааст: «Раҷаб моҳи Аллоҳ, Шаъбон моҳи ман ва Рамазон моҳи уммати ман аст». Ин ҳадиси сохта аст — Паёмбар саллаллоҳу алайҳи ва саллам инро нагуфтаанд. Саҳеҳаш ин аст: сол дувоздаҳ моҳ аст, ки чортояш ҳаром аст — Зулқаъда, Зулҳиҷҷа, Муҳаррам ва Раҷаб. Саҳеҳи Бухорӣ. Пеш аз фиристодан санҷед — дар Hadith Verifier."}
json.dump(T,open('out/hv-rajab-fake.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
for l,t in T.items():
    req=urllib.request.Request('http://localhost:3002/api/tts',data=json.dumps({'text':t,'lang':l,'style':'adults','slug':'hv-rajab-fake','section':'story'}).encode(),headers={'Content-Type':'application/json'})
    r=urllib.request.urlopen(req,timeout=300); a=r.read(); print(l,r.getcode(),len(a))
