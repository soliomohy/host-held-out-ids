import sys,numpy as np
sys.path.insert(0,"hostcv")
from sklearn.metrics import matthews_corrcoef as M
from surrogate import Lookup,L
from files import load
X,y,g=load("Edge-IIoTset");S=Lookup(X,y,g,1);inv=np.unique(g,return_inverse=True)[1];X=X.to_numpy();y=y.to_numpy();L.CLF="xgb"
for s in (0,1,2,3):
    te=S.draw(np.random.default_rng(s))[inv]
    out=[]
    for bs in (None,.5):
        k=L.make_clf(s).set_params(n_jobs=8,base_score=bs).fit(X[~te],y[~te]);out.append(round(M(y[te],k.predict(X[te])),3))
    print("seed",s,"default/base .5",out,flush=True)
