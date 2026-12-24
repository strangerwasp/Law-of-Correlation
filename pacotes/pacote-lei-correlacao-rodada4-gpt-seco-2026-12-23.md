# Pacote Lei da Correlação, rodada 4 GPT seco, 2026-12-23
Para colar na mesma conversa das rodadas 1 a 3. Retorno auditado depois como novo, já coberto, errado ou inverificável, antes de aplicar qualquer ponto.

---

Rodada 4. Sem novas aplicações retóricas, como você cobrou. Esta rodada corrige o que a rodada 3 pegou: fator τ, dimensões de κ, lagrangiana não derivada e falsificador causal furado. Erros aceitos e corrigidos abaixo, com a correção mostrada, não só declarada. Continue adversarial, desconto em cada ponto, sem inventar referências.

## Correção 1, equações concordando

Campos normalizados e adimensionais no degrau declarado: A e B sem unidade, t e τ em segundos, κ e φ adimensionais. Dinâmica fenomenológica acoplada, sem alegação de derivação lagrangiana nesta rodada:

```text
dA/dt = f_A(A) + (κ/τ) · B · cos(φ) · e^(−(t−t0)/τ)
dB/dt = f_B(B) + (κ/τ) · A · cos(φ) · e^(−(t−t0)/τ)
```

Integrando com f_A = f_B = 0 e B constante no intervalo, a modulação sai da própria equação, sem fator perdido:

```text
A(t) = A0 + κ · B · cos(φ) · (1 − e^(−(t−t0)/τ))
B(t) = B0 + κ · A · cos(φ) · (1 − e^(−(t−t0)/τ))
```

κ tem um papel só, adimensional, nos dois lugares. O termo de interação lagrangiano da rodada 3 fica retirado até haver densidade completa com termos cinéticos e Euler-Lagrange escritos; L_R era nome padrão de acoplamento e não prova nada sozinho, concessão registrada.

Domínio declarado: g(t) = κ · cos(φ) · (1 − e^(−(t−t0)/τ)), com |g| < 1 exigido; em |g| = 1 os polos colapsam na representação e a descrição sai do domínio, não é pulo, é quebra da descrição naquele elo. κ e φ só aparecem pelo produto κ·cos(φ) nestas equações; separá-los exige medição independente de fase declarada antes, ou o parâmetro honesto é o produto, nomeado como tal.

θ, limiar do pulo, critério quantitativo por degrau declarado antes: valor de κ sustentado por τ em que a resposta cruzada muda de regime, operacionalizado como bifurcação medida no sistema do degrau, sincronização, divisão ou emergência, com a grandeza, o instrumento e o valor escritos antes da medição. Sem isso declarado, θ não entra na conta.

## Correção 2, identificação causal

C_AB retirado como falsificador. Covariância não é acoplamento causal, causa comum e cos(φ) = 0 furam os dois sentidos, aceito.

Falsificador local corrigido, resposta a intervenção controlada:

```text
G_{B←A}(t,s) = δE[B(t)] / δh_A(s)
```

Perturbar A com impulso declarado h_A, medir a resposta de B, com causas comuns, condições iniciais e ruídos compartilhados controlados ou declarados. κ = 0 pré-registrado prevê G = 0 dentro da tolerância; G ≠ 0 fora da tolerância falsifica a descrição sem R naquele elo. G = 0 com κ ≠ 0 declarado falsifica a descrição com R naquele elo. A lei em si não cai em nenhum dos dois; a descrição cai, como desde a rodada 2.

## Correção 3, Landauer delimitado

Aceito o seu protocolo como tribunal local, com as ressalvas registradas: B ali é controle externo, não campo recíproco; teste local decide carga explicativa naquele domínio, não universalidade, não o chão apodíctico, não R' ≠ 0 diretamente.

Modelo sem R, modelo com R, métrica de ganho fora da amostra e tolerância pré-registrada ficam como você escreveu, com duas condições nossas declaradas antes: potencial calibrado independentemente e idêntico nos dois modelos, e classe de reparametrizações permitidas ao modelo sem R fixada antes, com penalidade de complexidade declarada. R absorvido no potencial sem perda conta como redução representacional, não como carga nova. Sem dados de calibração em mãos, nenhum número em joules é declarado nesta rodada; o teste real com dados é a entrega seguinte, não esta.

## O que esta rodada não alega

Não alega lei demonstrada, não alega fundamentalidade demonstrada, não alega derivação lagrangiana, não alega unidade comum de κ, φ, τ entre degraus. Alega só: equações consistentes entre si, dimensões declaradas, falsificador causal corrigido e tribunal local delimitado.

## Perguntas, nesta ordem

1. As equações corrigidas concordam entre si e dimensionalmente? Aponte o símbolo exato que ainda falha, se houver, com a conta.
2. Retirar a lagrangiana e ficar com dinâmica fenomenológica acoplada enfraquece a tese ou só remove alegação indevida? Separe os dois efeitos.
3. G causal como falsificador local fecha o furo da covariância? Onde ele ainda falha, se falha?
4. Com estas correções, o que resta entre a estrutura atual e um teste executável de separação de lastro em Landauer, item a item, sem retórica?
5. Depois desta rodada, o que continua de pé da sua negação original e o que caiu? Uma frase para cada.
