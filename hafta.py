# 7 ta video: video.py yordamchi funksiyalari, har soha uchun yangi sahnalar
import os
# nom | 5 ta gap | sarlavha | 3 muammo | xulosa | 4 chat | 3 foyda | kalit so'z
V=[
('dokon',["Do'koningizga narx so'rab yozishyaptimi?","Javob kechiksa, xaridor ketib qoladi.","Bot narxni aytadi va buyurtma oladi.","Siz esa tayyor buyurtmani ko'rasiz.","Direktga do'kon deb yozing!"],['Do‘kon egasimisiz?','Narxi qancha?'],['Narxi?','Bormi?','Yetkazasizmi?'],['Kech javob','yo‘qotilgan xaridor'],['Katalog','Krossovka','O‘lcham?','42'],['Katalog botda','Buyurtma bir joyda','24/7 javob'],'DOKON'),
('kafe',["Kafeda telefon tinmay jiringlayaptimi?","Band liniya bu yo'qotilgan buyurtma.","Mijoz botda taom tanlaydi va manzil yozadi.","Oshxonaga tayyor buyurtma keladi.","Direktga kafe deb yozing!"],['Kafe egasimisiz?','Telefon band!'],['Band...','Kutib turing','Manzil qayer?'],['Band liniya','yo‘qotilgan buyurtma'],['Menyu','2 ta lavash','Manzil?','Chilonzor 5'],['Menyu botda','Manzil aniq','Xato kamayadi'],'KAFE'),
('bogcha',["Bog'chada ota-onalar bir xil savol beryaptimi?","Tarbiyachi telefonga chalg'ib qoladi.","Bot menyu va kun tartibini aytadi.","E'lon hamma ota-onaga birdan boradi.","Direktga bog'cha deb yozing!"],['Bog‘cha uchun','Savol ko‘pmi?'],['Ovqat nima?','To‘lov qachon?','Ertaga ishlaysizmi?'],['Ko‘p qo‘ng‘iroq','kam e’tibor'],['Bugungi menyu?','Sho‘rva, bo‘tqa','To‘lov sanasi?','Har oyning 5-kuni'],['Menyu botda','E’lon birdan','To‘lov eslatmasi'],'BOGCHA'),
('maktab',["Maktabda e'lon hammaga yetib boryaptimi?","Guruhdagi xabar tez yo'qolib ketadi.","Bot dars jadvalini va e'lonni yuboradi.","Ota-ona kerakli javobni o'zi topadi.","Direktga maktab deb yozing!"],['Maktab uchun','E’lon yo‘qoldimi?'],['Jadval qani?','Majlis qachon?','Ko‘rmabman'],['Guruhda xabar','ko‘milib ketadi'],['Dars jadvali','5-B: matematika','Majlis?','Juma, 17:00'],['Jadval botda','E’lon hammaga','Savolga javob'],'MAKTAB'),
('kollej',["Qabul paytida savollar ko'payib ketyaptimi?","Javobsiz abituriyent boshqa joyni tanlaydi.","Bot yo'nalishlarni tushuntiradi va ariza oladi.","Arizalar bitta ro'yxatga tushadi.","Direktga kollej deb yozing!"],['Kollej uchun','Qabul boshlandimi?'],['Yo‘nalishlar?','Hujjatlar?','Qachongacha?'],['Javob yo‘q','ariza yo‘q'],['Yo‘nalishlar','Dasturlash','Telefoningiz?','Qabul qilindi'],['Arizalar ro‘yxati','Savolga javob','24/7 qabul'],'KOLLEJ'),
('sayt',["Mijoz sizni internetdan qidirsa, nima topadi?","Ma'lumot bo'lmasa, ishonch ham kamayadi.","Sayt xizmat va manzilingizni ko'rsatadi.","Ariza to'g'ridan to'g'ri sizga keladi.","Direktga sayt deb yozing!"],['Biznesingiz','internetda bormi?'],['Manzil qayer?','Narxlar?','Ishonchlimi?'],['Ma’lumot yo‘q','ishonch kam'],['Xizmatlar','Narxlar','Manzil','Ariza yuborildi'],['Professional sayt','Telefonga mos','Ariza tugmasi'],'SAYT'),
('tolov',["O'quv markazida to'lovni eslatish qiyinmi?","Unutilgan to'lov hisobni chalkashtiradi.","Bot to'lov sanasini o'zi eslatadi.","Administrator kim to'laganini ko'radi.","Direktga to'lov deb yozing!"],['O‘quv markazi','To‘lov unutildimi?'],['Kim to‘ladi?','Qarz qancha?','Daftar qani?'],['Daftarda hisob','chalkashlik'],['To‘lov eslatmasi','Ertaga to‘layman','Sana: 5-kun','Belgilandi'],['Avto eslatma','Ro‘yxat tayyor','Daftarsiz hisob'],'TOLOV'),
]
CODE='''def T(im,t,s,y,x,n,col='white'):
    while font(n).getlength(x)>660: n-=2
    txt(im,t,s,y,x,n,col)
def s1(im,t):
    T(im,t,0,300,D[2][0],64); T(im,t,.2,400,D[2][1],70,(255,214,40))
    for i,m in enumerate(D[3]): bubble(im,t,.6+i*.4,360,600+i*110,m,(45,60,90))
def s2(im,t):
    T(im,t,0,450,D[4][0],56); T(im,t,.4,600,'=',90,cyan); T(im,t,.7,750,D[4][1],56,(255,214,40))
def s3(im,t):
    T(im,t,0,220,'Telegram yechim',56,cyan); T(im,t,.2,300,'namuna',30,(120,220,150))
    for i,m in enumerate(D[5]): bubble(im,t,.4+i*.6,470 if i%2 else 260,460+i*130,m,(40,100,170) if i%2 else (40,48,66))
def s4(im,t):
    T(im,t,0,250,'Sizga nima beradi?',56,ink)
    for i,m in enumerate(D[6]): bubble(im,t,.4+i*.5,360,480+i*150,m,'white',ink,36)
def s5(im,t):
    T(im,t,0,260,'Sizga ham kerakmi?',60)
    put(im,t,.3,lambda d:robot(d,360,560,int(140+8*np.sin(t*5))))
    T(im,t,.6,850,'Direktga',92,cyan); T(im,t,.9,965,'«'+D[7]+'» deb yozing',54,(255,214,40))
    T(im,t,1.2,1110,'@botusta.uzb',36)
'''
def run(say):
    os.makedirs('videolar',exist_ok=True)
    src=open('video.py',encoding='utf-8').read()
    for D in V:
        for i,g in enumerate(D[1],1): say(f'ovoz{i}.wav',g)
        s=src[:src.index('def s1')]+CODE+src[src.index('mins='):]
        exec(s.replace("'video.mp4'",f"'videolar/{D[0]}.mp4'"),{'D':D})
