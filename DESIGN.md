# Design system — direção "Fusão"

A aparência do app fica em **um só arquivo**: `static/design-system.css`. A página (`static/index.html`) só monta o
layout (no `<style>`) e o comportamento (JavaScript puro no `<script>`), usando as variáveis e classes de lá.
Para mudar uma cor no app inteiro, mude o token no `design-system.css`.

As seções 1 a 8 do CSS são o design "Fusão" como foi entregue. A seção 9 traz os componentes que o trabalho exige
e que o design original não tinha (🔧 etapas e comparação sem RAG), feitos só com os tokens dele.

## Princípios
- **Claro, com uma marca em gradiente:** fundo quase branco, azul → roxo → coral só nos destaques (título, campo, enviar).
- **Interativo sem atrapalhar:** grade de pontos com "holofote" que segue o mouse e etiquetas flutuantes com os atributos
  do modelo; tudo isso para quando o sistema pede menos movimento (`prefers-reduced-motion`).
- **Acessível:** texto com contraste de pelo menos 4,5:1, alvos de toque de 44 px e foco visível no teclado.
- **Seguro:** texto que vem do servidor entra sempre por `textContent` (nunca `innerHTML`).

## Cores (tokens)

| Token | Valor | Uso |
|---|---|---|
| `--cor-fundo` / `--cor-superficie` | `#FAFAFC` / `#FFFFFF` | fundo da página / balões, botões, campo |
| `--cor-borda` / `--cor-borda-hover` | `#E2E5EF` / `#B9C0FF` | bordas |
| `--cor-texto` / `--cor-texto-suave` / `--cor-texto-discreto` | `#12162B` / `#4A5170` / `#5E6584` | texto principal / secundário / avisos |
| `--cor-primaria` | `#4F5BFF` | azul da marca |
| `--cor-secundaria` | `#B04CFF` | roxo da marca |
| `--cor-destaque` | `#FF7A59` | coral; no projeto, também marca o que **não** foi conferido (sem RAG) |
| `--cor-sucesso` / `--cor-erro` | `#12B886` / `#E03131` | status do servidor, "verificação: ok", erros |
| `--grad-marca`, `--grad-loop`, `--grad-enviar` | gradientes azul → roxo → coral | título, borda animada do campo, botão enviar e balão do usuário |

## Tipografia, espaçamento e movimento
- **Space Grotesk** nos títulos (`--fonte-titulo`) e **Inter** no texto (`--fonte-corpo`), do Google Fonts, com a fonte do sistema como reserva.
- Tamanhos: `--txt-xs` (12 px) até `--txt-hero` (40 a 72 px, conforme a tela).
- Espaçamento em escala de 4 px: `--esp-1` (4) … `--esp-8` (32). Raios: `--raio-sm` 10, `--raio-md` 14, `--raio-lg` 22 px e `--raio-pilula`.
- Movimento: `--curva-suave` e as durações `--dur-*`. O JavaScript grava a posição do mouse em `--mx`, `--my`, `--dx` e `--dy`.

## Componentes

| Classe | O que é |
|---|---|
| `.fundo` (`__grade`, `__holofote`, `__halo`, `__etiquetas`) | fundo interativo |
| `.etiqueta` | etiqueta flutuante com parallax (idade, escolaridade…) |
| `.texto-gradiente`, `.parallax-suave` | título com gradiente que acompanha o mouse |
| `.botao-fantasma` | botão secundário ("+ Nova conversa") |
| `.pilula` | sugestão de pergunta; o gradiente "enche" no hover |
| `.botao-enviar` | botão redondo de enviar |
| `.campo` (`__interno`, `__entrada`) | campo de pergunta com borda em gradiente animada |
| `.status` | ponto de status da rota `/saude` |
| `.mensagem` (`--usuario`, `--assistente`, `--erro`) e `.digitando` | balões do chat e indicador de "pensando" |
| `.etapas` / `.etapas__item` (`--ok`, `--alerta`) | **projeto:** linha "🔧 etapas:" embaixo de cada resposta |
| `.botao-comparar` | **projeto:** botão "↔ Comparar: responder sem RAG" |
| `.mensagem--sem-rag` / `.mensagem__rotulo` | **projeto:** balão tracejado em coral com a resposta sem RAG (fora do histórico) |
| `.aviso--espera` | **projeto:** aviso de "acordando o servidor" (Render gratuito) |

## Estrutura da página
1. **Tela inicial** (`data-modo="inicio"`): título "Risco de crédito, em uma conversa.", quatro sugestões e o campo.
2. **Conversa** (`data-modo="conversa"`): o título e as sugestões somem, e as etiquetas do fundo ficam mais fracas.
   Cada resposta mostra o texto, a linha **🔧 etapas:** e o botão de comparação sem RAG.
3. **Cabeçalho:** marca, status do servidor e "+ Nova conversa", que zera o histórico.

## Adaptações ao backend (`index.html`)
- `montarCorpo()` envia `{ mensagem, historico }`, como o `app.py` espera, e o histórico usa os papéis `user` e `model`.
- Em caso de erro, mostra o motivo que o servidor manda em `erro` (ex.: limite do Gemini), desiste depois de 55 s e avisa
  quando o servidor está "acordando".
- No celular, o texto de exemplo do campo fica curto ("Escreva sua pergunta…") para caber em uma linha.
