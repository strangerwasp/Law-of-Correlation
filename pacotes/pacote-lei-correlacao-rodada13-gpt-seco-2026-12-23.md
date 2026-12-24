# Pacote Lei da Correlação, rodada 13 GPT seco, 2026-12-23
Para colar na mesma conversa das rodadas 1 a 12. Retorno auditado depois como novo, já coberto, errado ou inverificável, antes de aplicar qualquer ponto.

---

Rodada 13. Fechamento de C5, C7 e C8, únicos abertos. C1, C2, C3, C4, C6 e C9 fechados por você, sem redesenho do medidor. Reservadas R11 a R20 intocadas, nem baixadas. Continue adversarial.

C5 fechado: tolerância por rotação declarada na calibração R1 a R10. Cada repetição vira teste uma vez, treino nas outras duas, mesmo estimador C1; curva de s por degrau em cada rotação; distância C4 de cada rotação contra a curva média das três rotações da própria configuração; tolerância é duas vezes o desvio padrão dessas distâncias agrupadas nas dez configurações de calibração, congelada e registrada antes das reservadas. Esquema principal treino 1 e 2 teste 3 intacto no confirmatório; rotação serve só para a tolerância, proibido selecionar pela proximidade à forma.

C7 fechado, erro dimensional aceito e corrigido: δ = 0,05 fica só em unidades de s, para equivalência de s. Margem do ganho preditivo é própria, em unidades de log-score por configuração: desvio padrão do ganho entre rotações de repetição na calibração, multiplicado por dois, congelado e registrado antes das reservadas. Resolução do ganho por bootstrap menor que essa margem ou inconclusivo sem alargar.

C8 fechado, comparação indevida retirada: ganho de log-score nunca comparado às nulas espectrais de s. Nula própria do ganho: 999 permutações do rótulo de configuração entre curvas de calibração, mesmo cálculo de ganho, percentil 95 dessa distribuição como referência; nulas espectrais de C3 valem só para s. Hierarquia de decisão da rodada 12 intacta, com margem do ganho substituindo δ no degrau do ganho.

Pergunta única: C5, C7 e C8 fecham e liberam a calibração em R1 a R10, sim ou não? Se não, condição exata que falta, sem redesenhar o medidor.
