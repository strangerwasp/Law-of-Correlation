# Pacote Lei da Correlação, rodada 7 GPT seco, 2026-12-23
Para colar na mesma conversa das rodadas 1 a 6. Retorno auditado depois como novo, já coberto, errado ou inverificável, antes de aplicar qualquer ponto.

---

Rodada 7. Aceitamos sua definição operacional do resto e fixamos antes do teste a previsão de invariância e a margem de derrota, como você cobrou. Nada de ontologia nova nesta rodada. Ataque o desenho antes de rodarmos, porque depois de rodado o critério não muda.

## Definição aceita
ρ_D como divergência, em nats, entre a preditiva conjunta e o produto das preditivas locais, estimada fora da amostra com log-score: ρ_D = E[log(p(X_t|H_t) / ∏_i p(X_{i,t}|H_{i,t}))]. Zero quando a conjunta fatora nas partes. Reconhecemos: genérico, causa comum e sincronização também geram ρ positivo.

## Desenho pré-registrado, dado público Rössler R1 a R20
Fonte Zenodo registro 3521009, 20 configurações de 28 osciladores, 101 degraus de acoplamento, três repetições. R1 já baixada e md5 conferido; demais configurações baixadas só depois do seu aval ao desenho, uma a uma, sem escolher favoráveis.
- Decomposição D fixa: história local de cinco lags próprios por nó contra história conjunta com média dos demais nós em lag um, mesmo desenho das corridas anteriores, modo comum removido.
- Degraus fixos 0, 25, 50, 75, 100. Treino repetições 1 e 2, teste repetição 3, em toda configuração.
- Forma de ρ: curva ρ(grau de acoplamento) normalizada pelo valor no degrau 100 da própria configuração, normalização declarada aqui e proibida de ajustar depois.
- Configurações reservadas: R11 a R20 intocadas até a forma de referência estar estimada em R1 a R10 e registrada.
- Nulas: embaralhamento temporal independente por nó preservando estatística local e autocorrelação de cada série, destruindo estrutura conjunta, 100 realizações por configuração.

## Previsão de invariância, declarada antes
A forma normalizada de ρ é a mesma entre configurações: ρ sobe do zero no degrau 0, cresce com o acoplamento e satura nos degraus altos, com a mesma curva dentro da tolerância abaixo, apesar de topologias diferentes. É a forma relacional comum que a lei prevê: correlação do conjunto ligando com a tensão e saturando quando a distinção dos polos começa a custar, sem depender do desenho das arestas.

## Critérios, fixados antes
- Sucesso: forma média de R1 a R10 prevê a forma de cada configuração reservada R11 a R20 com erro quadrático médio da curva normalizada abaixo de 0,05, em pelo menos 8 das 10 reservadas, e ρ agregado das reservadas acima do percentil 95 das nulas.
- Derrota: erro acima de 0,05 em 3 ou mais reservadas, ou ρ agregado dentro da margem de equivalência ε = 0,001 nats com intervalo de confiança de 95% contido em [−ε, +ε], ou ρ no degrau 0 fora dessa margem, o que invalida o instrumento.
- Leitura permitida em sucesso: regularidade relacional compartilhada entre configurações, forma comum rastreável. Não alegaremos entidade nova nem fundamentalidade.
- Leitura em derrota: forma comum não sustentada neste domínio, lei perde o conteúdo empírico próprio aqui e volta a ser ontologia sem tribunal.

## Perguntas, nesta ordem
1. O desenho está fechado o bastante para o resultado, positivo ou negativo, significar alguma coisa? Aponte o furo exato e o conserto mínimo.
2. A previsão de invariância é conteúdo empírico próprio ou sincronização e informação mútua já preveem a mesma curva com a mesma tolerância? Se já preveem, diga qual previsão quantitativa diferenciaria.
3. Margem de derrota e tolerância estão honestas ou frouxas a nosso favor? Proponha os números que você aceitaria, antes de rodarmos.
