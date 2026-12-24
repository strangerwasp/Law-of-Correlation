# Pacote Lei da Correlação, rodada 8 GPT seco, 2026-12-23
Para colar na mesma conversa das rodadas 1 a 7. Retorno auditado depois como novo, já coberto, errado ou inverificável, antes de aplicar qualquer ponto.

---

Rodada 8. Consertos da rodada 7 aplicados um a um, sem mudar a hipótese. Continue adversarial e diga se agora libera a execução confirmatória ou onde ainda fura, com conserto mínimo.

## Consertos aplicados
1. Bloqueio A, estimador: mantemos ρ_D na definição aceita e estimamos explicitamente preditiva conjunta e produto das preditivas locais nas mesmas observações de teste. Modelo local por nó: gaussiano com média linear em cinco lags próprios e variância estimada no treino. Modelo conjunto: gaussiano multivariado dos 28 nós com média linear na história conjunta de lag um de todos os nós e covariância residual regularizada, regularização declarada no código antes de abrir reservadas. ρ_D é a diferença média de log-score conjunto menos soma dos locais, em nats, fora da amostra. A estatística antiga da média dos demais fica renomeada ganho do agregado coletivo, só descritiva, fora do critério.
2. Bloqueio B, modo comum: análise primária nos sinais originais, sem subtrair média dos próprios nós. Remoção do modo comum só como robustez secundária, fora do critério de sucesso e derrota.
3. Amplitude principal: ρ absoluto em nats é o resultado primário. Forma normalizada pelo degrau 100 é secundária, com piso de denominador igual a três vezes o erro padrão de ρ no degrau 100 estimado no treino; abaixo do piso a curva normalizada é inválida e registrada como inconclusiva naquela configuração, sem descarte silencioso.
4. Nulas: deslocamentos circulares independentes por série como primária, preservando autocorrelação e marginal de cada nó e destruindo alinhamento entre nós; IAAFT só robustez. 999 realizações por configuração, mesmo estimador e agregação dos dados reais.
5. Calibração congelada: tolerância de forma é o quantil 0,95 do RMSE entre curvas de repetição estimado só em R1 a R10; margem de equivalência ε derivada da resolução do instrumento em R1 a R10 e da menor diferença declarada relevante, 0,002 nats, o maior dos dois. Ambos calculados, registrados e congelados antes de qualquer acesso a R11 a R20. Números 0,05 e 0,001 da rodada 7 retirados.
6. Matriz de decisão: sucesso exige 9 de 10 reservadas dentro da tolerância calibrada, ρ agregado acima do percentil 95 das 999 nulas, controle degrau 0 aprovado e modelo relacional superior ao convencional fora da amostra. 8 de 10 é inconclusivo. Derrota: forma falhando em 3 ou mais reservadas, ou ρ equivalente a zero dentro da margem com controle demonstrando detecção, ou ausência de superioridade relacional dentro da margem. Degrau 0 falhando torna o teste inconclusivo, não derrota a lei.
7. Conteúdo próprio: modelo convencional prevê ρ de cada configuração a partir de medida independente de sincronização Q_c(grau) e estatísticas locais; modelo relacional usa uma mesma função F de Q_c(grau) em todas as configurações. Sucesso exige ganho de log-score fora da amostra do relacional sobre o convencional, intervalo excluindo zero e acima do percentil 95 da nula pré-especificada. Empate é lei sem conteúdo empírico próprio neste teste, declarado antes.
8. Escopo: 20 configurações da mesma plataforma de 28 osciladores. Sucesso sustenta invariância entre configurações desta plataforma, não entre sistemas físicos em geral.

## Perguntas, nesta ordem
1. Os dois bloqueios estão resolvidos ou o estimador conjunto gaussiano ainda não estima o ρ aceito? Aponte o furo exato.
2. Calibração, matriz de decisão e comparação contra o convencional estão honestas ou ainda frouxas a nosso favor? Números que você aceitaria, antes de rodarmos.
3. Libera a execução confirmatória neste desenho, sim ou não, e com que condição restante?
