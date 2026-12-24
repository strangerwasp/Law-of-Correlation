import numpy as np, glob, os, json
degrees=[0,25,50,75,100]; L=5; lambdas=[0.01,0.03,0.1,0.2,0.35,0.5,0.7]
def path(cfg,d,r):
    if cfg==1: return f'extraido/ST_{d}_{r}.dat'
    hits=glob.glob(f'extraido/R{cfg}/**/ST_{d}_{r}.dat',recursive=True)
    return hits[0]
def load(cfg,d,r):
    x=np.loadtxt(path(cfg,d,r)); return (x-x.mean(0))/x.std(0)
def design(x):
    Y=x[L:]; return np.column_stack([np.ones(len(Y))]+[x[L-l:len(x)-l] for l in range(1,L+1)]),Y
def fit(cfg,d,reps):
    X=np.vstack([design(load(cfg,d,r))[0] for r in reps]); Y=np.vstack([design(load(cfg,d,r))[1] for r in reps])
    A=X.T@X+10*np.eye(X.shape[1]); A[0,0]-=10
    B=np.linalg.solve(A,X.T@Y); Sigma=np.cov((Y-X@B).T)
    return B,Sigma
def logscore(B,Sigma,lam,X,Y):
    S=(1-lam)*Sigma+lam*np.diag(np.diag(Sigma))
    logdet=np.linalg.slogdet(S)[1]; inv=np.linalg.inv(S); E=Y-X@B
    return -0.5*(28*np.log(2*np.pi)+logdet+np.einsum('ij,jk,ik->i',E,inv,E))
# selecao lambda validacao entre repeticoes
scores={lam:[] for lam in lambdas}
for cfg in range(1,11):
    for d in degrees:
        for val in (1,2,3):
            reps=[r for r in (1,2,3) if r!=val]
            B,Sigma=fit(cfg,d,reps); X,Y=design(load(cfg,d,val))
            for lam in lambdas: scores[lam].append(np.mean(logscore(B,Sigma,lam,X,Y)))
    print('cfg',cfg,'ok',flush=True)
for lam in lambdas: print('lambda',lam,'logscore medio',round(float(np.mean(scores[lam])),5))
best=max(lambdas,key=lambda l:np.mean(scores[l]))
print('lambda escolhido',best)
# rho por cfg/degrau com lambda escolhido, treino 1-2 teste 3
rho={}
for cfg in range(1,11):
    rho[cfg]={}
    for d in degrees:
        B,Sigma=fit(cfg,d,[1,2]); X,Y=design(load(cfg,d,3))
        S=(1-best)*Sigma+best*np.diag(np.diag(Sigma))
        joint=np.mean(logscore(B,Sigma,best,X,Y))
        var=np.diag(S); E=Y-X@B
        marg=np.mean(-0.5*np.sum(np.log(2*np.pi*var)+E**2/var,axis=1))
        corr=S/np.sqrt(np.outer(var,var))
        rho_model=-0.5*np.linalg.slogdet(corr)[1]
        rho[cfg][d]={'rho_teste':float(joint-marg),'rho_modelo':float(rho_model)}
    print('rho cfg',cfg,{d:round(rho[cfg][d]['rho_teste'],3) for d in degrees},flush=True)
json.dump({'lambda':best,'scores':{str(k):float(np.mean(v)) for k,v in scores.items()},'rho':rho},open('calibracao.json','w'),indent=1)
