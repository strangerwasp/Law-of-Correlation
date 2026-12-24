import numpy as np, glob, json
degrees=[0,25,50,75,100]; L=5
def path(cfg,d,r):
    if cfg==1: return f'extraido/ST_{d}_{r}.dat'
    return glob.glob(f'extraido/R{cfg}/**/ST_{d}_{r}.dat',recursive=True)[0]
def load(cfg,d,r):
    x=np.loadtxt(path(cfg,d,r))[500:]; return x
def design(x,mu,sd):
    z=(x-mu)/sd; Y=z[L:]
    return np.column_stack([np.ones(len(Y))]+[z[L-l:len(z)-l] for l in range(1,L+1)]),Y
def s_value(cfg,d,train,test):
    raw=[load(cfg,d,r) for r in train]
    mu=np.mean(np.vstack(raw),0); sd=np.std(np.vstack(raw),0)
    X=np.vstack([design(x,mu,sd)[0] for x in raw]); Y=np.vstack([design(x,mu,sd)[1] for x in raw])
    A=X.T@X+10*np.eye(X.shape[1]); A[0,0]-=10
    B=np.linalg.solve(A,X.T@Y)
    Xt,Yt=design(load(cfg,d,test),mu,sd); E=Yt-Xt@B
    C=np.corrcoef(E.T); ev=np.linalg.eigvalsh(C)
    return float(ev.max()/28)
curves={}; rotations={}
for cfg in range(1,11):
    curves[cfg]={d:s_value(cfg,d,[1,2],3) for d in degrees}
    rotations[cfg]=[]
    for test in (1,2,3):
        train=[r for r in (1,2,3) if r!=test]
        rotations[cfg].append({d:s_value(cfg,d,train,test) for d in degrees})
    print('cfg',cfg,{d:round(curves[cfg][d],4) for d in degrees},flush=True)
# distancia C4 rotacoes vs media da cfg, curva normalizada por degrau 100
dists=[]
for cfg in range(1,11):
    norm=[np.array([rot[d]/rot[100] for d in degrees]) for rot in rotations[cfg]]
    mean=np.mean(norm,0)
    for n in norm: dists.append(float(np.mean((n-mean)**2)))
tol=2*float(np.std(dists))
mean_curve=np.mean([np.array([curves[c][d]/curves[c][100] for d in degrees]) for c in curves],0)
print('tolerancia C5',tol)
print('curva media normalizada',mean_curve.round(4).tolist())
json.dump({'curves':curves,'rotations':rotations,'tolerance_C5':tol,'mean_curve_norm':mean_curve.tolist()},open('calibracao_espectral.json','w'),indent=1)
