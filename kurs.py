# 2-video (KURS): video.py ning yordamchi funksiyalari, yangi sahnalar
src=open('video.py',encoding='utf-8').read()
new='''def s1(im,t):
    txt(im,t,0,300,'Nechta o‘quvchini',66); txt(im,t,.3,400,'yo‘qotdingiz?',80,(255,214,40))
    for i,m in enumerate(['Ali, ingliz tili, ???','Qo‘ng‘iroq qilinmadi','Raqam yo‘qoldi']):
        bubble(im,t,.7+i*.4,360,600+i*110,m,(45,60,90))
def s2(im,t):
    txt(im,t,0,450,'Unutilgan qo‘ng‘iroq',54); txt(im,t,.5,600,'=',90,cyan); txt(im,t,.9,750,'yo‘qotilgan o‘quvchi',52,(255,214,40))
def s3(im,t):
    txt(im,t,0,200,'Telegram bot',64,cyan); txt(im,t,.2,290,'namuna',30,(120,220,150))
    for i,(x,m,c) in enumerate([(290,'Kursni tanlang',(40,48,66)),(470,'Ingliz tili',(40,100,170)),(290,'Vaqtni tanlang',(40,48,66)),(500,'18:00',(40,100,170)),(290,'Raqamingiz?',(40,48,66))]):
        bubble(im,t,.4+i*.6,x,450+i*120,m,c)
def s4(im,t):
    txt(im,t,0,220,'Hamma ariza',64,ink); txt(im,t,.2,310,'bir joyda',64,ink)
    for i,m in enumerate(['Ali: ingliz tili, 18:00','Madina: matematika, 15:00','Sardor: IT, 10:00']):
        bubble(im,t,.6+i*.4,360,520+i*130,m,'white',ink,32)
    txt(im,t,1.8,1000,'namuna',30,ink)
def s5(im,t):
    txt(im,t,0,230,'Markazingizga',62); txt(im,t,.25,320,'shunday tizim?',56,cyan)
    put(im,t,.5,lambda d:robot(d,360,570,int(140+8*np.sin(t*5))))
    txt(im,t,.9,850,'Direktga',92,cyan); txt(im,t,1.2,965,'«KURS» deb yozing',54,(255,214,40))
    txt(im,t,1.6,1110,'@botusta.uzb',36)
'''
exec(src[:src.index('def s1')]+new+src[src.index('mins='):])
