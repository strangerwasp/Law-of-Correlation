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
