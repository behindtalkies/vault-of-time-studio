import cv2,numpy as np,json
A=dict(Oslo=(687,104,10.75,59.91),Stockholm=(782,124,18.07,59.33),Helsinki=(863,89,24.94,60.17),Tallinn=(866,113,24.75,59.44),Leningrad=(933,86,30.32,59.94),Riga=(865,174,24.11,56.95),Moscow=(1052,163,37.62,55.75),Voronezh=(1109,258,39.2,51.67),Kharkov=(1078,311,36.23,49.99),London=(505,293,-.12,51.5),Copenhagen=(703,211,12.57,55.68),Berlin=(715,293,13.4,52.52),Warsaw=(831,297,21.01,52.23),Cologne=(609,325,6.96,50.94),Brussels=(571,321,4.35,50.85),Hague=(575,292,4.3,52.08),Paris=(532,368,2.35,48.86),Cherbourg=(471,336,-1.62,49.64),Munich=(682,403,11.58,48.14),Vienna=(764,402,16.37,48.21),Bern=(611,428,7.45,46.95),Budapest=(809,419,19.05,47.5),Milan=(636,467,9.19,45.46),Trieste=(718,467,13.77,45.65),Bordeaux=(464,458,-.58,44.84),Marseille=(564,514,5.37,43.3),Rome=(693,559,12.5,41.9),Belgrade=(837,484,20.46,44.8),Bucharest=(939,481,26.1,44.43),Sofia=(894,531,23.32,42.7),Istanbul=(1000,556,28.98,41.01),Ankara=(1082,567,32.86,39.93),Sevastopol=(1067,451,33.52,44.6),Odessa=(1006,414,30.72,46.48),Lwow=(883,353,24.03,49.84),Rostov=(1153,360,39.7,47.23),Athens=(915,646,23.73,37.98),Palermo=(708,657,13.36,38.12),Edinburgh=(488,174,-3.19,55.95))
B=dict(Berlin=(850,281,13.4,52.52),Hamburg=(754,228,9.99,53.55),Bremen=(727,250,8.8,53.08),Munster=(687,297,7.63,51.96),Kassel=(731,326,9.48,51.31),Leipzig=(816,334,12.37,51.34),Dresden=(853,351,13.74,51.05),Stettin=(880,237,14.55,53.43),Danzig=(990,197,18.65,54.35),Konigsberg=(1036,178,20.5,54.71),Warsaw=(1058,285,21.01,52.23),Posen=(948,286,16.93,52.41),Lodz=(1016,308,19.46,51.76),Breslau=(948,346,17.03,51.11),Krakow=(1034,386,19.94,50.06),Prague=(880,393,14.44,50.08),Pilsen=(849,406,13.38,49.75),Brunn=(941,430,16.61,49.2),Vienna=(938,476,16.37,48.21),Linz=(868,475,14.29,48.3),Graz=(908,527,15.44,47.07),Zagreb=(925,590,15.98,45.81),Budapest=(1020,505,19.05,47.5),Munich=(792,478,11.58,48.14),Nurnberg=(776,416,11.08,49.45),Stuttgart=(724,444,9.18,48.78),Mainz=(698,391,8.27,50.0),Cologne=(661,342,6.96,50.94),Aachen=(644,346,6.08,50.78),Strasbourg=(676,454,7.75,48.58),Paris=(522,418,2.35,48.86),Reims=(570,393,4.03,49.25),London=(475,285,-.12,51.5),Norwich=(524,242,1.3,52.63),Copenhagen=(830,136,12.57,55.68),Hague=(600,281,4.3,52.08),Brussels=(594,333,4.35,50.85),Dunkirk=(539,321,2.38,51.03),Bern=(664,523,7.45,46.95),Milan=(711,594,9.19,45.46),Verona=(775,597,10.99,45.44),Bologna=(778,641,11.34,44.49),Genoa=(699,638,8.93,44.41),Turin=(662,605,7.69,45.07),Marseille=(581,676,5.37,43.3),Lyon=(578,568,4.84,45.76),Dijon=(595,499,5.04,47.32),Sarajevo=(1007,663,18.41,43.86),Belgrade=(1070,622,20.46,44.8),Riga=(1116,66,24.11,56.95),Kaunas=(1119,157,23.9,54.9),Grodno=(1122,212,23.83,53.68),Toulouse=(457,649,1.44,43.6))
def snap(g,x,y):
    r=3;t=np.full((11,11),255,np.uint8);cv2.circle(t,(5,5),r,0,1);p=g[y-10:y+11,x-10:x+11]
    m=cv2.matchTemplate(p,t,cv2.TM_CCOEFF_NORMED);_,v,_,l=cv2.minMaxLoc(m);return (x-10+l[0]+5,y-10+l[1]+5,v)
def basis(lo,la,d=3):
    u=(np.asarray(lo,float)-15)/20;v=(np.asarray(la,float)-50)/10
    return np.stack([u**i*v**j for i in range(d+1) for j in range(d+1-i)],-1)
def fit(img,C,d=3):
    g=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY);P=[];L=[];N=[]
    for n,(x,y,lo,la) in C.items():
        sx,sy,v=snap(g,x,y)
        if v<.35:sx,sy=x,y
        P.append((sx,sy));L.append((lo,la));N.append(n)
    P=np.array(P,float);L=np.array(L);k=np.ones(len(P),bool)
    for _ in range(5):
        M,*_r=np.linalg.lstsq(basis(L[k,0],L[k,1],d),P[k],rcond=None);e=np.hypot(*(basis(L[:,0],L[:,1],d)@M-P).T);k=e<max(3,2.5*np.median(e))
    print('fit',k.sum(),'of',len(k),'median err px %.2f max %.2f'%(np.median(e[k]),e[k].max()),'dropped',[(n,round(q,1)) for n,q,z in zip(N,e,k) if not z]);return M
if __name__=='__main__':
    a=cv2.imread('440715.jpg');b=cv2.imread('441215.jpg');MA=fit(a,A);MB=fit(b,B);np.savez('geo.npz',A=MA,B=MB)
