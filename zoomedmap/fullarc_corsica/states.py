# western Europe about 1768, built from modern provinces (Natural Earth 1:10m)
import json,os,pickle
from shapely.geometry import shape,Polygon as Pg,box as bx,Point
from shapely.ops import unary_union as uu
A={}
for x in json.load(open('/home/claude/s2/ne/ne_10m_admin_1_states_provinces.json'))['features']:
    p=x['properties'];a=p['adm0_a3']
    if a in('FRA','ITA','ESP','PRT','GBR','IRL','BEL','NLD','LUX','DEU','CHE','AUT','CZE','SVN','HRV','POL','DNK','MCO','SMR','LIE','IMN','AND'):A.setdefault(a,{}).setdefault(p['name'],[]).append((p.get('region') or '',shape(x['geometry']).buffer(0)))
W=bx(-12,35,26,60)
def g(a,names=None,reg=None,no=()):
    o=[s for n,L in A[a].items() for r,s in L if (names is None or n in names) and (reg is None or r in reg) and n not in no]
    assert o,(a,names,reg);return uu(o).intersection(W)
AM=g('FRA',['Alpes-Maritimes']);wv=Pg([(6.4,43.3),(7.205,43.3),(7.205,43.83),(7.0,43.86),(6.8,43.9),(6.4,43.96)]);PV=g('ITA',['Pavia']);sp=Pg([(8.3,44.5),(8.3,45.45),(8.78,45.42),(8.93,45.30),(9.02,45.20),(9.17,45.13),(9.4,45.11),(9.7,45.1),(9.7,44.5)]);AL=g('ITA',['Alessandria']);novi=AL.intersection(Pg([(8.66,44.50),(8.66,44.80),(8.83,44.81),(9.0,44.70),(9.05,44.4),(8.7,44.4)]))
VA=g('FRA',['Vaucluse']);COM=VA.intersection(Pg([(4.6,43.7),(4.6,44.35),(5.3,44.35),(5.38,44.05),(5.28,43.85),(5.05,43.72)])).difference(Point(4.80,44.14).buffer(.09))
S={}
S['CORSICA']=g('FRA',reg=['Corse'])
S['FRANCE']=uu([g('FRA',no=('Haute-Savoie','Savoie','Alpes-Maritimes','Corse-du-Sud','Haute-Corse')),AM.intersection(wv)]).difference(COM)
S['GENOA']=uu([g('ITA',reg=['Liguria']),novi])
S['SARDINIA']=uu([g('FRA',['Haute-Savoie','Savoie']),AM.difference(wv),g('ITA',reg=['Piemonte',"Valle d'Aosta",'Sardegna']),PV.intersection(sp)]).difference(novi)
S['MILAN']=uu([g('ITA',['Milano','Monza e Brianza','Lodi','Como','Lecco','Cremona','Varese','Mantova']),PV.difference(sp)])
S['VENICE']=uu([g('ITA',reg=['Veneto']),g('ITA',['Udine','Pordenone','Bergamo','Brescia']),g('HRV',['Istarska','Zadarska','Šibensko-Kninska','Splitsko-Dalmatinska'])])
S['PARMA']=g('ITA',['Parma','Piacenza']);S['MODENA']=g('ITA',['Modena','Reggio Emilia']);S['MASSA']=g('ITA',['Massa-Carrara']).intersection(bx(9.9,43.9,10.4,44.13));S['LUCCA']=g('ITA',['Lucca'])
S['TUSCANY']=g('ITA',reg=['Toscana'],no=('Lucca',)).difference(S['MASSA'])
S['PAPAL']=uu([g('ITA',['Bologna','Ferrara','Ravenna','Forlì-Cesena','Rimini']),g('ITA',reg=['Marche','Umbria','Lazio'])]);S['AVIGNON']=COM
S['NAPLES']=g('ITA',reg=['Abruzzo','Molise','Campania','Apulia','Basilicata','Calabria','Sicily'])
S['SWISS']=uu([g('CHE'),g('ITA',['Sondrio'])])
S['DUTCH']=g('NLD',no=('Limburg',))
S['AUSNL']=uu([g('BEL'),g('LUX')]);S['EMPIRE']=uu([g('DEU',no=()),g('AUT',no=('Burgenland',)),g('CZE'),g('SVN'),g('LIE'),g('NLD',['Limburg']),g('ITA',reg=['Trentino-Alto Adige']),g('ITA',['Gorizia','Trieste'])])
esp=g('ESP',no=('Baleares',));bal=g('ESP',['Baleares']) if 'Baleares' in A['ESP'] else None
S['SPAIN']=uu([esp]+([bal.difference(bx(3.7,39.7,4.5,40.2))] if bal else []))
S['BRITAIN']=uu([g('GBR'),g('IRL')]+([bal.intersection(bx(3.7,39.7,4.5,40.2))] if bal else []));S['PORTUGAL']=g('PRT')
o={}
for k,v in S.items():
    v=v.buffer(.012).buffer(-.012);o[k]=[list(p.exterior.coords) for p in (v.geoms if hasattr(v,'geoms') else [v]) if p.geom_type=='Polygon' and p.area>(.0008 if k in('CORSICA','GENOA','TUSCANY') else .004)];print(k,round(v.area,2),len(o[k]))
LAND=uu([shape(x['geometry']).buffer(0) for x in json.load(open('/home/claude/s2/ne/ne_10m_land.json'))['features']]).intersection(bx(-14,30,30,62))
pickle.dump((o,LAND,{k:v.simplify(.004) for k,v in S.items()}),open('states.pkl','wb'))
# distances
import math
kx=math.cos(math.radians(42.8));from shapely.affinity import scale;from shapely.ops import nearest_points
sc=lambda q:scale(q,kx,1,origin=(0,0));C=sc(max(S['CORSICA'].geoms,key=lambda q:q.area) if hasattr(S['CORSICA'],'geoms') else S['CORSICA'])
big=lambda q:sc(max(q.geoms,key=lambda z:z.area) if hasattr(q,'geoms') else q)
for n in('FRANCE','TUSCANY','GENOA','SARDINIA'):a,b=nearest_points(C,big(uu([S[n]])));print(n,round(a.distance(b)*111.2),'km',(round(a.x/kx,3),round(a.y,3)),(round(b.x/kx,3),round(b.y,3)))
a,b=nearest_points(C,sc(uu([S['FRANCE'],AM]).intersection(bx(3,43.2,8,48))));print('modern France',round(a.distance(b)*111.2),(b.x/kx,b.y))
