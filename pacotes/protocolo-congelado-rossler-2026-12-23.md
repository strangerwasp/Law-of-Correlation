# Protocolo congelado, confronto Rössler Lei da Correlação, 2026-12-23
Congelado à palavra de Hadrian depois da liberação do GPT seco na rodada 10. Detalhe definido depois de consultar R11 a R20 mata o confirmatório. Calibração só em R1 a R10; reservadas R11 a R20 intocadas até números congelados e registrados.

## Estimador
- Sinal original, sem subtrair média dos próprios nós; modo comum só robustez secundária fora do critério.
- História conjunta de cinco lags dos 28 nós para conjunta e marginais; marginais derivadas da mesma conjunta gaussiana, média condicional vetorial por regressão ridge com penalidade 10 fora do intercepto, covariância residual conjunta.
- Shrinkage Σ(λ) = (1−λ)Σ + λ·diag(Σ), grade λ em {0,01; 0,03; 0,1; 0,2; 0,35; 0,5; 0,7}, escolhido só em R1 a R10 pelo melhor log-score preditivo conjunto em validação entre repetições, rotação treino em duas e validação na terceira. Curva de ρ proibida como critério. Viés declarado: limite inferior regularizado.
- ρ é informação mútua total condicional em nats, estimativa podendo ficar negativa sem truncar. Alcance: dependência residual contemporânea dado o passado.
- Região estável: λ com log-score de validação a menos de um erro padrão do ótimo, erro padrão por bootstrap em blocos temporais de 500 pontos sobre diferenças pareadas de log-score; variação máxima de ρ na região menor que δ = 0,05 nats por degrau na calibração, senão instrumento instável e resultado inconclusivo, sem troca para PCA.

## Degraus, divisão, nulas
- Degraus 0, 25, 50, 75, 100; treino repetições 1 e 2, teste repetição 3.
- 999 nulas por configuração por deslocamento circular independente por série, deslocamento uniforme entre 1000 e 29000 pontos, bordas tratadas por circularidade sem descarte; mesmo estimador e agregação; percentil 95 da distribuição nula do ρ agregado.
- Degrau 0 fora da margem de equivalência torna o teste inconclusivo.

## Q e modelos
- Q_c(grau): fase por Hilbert sobre série centrada, passa-banda em torno da frequência dominante do treino, bordas de 500 descartadas, amplitude analítica abaixo de 10% da mediana excluída com fração registrada; acima de 20% excluído, Q inválido e configuração inconclusiva. Q é média temporal do módulo da média dos fasores.
- Bases comparáveis Q, Q², variância média, autocorrelação lag um média. Convencional: regressão linear com intercepto por configuração estimado na calibração. Relacional: spline monotônica em Q, nós 0,3, 0,6 e 0,9, parametrização por base I-spline com coeficientes não negativos ajustados por mínimos quadrados restritos, mais termos locais lineares, sem intercepto por configuração.
- Distribuição preditiva gaussiana, variância residual da calibração igual nos dois; BIC só na seleção da calibração; reservadas com log-score puro.
- Ganho relacional sobre convencional com bootstrap por configuração inteira e blocos temporais de 500; sucesso exige intervalo excluindo zero e acima do percentil 95 das nulas.

## Margem e matriz
- δ = 0,05 nats; resolução por bootstrap em blocos em R1 a R10 menor que δ ou inconclusivo sem alargar. Equivalência exige intervalo inteiro em [−δ, +δ].
- Sucesso: 9 de 10 reservadas dentro da tolerância de forma calibrada e congelada, ρ agregado acima do percentil 95 das nulas, degrau 0 aprovado, relacional vencendo convencional. Vitória significa função compartilhada generalizando melhor nesta plataforma e especificação, sem primitividade ontológica nem universalidade.
- Derrota: forma falhando em 3 ou mais reservadas, ρ equivalente a zero dentro da margem com controle detectando, ou ausência de superioridade relacional dentro da margem.
- Inconclusivo: 8 de 10, degrau 0 falhando, instrumento instável, Q inválido, resolução insuficiente.
- Escopo: 20 configurações da mesma plataforma de 28 osciladores, Zenodo registro 3521009.
