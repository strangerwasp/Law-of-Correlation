# Confronto Rössler acoplados, plano pré-registrado, 2026-12-23
Preparado à escolha de Hadrian. Nada baixado ainda; plano declarado antes de abrir dado.

## Fonte primária
Sevilla-Escoboza, Buldú e colaboradores, conjunto experimental no Zenodo, registro 3521009, publicado 2019-10-28, aberto. Vinte e oito osciladores eletrônicos de Rössler, vinte configurações de rede com mesmo grau por nó e vizinhos rearranjados, força de acoplamento em 101 degraus de mínimo a máximo, três repetições por estrutura, séries de 30.000 pontos da segunda variável de cada nó. Arquivos R1 a R20 com cerca de 1,0 GB cada, total 20,6 GB; Structure.zip com 10 kB traz as topologias. Artigo de dados: Data in Brief 7, 1185–1189 (2016).

## Por que este candidato
Física com κ variado por desenho experimental, φ como fase real dos osciladores e θ como limiar de sincronização medido no caminho do incoerente ao sincronizado. Dado bruto público hoje, sem depender de resposta de e-mail. Desconto declarado: acoplamento conhecido por desenho, o teste mede carga explicativa do termo de correlação contra modelo sem ele, não descoberta de acoplamento escondido; só a segunda variável gravada, estado completo do oscilador não observado.

## Desenho do teste, declarado antes
1. Baixar só Structure.zip e uma rede, R1, cerca de 1 GB. Nada das outras dezenove até o pipeline fechar em R1.
2. Polos: pares de nós ligados pela topologia declarada, A e B séries da segunda variável normalizadas por nó e degrau.
3. Modelo sem R: previsão do passo seguinte de cada nó só da própria história, forma e ordem declaradas antes do ajuste.
4. Modelo com R: mesmo modelo mais termo de correlação com o vizinho, κ_eff e defasagem declarados, penalidade de complexidade antes.
5. Treino e teste separados por repetição inteira e por degrau de acoplamento inteiro, nunca por ponto solto da mesma série.
6. Métrica: ganho preditivo fora da amostra por par e por degrau, com incerteza; controle negativo em pares não ligados pela topologia, onde ganho tem de ser zero dentro da tolerância, senão o pipeline inventa correlação e para.
7. θ operacional: degrau de acoplamento onde o parâmetro de ordem de sincronização cruza limiar declarado antes da leitura dos dados, com a grandeza escrita no código antes de rodar.
8. Classe de reparametrizações do modelo sem R fixada antes; ganho absorvido por história própria mais longa conta como redução representacional, não carga nova.
9. Conclusão restrita ao domínio, osciladores eletrônicos acoplados; fundamentalidade e chão apodíctico fora do alcance, como nas rodadas 2 a 4.

## Falsificadores
- Ganho em pares não ligados fora da tolerância: instrumento quebrado, parar.
- Ganho zero ou dentro da tolerância nos pares ligados, em todos os degraus: R sem carga preditiva neste domínio, registrar sem inflar nem mover o chão.
- Ganho só onde sincronização já colapsou os polos: descrição fora do domínio |g| < 1, registrar como quebra e não como pulo.

## Custo e limite
Download de cerca de 1 GB e leitura local; sem conta, sem chave, sem gasto. Se o arquivo vier corrompido ou a estrutura não bater com a descrição do registro, registrar e parar antes de baixar outra rede.

## Resultado R1, 2026-12-23
R1.7z baixado, md5 62498276b6fa90dd91cb2b7cc7688d3e batendo com o registro. Topologia Net_1 com 42 arestas. Teste nos degraus 0, 25, 50, 75, 100, treino repetições 1 e 2, teste repetição 3, previsão um passo com cinco lags próprios contra mesmo modelo mais lag do vizinho, 84 pares dirigidos ligados e 84 não ligados amostrados.
- Degrau 0: ganho médio zero nos ligados e −0,00015 nos não ligados. Controle limpo sem acoplamento, pipeline não inventa correlação.
- Degraus 25 a 100: ganho mediano positivo nos ligados, 1,1% a 3,9%, mas ganho comparável nos não ligados, mediana 0,8% a 3,5%. Médias instáveis por pares extremos.
- Leitura: com acoplamento, a correlação preditiva espalha pela rede inteira além das arestas, modo comum da sincronização contaminando o controle negativo como desenhado. Não é carga separada por aresta demonstrada; é correlação de rede medida fora da amostra, com controle limpo só no zero. Próximo desenho honesto: remover modo comum da rede antes do tribunal, ou comparar vizinho contra não vizinho pareado no mesmo degrau com estatística robusta pré-registrada.

## Segunda corrida, modo comum removido, 2026-12-23
Média dos 28 nós removida ponto a ponto antes da normalização, mesmo desenho. Degrau 0 segue zero nos dois grupos. Ganho mediano ligados contra não ligados: degrau 25, 1,52% contra 1,13%; degrau 50, 0,52% contra 1,32%, invertido na mediana; degrau 75, 1,71% contra 0,43%; degrau 100, 1,62% contra 0,76%. Média aparada favorece ligados nos degraus 50, 75 e 100. Leitura: removido o modo comum, vizinho carrega mais que não vizinho nos degraus altos, mas não vizinho segue positivo e o degrau 50 inverte na mediana. Carga de aresta sugerida, não separada limpa; correlação de rede além da aresta persiste como fato do sistema, não só artefato do controle.

## Teste topológico cobrado na rodada 5, rodado 2026-12-23
Topologia real Net_1 contra 100 topologias nulas com grau preservado por rewiring, mesmo modelo por nó, média dos vizinhos como termo R, degraus 25, 50, 75 e 100 agregados com pesos iguais, modo comum removido, treino repetições 1 e 2, teste repetição 3. Ganho real agregado 0,947% de redução de MSE, por degrau 1,43%, 0,48%, 1,05% e 0,83%. Nulas com média 0,788%, percentil 95 em 1,381%, máximo 1,718%. Topologia real no percentil 62 das nulas, abaixo do critério pré-registrado do percentil 95. Resultado negativo pelo critério cobrado: neste desenho, a topologia real não carrega informação preditiva além de topologias grau-preservadas. Correlação preditiva de rede segue medida; carga específica da aresta segue não separada.

## Calibração de escala de ρ só na R1, 2026-12-23
Dimensionamento declarado, não confirmatório. Estimador da rodada 8: gaussiano conjunto dos 28 nós condicionado a cinco lags de todos, marginais derivadas da mesma conjunta, sinal original sem remoção de modo comum, treino repetições 1 e 2, teste repetição 3. ρ do modelo, informação mútua total condicional da covariância residual: degrau 0, 0,017 nats; 25, 0,947; 50, 1,861; 75, 2,650; 100, 2,630. Escala de nats inteiros, subindo e saturando, zero prático sem acoplamento. ρ fora da amostra instável e fortemente negativo nos degraus altos em toda regularização testada: covariância residual quase singular sob sincronização, inversa explode fora da amostra. Instrumento gaussiano conjunto de 28 dimensões não serve como está; confirmatório exige regularização desenhada antes ou redução de dimensão declarada, a decidir com o tribunal na rodada 9.

## Calibração R1 a R10, 2026-12-23, instrumento instável
Downloads R2 a R10 com md5 conferidos contra o registro, extração dos degraus do protocolo. Seleção de λ por validação entre repetições escolheu a borda da grade, λ = 0,7, com log-score ainda melhorando na borda, sinal de que nem shrinkage forte estabiliza. ρ fora da amostra selvagem entre configurações e degraus, de −959,8 a +115,1 nats, enquanto degrau 0 fica perto de zero em todas, controle limpo. Pelo protocolo congelado, sem região estável o resultado é inconclusivo e a hipótese não testável nesta métrica; reservadas R11 a R20 não abertas. Detalhe em `~/workspace/operacao/dados-rossler/calibracao.json`.

## Calibração espectral R1 a R10, 2026-12-23, liberada rodada 14
s degrau 0 entre 0,0605 e 0,0857 nas dez configurações, acima da referência teórica 1/28 = 0,0357, amostra finita como previsto. Com acoplamento s sobe para 0,10 a 0,65 sem monotonicidade limpa por configuração; curva média normalizada 0,207, 0,871, 0,926, 1,261, 1,0. Tolerância C5 por rotações 0,414, larga: forma varia muito entre repetições e configurações. Medidor estável, sem explosão, mas forma ruidosa; confirmatório nas reservadas só à palavra de Hadrian, números congelados em `~/workspace/operacao/dados-rossler/calibracao_espectral.json`.

## Capacidade discriminativa C4/C5 só em R1 a R10, 2026-12-24
Distâncias reais à curva média: 9 de 10 dentro da tolerância 0,414. Mas curvas com degraus embaralhados passam 62,9% das vezes, curvas aleatórias uniformes passam 70,1%, curva plana em 1 e curva invertida também passam. Critério de invariância pouco discriminativo como o tribunal temeu; confirmatório não liberado, reservadas guardadas. Medidor estável e modo comum medido ficam; invariância fina não demonstrada.

## Controles adversariais equivalência funcional, 2026-12-24
Sete pontos fechados antes de rodar em `controles.py`, margem 0,10 em razão normalizada, 1000 curvas por família, rejeição por família. Resultado: embaralhadas rejeitadas 99,4%, aleatórias 99,9%, planas 100%, invertidas 100%, monótonas adversariais 99,7%. Desenho discriminativo contra forma errada. Mas curvas reais exploratórias equivalentes 0 de 10 na mesma margem: forma real varia mais que 0,10 por degrau entre configurações. Margem que rejeita o falso também rejeita o real nesta plataforma; invariância fina não demonstrada, reservadas fechadas, sem ajustar margem e repetir.
