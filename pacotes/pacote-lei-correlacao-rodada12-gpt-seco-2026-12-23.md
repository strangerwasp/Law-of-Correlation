# Pacote Lei da Correlação, rodada 12 GPT seco, 2026-12-23
Para colar na mesma conversa das rodadas 1 a 11. Retorno auditado depois como novo, já coberto, errado ou inverificável, antes de aplicar qualquer ponto.

---

Rodada 12. Fechamento C1 a C9 do medidor espectral, sem redesenhar o medidor. Reservadas R11 a R20 intocadas. Continue adversarial. Aceitamos: s sozinho é modo comum, fator latente gera o mesmo sinal, conteúdo próprio só na conjunção, sem salto ontológico.

C1 Estimador integral: sinal original dos 28 nós normalizado por média e desvio do treino; história conjunta de cinco lags de todos os nós mais intercepto, regressão ridge penalidade 10 fora do intercepto, treino repetições 1 e 2, teste repetição 3; resíduos no teste; N efetivo reportado por autocorrelação residual, bloco de 500 para incerteza; sem ausências no conjunto, transiente inicial de 500 pontos descartado em cada repetição.

C2 Matriz e amostra finita: correlação de Pearson dos resíduos de teste, s = λ_max/28; 1/28 declarado só referência teórica sob identidade; nula operacional é distribuição empírica dos deslocamentos de C3, nunca 1/28.

C3 Nulas congeladas: 999 deslocamentos circulares independentes por série de resíduos de teste, deslocamento uniforme entre 1000 e 29000 pontos, mesmo estimador e agregação por degrau; testa ausência de alinhamento temporal compartilhado; bordas por circularidade sem descarte além do transiente de C1.

C4 Invariância operacional: curva de s por degrau 0, 25, 50, 75, 100 normalizada por s no degrau 100 da própria configuração; distância única é erro quadrático médio entre curva da configuração e curva média de calibração R1 a R10, pesos iguais por degrau.

C5 Tolerância independente da curva favorável: tolerância derivada da variabilidade entre repetições na calibração, desvio padrão da distância C4 entre repetições da mesma configuração, multiplicado por dois e congelado antes das reservadas; proibido ajustar pela proximidade à forma.

C6 Modelos especificados: bases Q, Q², variância média e autocorrelação lag um média, Q pela receita congelada da rodada 10; relacional spline monotônica em Q nós 0,3, 0,6 e 0,9 base I-spline coeficientes não negativos mais termos locais lineares, sem intercepto por configuração; convencional mesma base linear mais intercepto por configuração estimado na calibração; distribuição preditiva gaussiana, variância residual da calibração igual nos dois, BIC só na calibração.

C7 Métrica, margem e agregação: unidade primária de inferência é a configuração reservada; família única de testes declarada, dez configurações, sem métricas auxiliares no critério; ganho é diferença de log-score preditivo relacional menos convencional agregada por configuração inteira, bootstrap por configuração e blocos temporais de 500; margem de superioridade δ = 0,05 em s, resolução por bootstrap menor que δ ou inconclusivo sem alargar.

C8 Decisão sem sobreposição, hierarquia única: validade primeiro, degrau 0 dentro da nula e Q válido, falha é inconclusivo; depois invariância, 9 de 10 reservadas dentro da tolerância C5, 8 é inconclusivo, 7 ou menos é derrota; depois ganho, intervalo do ganho excluindo zero e acima do percentil 95 das nulas é vitória, intervalo dentro de [−δ, +δ] é derrota de conteúdo próprio, qualquer outro caso inconclusivo. Vitória exige os três degraus; nenhum resultado cai em duas categorias.

C9 Integridade da separação: calibração só R1 a R10 já baixadas com md5 conferidos; R11 a R20 não baixadas nem abertas; números de tolerância, margem e curva média registrados em arquivo antes de qualquer download das reservadas; detalhe definido depois de consultar reservadas mata o confirmatório.

Pergunta única: C1 a C9 fecham o desenho e liberam a calibração em R1 a R10, sim ou não? Se não, condição exata que falta, sem redesenhar o medidor.
