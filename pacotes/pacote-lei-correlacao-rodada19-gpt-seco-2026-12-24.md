# Pacote Lei da Correlação, rodada 19 GPT seco, 2026-12-24
Para colar na mesma conversa das rodadas 1 a 18. Código executado e saídas completas para certificação independente dos cálculos. Dados brutos são públicos, Zenodo registro 3521009, arquivos R1 a R10 com md5 conferidos contra o registro, degraus 0, 25, 50, 75 e 100, repetições 1 a 3 extraídas.

## calibracao_espectral.py
```python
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
```

## calibracao_espectral.json
```json
{
 "curves": {
  "1": {
   "0": 0.06799385411704652,
   "25": 0.3462276580560255,
   "50": 0.620809392090279,
   "75": 0.5219374973377008,
   "100": 0.4737228621224286
  },
  "2": {
   "0": 0.07280256064859517,
   "25": 0.2971681622721678,
   "50": 0.15562726814284383,
   "75": 0.310601966455932,
   "100": 0.5239128961845003
  },
  "3": {
   "0": 0.06803460143886408,
   "25": 0.09770981950808166,
   "50": 0.4418574267862901,
   "75": 0.6313779980818549,
   "100": 0.3793479041706143
  },
  "4": {
   "0": 0.08257474520037289,
   "25": 0.11309280180081892,
   "50": 0.21717006538565525,
   "75": 0.4328210196872976,
   "100": 0.3080817406132317
  },
  "5": {
   "0": 0.07277852520006879,
   "25": 0.2840525027259435,
   "50": 0.6023361262570851,
   "75": 0.1745189817474209,
   "100": 0.43894515064985334
  },
  "6": {
   "0": 0.06977281799522173,
   "25": 0.479842103578418,
   "50": 0.19341449750804898,
   "75": 0.6354036952900793,
   "100": 0.239788550870844
  },
  "7": {
   "0": 0.08574157661720694,
   "25": 0.28792441225865495,
   "50": 0.2541910773212811,
   "75": 0.651028076805919,
   "100": 0.39568363907510723
  },
  "8": {
   "0": 0.0681565839885768,
   "25": 0.2935176360624244,
   "50": 0.2168116429917482,
   "75": 0.36768113768404465,
   "100": 0.2977378352291318
  },
  "9": {
   "0": 0.06046692696015933,
   "25": 0.328685876467334,
   "50": 0.320216311445674,
   "75": 0.24183244816857805,
   "100": 0.20394020886075337
  },
  "10": {
   "0": 0.06810113305357184,
   "25": 0.38114773550607495,
   "50": 0.31087250249754306,
   "75": 0.34259404890365425,
   "100": 0.4683044566583752
  }
 },
 "rotations": {
  "1": [
   {
    "0": 0.06876610152174746,
    "25": 0.1651512797886992,
    "50": 0.43147409574993206,
    "75": 0.46656087178593303,
    "100": 0.487537480288748
   },
   {
    "0": 0.05773527871686273,
    "25": 0.48957199193301826,
    "50": 0.20496013128128254,
    "75": 0.5292459945081969,
    "100": 0.5733743262844039
   },
   {
    "0": 0.06799385411704652,
    "25": 0.3462276580560255,
    "50": 0.620809392090279,
    "75": 0.5219374973377008,
    "100": 0.4737228621224286
   }
  ],
  "2": [
   {
    "0": 0.06840991101145524,
    "25": 0.31940904118326124,
    "50": 0.1842413615035968,
    "75": 0.3072891316917489,
    "100": 0.2971851984962818
   },
   {
    "0": 0.05477325829229133,
    "25": 0.21822084765015784,
    "50": 0.13884686756937922,
    "75": 0.3127316277827946,
    "100": 0.7223548253052244
   },
   {
    "0": 0.07280256064859517,
    "25": 0.2971681622721678,
    "50": 0.15562726814284383,
    "75": 0.310601966455932,
    "100": 0.5239128961845003
   }
  ],
  "3": [
   {
    "0": 0.09302212306602523,
    "25": 0.4186804621685412,
    "50": 0.254233207811171,
    "75": 0.5363138945732578,
    "100": 0.39119694213739326
   },
   {
    "0": 0.0669776772738552,
    "25": 0.09730618684564948,
    "50": 0.4159538332246872,
    "75": 0.5596416088623675,
    "100": 0.5088027250427415
   },
   {
    "0": 0.06803460143886408,
    "25": 0.09770981950808166,
    "50": 0.4418574267862901,
    "75": 0.6313779980818549,
    "100": 0.3793479041706143
   }
  ],
  "4": [
   {
    "0": 0.08085592271387283,
    "25": 0.28131640259957796,
    "50": 0.5291757570485446,
    "75": 0.4553351415091222,
    "100": 0.17538871362079728
   },
   {
    "0": 0.08131724759325573,
    "25": 0.15435983085121935,
    "50": 0.4888815165016531,
    "75": 0.2765980635034578,
    "100": 0.14710589265160226
   },
   {
    "0": 0.08257474520037289,
    "25": 0.11309280180081892,
    "50": 0.21717006538565525,
    "75": 0.4328210196872976,
    "100": 0.3080817406132317
   }
  ],
  "5": [
   {
    "0": 0.07623153785364914,
    "25": 0.27348259153699306,
    "50": 0.5479077603819064,
    "75": 0.13295051726024276,
    "100": 0.20584696536658442
   },
   {
    "0": 0.07099923652932898,
    "25": 0.2736770409927033,
    "50": 0.45217064622521835,
    "75": 0.4660630325695766,
    "100": 0.2881347158134279
   },
   {
    "0": 0.07277852520006879,
    "25": 0.2840525027259435,
    "50": 0.6023361262570851,
    "75": 0.1745189817474209,
    "100": 0.43894515064985334
   }
  ],
  "6": [
   {
    "0": 0.07195525923672089,
    "25": 0.5207324161840983,
    "50": 0.29494137242259083,
    "75": 0.5419684004356705,
    "100": 0.2914709675734462
   },
   {
    "0": 0.06604492512815885,
    "25": 0.42184949769498103,
    "50": 0.4380076140828783,
    "75": 0.4612546707304671,
    "100": 0.46103294838285513
   },
   {
    "0": 0.06977281799522173,
    "25": 0.479842103578418,
    "50": 0.19341449750804898,
    "75": 0.6354036952900793,
    "100": 0.239788550870844
   }
  ],
  "7": [
   {
    "0": 0.07027531228515953,
    "25": 0.33567139912645627,
    "50": 0.307057991238929,
    "75": 0.48554999649058644,
    "100": 0.4632951117470641
   },
   {
    "0": 0.07829351435259001,
    "25": 0.25272702770415173,
    "50": 0.541874708461547,
    "75": 0.5611778221464865,
    "100": 0.39013195002868667
   },
   {
    "0": 0.08574157661720694,
    "25": 0.28792441225865495,
    "50": 0.2541910773212811,
    "75": 0.651028076805919,
    "100": 0.39568363907510723
   }
  ],
  "8": [
   {
    "0": 0.05420086415806842,
    "25": 0.31489665472588996,
    "50": 0.15601194909425894,
    "75": 0.47887569429600035,
    "100": 0.22377280523007087
   },
   {
    "0": 0.0536232389686541,
    "25": 0.2679345954255158,
    "50": 0.24724940241368457,
    "75": 0.5932954425315801,
    "100": 0.3030665004414799
   },
   {
    "0": 0.0681565839885768,
    "25": 0.2935176360624244,
    "50": 0.2168116429917482,
    "75": 0.36768113768404465,
    "100": 0.2977378352291318
   }
  ],
  "9": [
   {
    "0": 0.09547811131252042,
    "25": 0.346737423216761,
    "50": 0.5441054691411129,
    "75": 0.20256185167176446,
    "100": 0.19871597055649642
   },
   {
    "0": 0.06338546313099584,
    "25": 0.3687201360793961,
    "50": 0.33686471128612017,
    "75": 0.8089301637010953,
    "100": 0.18460881812371127
   },
   {
    "0": 0.06046692696015933,
    "25": 0.328685876467334,
    "50": 0.320216311445674,
    "75": 0.24183244816857805,
    "100": 0.20394020886075337
   }
  ],
  "10": [
   {
    "0": 0.07667577712396759,
    "25": 0.33903708954547795,
    "50": 0.3203493693535667,
    "75": 0.22357793376782112,
    "100": 0.43363034010073004
   },
   {
    "0": 0.1029361146910616,
    "25": 0.32100404497341223,
    "50": 0.5245724111865041,
    "75": 0.3405700025335174,
    "100": 0.3401049154249968
   },
   {
    "0": 0.06810113305357184,
    "25": 0.38114773550607495,
    "50": 0.31087250249754306,
    "75": 0.34259404890365425,
    "100": 0.4683044566583752
   }
  ]
 },
 "tolerance_C5": 0.4140925010111381,
 "mean_curve_norm": [
  0.20741657481859863,
  0.8710020429485562,
  0.9260650602420679,
  1.2608937011021526,
  1.0
 ]
}```

## controles.py
```python
import json,numpy as np
# Sete pontos fechados antes de rodar, registrados aqui:
# 1 forma normalizada por s no degrau 100, margem 0.10 em razao normalizada por degrau
# 2 justificativa: 0.10 e metade da distancia entre nivel sem acoplamento ~0.21 e nivel acoplado ~0.87-1.26 na curva exploratoria; diferenca menor nao muda leitura funcional, maior troca regime
# 3 rejeicao >=95% por familia separada
# 4 1000 curvas por familia, semente 7
# 5 familia monotona adversarial incluida
# 6 forma e magnitude julgadas separadas, magnitude fora deste controle
# 7 codigo, semente e regra congelados neste arquivo antes do resultado
rng=np.random.default_rng(7)
d=json.load(open('calibracao_espectral.json')); mean=np.array(d['mean_curve_norm'])
def equivalent(v):
    within=np.sum(np.abs(v-mean)<=0.10)>=4
    orient=v[1:].mean()>v[0]
    return bool(within and orient)
fams={}
curves=[np.array([d['curves'][c][k]/d['curves'][c]['100'] for k in ['0','25','50','75','100']]) for c in d['curves']]
fams['embaralhadas']=[rng.permutation(curves[rng.integers(10)]) for _ in range(1000)]
fams['aleatorias']=[rng.uniform(0,1.5,5) for _ in range(1000)]
fams['planas']=[np.full(5,rng.uniform(0,1.5)) for _ in range(1000)]
fams['invertidas']=[curves[rng.integers(10)][::-1] for _ in range(1000)]
fams['monotonas']=[np.sort(rng.uniform(0,1.2,5)) for _ in range(1000)]
for name,vs in fams.items():
    acc=np.mean([equivalent(v) for v in vs])
    print(name,'aceitas',round(float(acc),3),'rejeicao',round(1-float(acc),3))
real=[equivalent(v) for v in curves]
print('reais equivalentes',sum(real),'/10')
```

Saída controles: embaralhadas aceitas 0,006; aleatorias 0,001; planas 0,0; invertidas 0,0; monotonas 0,003; reais equivalentes 0/10.

Pergunta única: código e saídas certificam os números relatados nas rodadas 15 a 18, sim ou não, e onde divergem se divergirem?
