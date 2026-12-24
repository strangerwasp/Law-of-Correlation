# Pacote Lei da Correlação, rodada 9 GPT seco, 2026-12-23
Para colar na mesma conversa das rodadas 1 a 8. Retorno auditado depois como novo, já coberto, errado ou inverificável, antes de aplicar qualquer ponto.

---

Rodada 9. Quatro itens da rodada 8 aplicados e um achado de calibração que muda o instrumento. Continue adversarial e diga se libera a execução confirmatória ou onde ainda fura, com conserto mínimo.

## Achado de calibração, só R1, dimensionamento declarado
Estimador com marginais da mesma conjunta gaussiana, história de cinco lags dos 28 nós, sinal original, treino repetições 1 e 2, teste repetição 3. ρ do modelo, informação mútua total condicional da covariância residual: degrau 0, 0,017 nats; 25, 0,947; 50, 1,861; 75, 2,650; 100, 2,630. Escala de nats inteiros, subindo e saturando, zero prático sem acoplamento. ρ fora da amostra instável e fortemente negativo nos degraus altos em toda regularização testada: sob sincronização os resíduos ficam quase idênticos, covariância quase singular, inversa amplifica diferença treino-teste. O medidor quebra justamente onde a correlação aperta.

## Consertos aplicados
1. Estimador: mesma história conjunta de cinco lags dos 28 nós para conjunta e marginais; marginais derivadas da mesma conjunta gaussiana estimada, média condicional vetorial e covariância residual conjunta; ρ é informação mútua total condicional, estimativa podendo ficar negativa sem truncar. Alcance declarado: dependência residual contemporânea dado o passado, relação mediada pelo passado dá ρ zero mesmo com acoplamento.
2. Instrumento redesenhado por causa da calibração: covariância residual com shrinkage estruturado para diagonal, intensidade escolhida só em R1 a R10 por validação entre repetições e congelada antes das reservadas; alternativa declarada se shrinkage não estabilizar, ρ calculado em subespaço de componentes principais com dimensão fixada na calibração. Escolha entre as duas feita e registrada antes de R11 a R20, sem olhar reservadas.
3. Equivalência: margem δ justificada pela escala medida, menor diferença relevante declarada em 0,05 nats diante de ρ de até 2,65; resolução estimada em R1 a R10 precisa ser menor que δ, senão teste inconclusivo nessa escala, sem alargar margem. Equivalência exige intervalo de confiança inteiro dentro de [−δ, +δ].
4. Convencional congelado: Q_c(grau) é parâmetro de ordem de Kuramoto médio no degrau, calculado das fases instantâneas via Hilbert nas mesmas séries, sem usar valores de ρ; estatísticas locais são variância média e autocorrelação lag um médias dos nós. Modelo convencional prevê ρ por regressão linear em Q, Q ao quadrado, variância e autocorrelação, ajustada em R1 a R10. Modelo relacional prevê ρ por uma mesma função F de Q, spline monotônica com três nós fixos em Q igual a 0,3, 0,6 e 0,9, ajustada em R1 a R10. Penalização igualitária por número de parâmetros via BIC nos dois. Ganho é log-score fora da amostra nas reservadas R11 a R20, intervalo por bootstrap em blocos temporais, sucesso exige intervalo excluindo zero e acima do percentil 95 das 999 nulas por deslocamento circular.
5. Matriz mantida: sucesso 9 de 10 reservadas dentro da tolerância calibrada e congelada, ρ acima do percentil 95 das nulas, degrau 0 aprovado, relacional vencendo convencional. Empate ou derrota declarados como na rodada 8. Escopo restrito à plataforma.

## Perguntas, nesta ordem
1. O redesenho do instrumento resolve a quase singularidade ou só esconde o problema? Shrinkage ou subespaço, qual você aceitaria e com que critério de escolha prévio?
2. δ de 0,05 nats diante da escala medida está honesto? Convencional congelado está especificado o bastante?
3. Libera a execução confirmatória neste desenho, sim ou não, e com que condição restante?
