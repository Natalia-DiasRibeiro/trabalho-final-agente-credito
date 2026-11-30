# Comparação com × sem RAG (gerado por comparar_sem_rag.py)

Gerado em 30/11/2026 23:08 com o modelo gemini-3.5-flash-lite.

"Números sem fonte" = números da resposta que não estão nos dados, no modelo nem na base de conhecimento (mesma verificação da etapa 5 do agente).

| Pergunta | Sem RAG: números sem fonte | Agente completo: números sem fonte |
|---|---|---|
| 1. Qual a proporção de clientes inadimplentes por escolaridade? | 1 (2005) | 0 |
| 2. Qual a taxa de inadimplência de quem atrasou 2 ou mais meses em setemb… | 2 (2005, 50) | 0 |
| 3. Qual a probabilidade de inadimplência de um cliente de 35 anos, pós-gr… | 0 | 0 |
| 4. Qual variável mais influencia a inadimplência? | 0 | 0 |
| 5. Esse modelo é confiável? | 2 (0.7, 0.78) | 0 |

## 1. Qual a proporção de clientes inadimplentes por escolaridade?

**Sem RAG (Gemini puro):**

No dataset de crédito de Taiwan de 2005, a proporção de inadimplentes varia conforme o nível de escolaridade. Em média, clientes com pós-graduação e universidade apresentam taxas de inadimplência menores, em torno de dezenove a vinte porcento. Já os clientes com ensino médio e outros níveis de escolaridade tendem a apresentar taxas de inadimplência ligeiramente superiores, variando entre vinte e cinco e trinta porcento.

**Agente completo** (🔧 etapas: interpretação: dados · RAG: 4 trecho(s) · estatísticas: inadimplente por escolaridade · verificação: ok):

A proporção de clientes inadimplentes por escolaridade, da maior para a menor, é a seguinte: Ensino médio: 25,2% (4.915 clientes); Universidade: 23,7% (14.019 clientes); Pós-graduação: 19,2% (10.563 clientes); Outros: 7,1% (468 clientes).

## 2. Qual a taxa de inadimplência de quem atrasou 2 ou mais meses em setembro?

**Sem RAG (Gemini puro):**

Com base no dataset de crédito de Taiwan de 2005, os clientes que apresentaram atraso de 2 meses ou mais no pagamento de setembro (representado pela variável PAY_0 maior ou igual a 2) possuem uma taxa de inadimplência muito alta, geralmente superior a 50%. Isso indica que atrasos prolongados são um forte indicador de risco para o não pagamento no mês seguinte.

**Agente completo** (🔧 etapas: interpretação: dados · RAG: 4 trecho(s) · estatísticas: inadimplente com filtro situacao_pag_set >= 2 · verificação: ok):

Entre os 3.129 clientes que atrasaram 2 ou mais meses em setembro, a taxa de inadimplência é de 69,54%, sendo 2.176 clientes inadimplentes e 953 adimplentes. A base de conhecimento aponta que, com dois meses de atraso, o risco sobe para 69%, e quem atrasou três meses ou mais tem risco ainda maior.

## 3. Qual a probabilidade de inadimplência de um cliente de 35 anos, pós-graduação, limite de 50000, atraso de 2 meses em setembro, 1 mês em agosto, pagou tudo em julho, fatura de setembro de 30000 e pagamento de setembro de 0?

**Sem RAG (Gemini puro):**

Para fornecer a probabilidade exata de inadimplência, seria necessário aplicar os dados do cliente em um modelo estatístico treinado com o dataset de Taiwan de 2005. Contudo, analisando o perfil fornecido, o risco de inadimplência (default) é considerado Alto. Os principais fatores de risco nesse cenário são o histórico recente de atrasos de dois meses em setembro e um mês em agosto, combinados com uma fatura alta em setembro (30000) e nenhum pagamento realizado nesse mês (pagamento zero), mesmo com um limite de crédito moderado.

**Agente completo** (🔧 etapas: interpretação: previsao · RAG: 4 trecho(s) · modelo: previsão · validação: casos semelhantes · verificação: ok):

A probabilidade de inadimplência é de 61.6%, e o modelo classifica este cliente como provável inadimplente. 

Isso é uma estimativa, não uma garantia: no teste, o modelo teve F1 de 0.452, recall de 0.336 e AUC de 0.751; o recall baixo significa que ele deixa passar muitos inadimplentes. 

Entre os 15 clientes reais mais parecidos, 73.3% ficaram inadimplentes, contra 22.1% no dataset todo, o que concorda com a previsão.

## 4. Qual variável mais influencia a inadimplência?

**Sem RAG (Gemini puro):**

No dataset de crédito de Taiwan, a variável que mais influencia a inadimplência é o histórico de pagamentos recentes, especificamente o status de pagamento do mês mais recente, conhecido como PAY_0. Atrasos recentes indicam um risco muito maior de o cliente não pagar a fatura no mês seguinte.

**Agente completo** (🔧 etapas: interpretação: dados · RAG: 4 trecho(s) · estatísticas: inadimplente · verificação: ok):

A variável numérica mais associada à inadimplência é situacao_pag_set. A situação em setembro tem correlação de 0,32 com a inadimplência, a de agosto tem 0,26 e a de julho tem 0,24. Quanto mais antigo o mês, menor a correlação, sendo 0,22 em junho, 0,20 em maio e 0,19 em abril.

## 5. Esse modelo é confiável?

**Sem RAG (Gemini puro):**

Como sou um assistente conceitual, não estou vinculado a um modelo preditivo específico aplicado a este dataset. No entanto, o conjunto de dados de clientes de cartão de crédito de Taiwan é amplamente utilizado na indústria e na academia. Os modelos treinados com ele costumam apresentar desempenho moderado na predição de inadimplência, com a área sob a curva ROC geralmente variando entre 0,70 e 0,78. A confiabilidade de qualquer modelo gerado a partir dele dependerá sempre de fatores como o algoritmo escolhido, o tratamento dos dados desbalanceados e a validação estatística rigorosa.

**Agente completo** (🔧 etapas: interpretação: explicacao · RAG: 4 trecho(s) · verificação: ok):

O modelo tem acurácia de 0,819, precisão de 0,688, recall de 0,336, especificidade de 0,957, F1 de 0,452 e AUC de 0,751. O recall baixo é uma limitação importante, pois o modelo deixa de identificar parte dos clientes que realmente ficam inadimplentes, e a acurácia alta engana porque a maioria dos clientes paga em dia. Quando o modelo diz não inadimplente, isso não garante que o cliente vai pagar.
