# the satellite layers of the German Shorts, wide to close; L(z) gives only what is sharp enough to matter
from engine import Lay,KIT
import functools
D=dict(dach8=(8,5,55.3),don10=(10,7.6,48.9),don11=(11,8.3,48.3),don13=(13,8.6,48.05),wie10=(10,15.1,49.1),wie12=(12,16.1,48.5),wie14=(14,16.32,48.31),rhe10=(10,7.0,50.0),rhe12=(12,8.1,49.5),rhe14=(14,8.31,49.27),ham10=(10,8.8,54.2),ham12=(12,9.65,53.73),ham14=(14,9.84,53.6),rie10=(10,9.3,49.6),rie12=(12,10.25,49.1),rie14=(14,10.4,48.91))
@functools.lru_cache(None)
def one(n,fe=90):z,w,no=D[n];return Lay(KIT+f'maps/{n}.jpg',w,no,256*2**z/360,fe)
def L(z,names=None):return [one(n) for n in D if (names is None or n[:3] in names or n=='dach8') and 256*2**D[n][0]/360<z*(4.6 if n!="dach8" else 9)]
