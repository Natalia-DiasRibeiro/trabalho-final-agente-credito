# Changelog

Formato baseado em [Keep a Changelog](https://keepachangelog.com/pt-BR/1.1.0/) e [SemVer](https://semver.org/lang/pt-BR/).

## [1.3.0] - 2026-11-30

### Alterado
- Interface no design system "Fusão": tema claro com a marca em gradiente (azul, roxo e coral), fontes Space Grotesk e Inter, fundo interativo com holofote que segue o mouse e etiquetas flutuantes com os atributos do modelo, tela inicial com título e sugestões em pílulas, campo com borda em gradiente animada e balões de conversa (#10).
- `DESIGN.md` e item 8 do README descrevem o design novo (#10).

### Adicionado
- Componentes do projeto no design novo: linha "🔧 etapas:", botão "↔ Comparar: responder sem RAG" e balão tracejado da resposta sem RAG (#10).

## [1.2.0] - 2026-11-30

### Adicionado
- Etapas de cada resposta marcadas com 🔧 ("🔧 etapas: ..."), como pede o enunciado (#5).
- Botão "↔ Comparar: responder sem RAG" embaixo de cada resposta, com a rota `/api/sem_rag` e a função `agente.responder_sem_rag()`, usada também por `comparar_sem_rag.py` (#5).
- `gerar_gabarito.py`: gabarito de uma pergunta por categoria da bateria, calculado sem o Gemini (#5).
- Itens 8 a 10 em "O que mudamos em relação ao kit" no README (#5).
- Design system com tons claros (`static/design-system.css`), documentado em `DESIGN.md` (#7).
- Checagem automática das etapas em `registrar_testes.py` e contagem de números sem fonte em `comparar_sem_rag.py` (#6).
- Registro da bateria (`testes_registrados.md`) e comparação com e sem RAG (`comparacao_com_sem_rag.md`) gerados com o Gemini real e versionados (#6).

### Alterado
- Página simplificada sobre o design system: sem fundo animado, faixa do pipeline, bloco de números, abas e fontes externas (#7).
- Prompt de resposta: previsões trazem probabilidade, métricas, casos reais e alertas; "faz sentido?" compara com os casos semelhantes; respostas não citam o "contexto" interno (#6).

### Corrigido
- Comparação sem RAG usa uma persona própria: com o prompt do agente, o Gemini puro só respondia "não tenho essa informação no contexto" (#6).
- Ordem da bateria em `registrar_testes.py`: "faz sentido?" e "acompanhamento" passam a continuar a conversa do pedido completo (#6).
- `registrar_testes.py` e `comparar_sem_rag.py` esperam e tentam de novo quando a cota do Gemini estoura (429) e salvam o resultado a cada pergunta (#6).

## [1.1.0] - 2026-11-25

### Adicionado
- Interface do chat redesenhada em tema claro: fundo de pontos que reage suavemente ao cursor, faixa do pipeline que acompanha a resposta, efeito de digitação, destaque de números, rastro das etapas por resposta e indicador de status do servidor.
- Sugestões de perguntas na tela inicial, separadas em Dados, Prever um cliente e Sobre o modelo.
- Layout responsivo para celular e computador (altura dinâmica, áreas seguras do iPhone, campo que cresce com o texto, Enter envia e Shift+Enter quebra linha) e respeito a `prefers-reduced-motion`.
- Template de Pull Request do GitHub.

## [1.0.0] - 2026-11-25

### Adicionado
- Agente de risco de crédito publicado no Render, com pipeline próprio de 5 etapas (interpretar, recuperar, prever, gerar, verificar), RAG com TF-IDF e expansão de consulta, modelo MLP do Trabalho Prático, validação parcial da entrada e verificação de números.
