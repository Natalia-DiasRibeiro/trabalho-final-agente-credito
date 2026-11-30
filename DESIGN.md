# Design system

A aparência do app fica em **um só arquivo**: `static/design-system.css`. A página (`static/index.html`) só monta o
layout e usa as variáveis e classes de lá. Para mudar uma cor no app inteiro, mude o token no `design-system.css`.

## Princípios
- **Claro e limpo:** fundo quase branco, uma única cor de destaque (azul claro), sem fundos animados.
- **Pouca informação na tela:** só a conversa, o campo de texto e o que a bateria de testes exige (🔧 etapas).
- **Acessível:** contraste do texto principal acima de 4,5:1, foco visível no teclado e respeito a "menos movimento".
- **Seguro:** texto que vem do servidor entra sempre por `textContent` (nunca `innerHTML`).

## Cores (tokens)

| Token | Valor | Uso |
|---|---|---|
| `--cor-fundo` | `#f7f9fb` | fundo da página |
| `--cor-superficie` | `#ffffff` | cabeçalho, campo de texto, sugestões |
| `--cor-superficie-2` | `#f1f5f9` | etiquetas das etapas |
| `--cor-borda` / `--cor-borda-forte` | `#e2e8f0` / `#cbd5e1` | bordas |
| `--cor-texto` / `--cor-texto-2` / `--cor-texto-suave` | `#1e293b` / `#475569` / `#94a3b8` | texto principal / secundário / discreto |
| `--cor-primaria` / `--cor-primaria-forte` / `--cor-primaria-clara` | `#3b82c4` / `#2f6ea8` / `#e8f1fa` | botão enviar, foco, balão do usuário |
| `--cor-sucesso` (+ `-clara`) | `#2f855a` | etapa "verificação: ok" |
| `--cor-alerta` (+ `-clara`) | `#b7791f` | etapas com erro, dados faltando ou números não conferidos; aviso de servidor dormindo |
| `--cor-erro` (+ `-clara`) | `#c0392b` | mensagens de erro |

## Tipografia e espaçamento
- Fonte do sistema (`--fonte`), sem fonte externa: carrega mais rápido no Render gratuito.
- Tamanhos: `--texto-xs` (12 px) até `--texto-xl` (28 px).
- Espaçamento em escala de 4 px: `--esp-1` (4) … `--esp-7` (48).
- Raios: `--raio-sm` 8 px, `--raio-md` 12 px, `--raio-lg` 18 px.

## Componentes

| Classe | O que é |
|---|---|
| `.botao` | botão neutro (ex.: "Nova conversa") |
| `.botao-primario` | ação principal (enviar) |
| `.botao-icone` | botão redondo só com ícone |
| `.pilula` | sugestão de pergunta clicável na tela inicial |
| `.etiqueta` (`.ok`, `.alerta`) | cada etapa do pipeline na linha "🔧 etapas:" |
| `.aviso` (`.erro`) | faixa de aviso (servidor acordando) ou de erro |
| `.comparar` (na página) | botão tracejado "↔ Comparar: responder sem RAG" embaixo de cada resposta |
| `.msg.semrag` (na página) | cartão amarelo tracejado com a resposta sem RAG (fica fora do histórico) |

## Estrutura da página
1. **Cabeçalho:** marca, título, ponto de status (verde = online, vermelho = offline; passe o mouse para ver o modelo) e "Nova conversa".
2. **Conversa:** a pergunta do usuário em balão azul claro e a resposta do agente em texto corrido, com a linha **🔧 etapas:** logo abaixo e o botão de comparação sem RAG. A cor amarela marca tudo que NÃO passou pelo nosso pipeline.
3. **Entrada:** campo que cresce com o texto (Enter envia, Shift+Enter quebra linha) e um aviso de que é uma estimativa, não uma decisão.
