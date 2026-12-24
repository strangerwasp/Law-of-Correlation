# Pacote Lei da Correlação, rodada 3 GPT seco, 2026-12-23
Para colar na mesma conversa das rodadas 1 e 2. Retorno auditado depois como novo, já coberto, errado ou inverificável, antes de aplicar qualquer ponto.

---

Rodada 3. Você disse que o obstáculo não é mais semântico, é demonstrativo, e cobrou a função de modulação escrita, com κ, φ, τ, θ e R' definidos. Esta rodada amarra as equações declarando como dois campos se correlacionam, com lastro formal em equações existentes. Continue adversarial, desconto declarado em cada ponto, sem inventar referências.

## Dois campos, um termo de correlação

Sejam A(x,t) e B(x,t) dois campos distintos sobre o mesmo domínio. A descrição completa não é A mais B; é A, B e o termo que os correlaciona:

```text
L = L_A(A) + L_B(B) + L_R(A, B; κ, φ, τ)
L_R = κ · A · B · cos(φ) · e^(−t/τ)
```

L_A e L_B são as dinâmicas próprias de cada campo. L_R é o lastro formal da correlação: termo de interação com força κ, fase φ e sustentação τ. κ = 0 desacopla e os campos evoluem separados; κ ≠ 0 e nenhum dos dois evolui sem o outro. A + B ≠ C aqui tem endereço exato: somar as dinâmicas próprias apaga L_R, e o que some na soma é exatamente a correlação trabalhando.

As equações de movimento saem acopladas:

```text
∂A/∂t = f_A(A) + κ · B · cos(φ) · e^(−t/τ)
∂B/∂t = f_B(B) + κ · A · cos(φ) · e^(−t/τ)
```

E a função de modulação cobrada na rodada 2 fica escrita:

```text
(A′, B′) = M(A, B; κ, φ, τ)
A′ = A + κ · B · cos(φ) · (1 − e^(−t/τ))
B′ = B + κ · A · cos(φ) · (1 − e^(−t/τ))
```

Definições operacionais, por degrau, com instrumento declarado antes:

- **κ, força de acoplamento:** coeficiente do termo cruzado, adimensional quando A e B são normalizados no degrau; medido por resposta cruzada, quanto B muda quando A é perturbado com B inicialmente fixo. κ = 0 é o nulo pré-registrado.
- **φ, fase da relação:** diferença de fase entre os campos onde há oscilação; onde não há periodicidade, φ é o sinal e o atraso da resposta cruzada, cos(φ) positivo amplificando, negativo atenuando, zero desacoplando na prática. Declarado antes qual dos dois sentidos vale no degrau.
- **τ, tempo de sustentação:** tempo característico em que o termo cruzado decai ou se mantém, medido pela autocorrelação da resposta cruzada; τ curto é correlação que não sustenta forma, τ longo é tensão que vira assinatura.
- **θ, limiar do pulo:** valor de κ sustentado por τ em que o sistema muda de regime, bifurcação declarada antes por degrau, por exemplo sincronização, divisão, emergência de geometria. Abaixo de θ, modulação; acima, pulo para (C, D, R').
- **R', correlação depois do pulo:** mesma tripla (κ′, φ′, τ′) medida entre C e D com o mesmo instrumento do degrau; R' ≠ 0 com limiar de zero pré-registrado, imunização fechada.

A correlação medida entre os campos, onde há série ou distribuição, é a função de correlação cruzada:

```text
C_AB(t) = ⟨A(t) · B(0)⟩ − ⟨A⟩⟨B⟩
```

C_AB ≠ 0 com κ = 0 declarado é o falsificador local: ou o modelo dos polos está incompleto, ou R carrega lastro que a soma não captura. C_AB = 0 com κ ≠ 0 declarado também falsifica a descrição naquele elo. A lei em si não cai; a descrição cai, como declarado desde a rodada 2.

## As três reduções, separadas como você cobrou

- **Redução representacional:** codificar L_R em outras variáveis sem perda de informação. Aceita e irrelevante para a tese; representação não elimina lastro, só muda a caligrafia.
- **Redução explicativa:** modelo sem R prevendo igual, dentro de tolerância pré-registrada, em dados fora da construção, sem reparametrização equivalente escondida. Esta é a que o teste de separação decide, sistema a sistema, Landauer aceito como primeiro tribunal local.
- **Redução ontológica:** a relação não ter existência própria. Esta é a que a lei nega no chão apodíctico; nenhum teste local a decide sozinho, e nenhum teste local precisa decidir para a lei física fundamental de sistemas avançar degrau a degrau.

## Perguntas, nesta ordem

1. As equações amarradas fecham o furo formal da rodada 2 ou deslocam de novo? Aponte o símbolo exato que ainda perde definição operacional, se houver.
2. L_R como termo de interação é lastro formal legítimo da correlação ou só o nome padrão que a física já usa para acoplamento? Se é o nome padrão, o que a lei acrescenta ao declará-lo irredutível entre sistemas?
3. C_AB ≠ 0 com κ = 0 declarado funciona como falsificador local da descrição? Onde ele falha, se falha?
4. As três reduções separadas respondem à sua cobrança? Qual delas você ainda considera mal posta?
5. No teste de Landauer, com estas equações, qual é exatamente o modelo sem R, o modelo com R, a métrica e a tolerância que você pré-registraria? Escreva os quatro itens.
6. Depois desta rodada, o que continua de pé da sua negação e o que caiu? Uma frase para cada.
