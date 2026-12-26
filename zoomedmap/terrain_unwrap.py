import numpy as np,cv2
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components,maximum_flow,minimum_spanning_tree,breadth_first_order
def solve(Z):                                       # patches between 256 m jumps are shifted until they fit their neighbours
    h,w=Z.shape;id_=np.arange(h*w).reshape(h,w);a=np.r_[id_[:,:-1].ravel(),id_[:-1].ravel()];b=np.r_[id_[:,1:].ravel(),id_[1:].ravel()];z=Z.ravel();d=z[a]-z[b];ok=np.abs(d)<128
    n,l=connected_components(coo_matrix((np.ones(ok.sum()),(a[ok],b[ok])),shape=(h*w,h*w)),directed=False);la,lb,k=l[a[~ok]],l[b[~ok]],np.round(d[~ok]/256).astype(int);m=la!=lb;la,lb,k=la[m],lb[m],k[m];sw=la>lb;la,lb,k=np.where(sw,lb,la),np.where(sw,la,lb),np.where(sw,-k,k)
    key=np.stack([la,lb,k],1);u,c=np.unique(key,axis=0,return_counts=True);o=np.argsort(c);best={}
    for q in o:best[(u[q,0],u[q,1])]=(c[q],u[q,2])
    if not best:return Z,n
    P=np.array(list(best.keys()));C=np.array([v[0] for v in best.values()]);K=np.array([v[1] for v in best.values()]);T=minimum_spanning_tree(coo_matrix((1/(C+0.),(P[:,0],P[:,1])),shape=(n,n)).tocsr());T=T+T.T
    r=np.bincount(l).argmax();od,pr=breadth_first_order(T,r,directed=False);off=np.zeros(n)
    kk={(p[0],p[1]):x for p,x in zip(map(tuple,P),K)}
    for q in od[1:]:
        p=pr[q];x=kk[(p,q)] if (p,q) in kk else -kk[(q,p)];off[q]=off[p]+x          # z[p]-z[q] = x*256
    return Z+(off[l]*256).reshape(h,w).astype(np.float32),n
