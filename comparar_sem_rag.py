"""
Comparação para o relatório: as MESMAS perguntas respondidas
  (a) pelo Gemini "puro", só com uma persona curta (sem RAG, sem modelo, sem verificação), e
  (b) pelo agente completo do grupo.

    python comparar_sem_rag.py            (usa a chave do .env; gasta ~3 chamadas por pergunta)

Saída: no terminal e em comparacao_com_sem_rag.md (cole os trechos no relatório e comente as diferenças).

O lado (a) usa agente.responder_sem_rag(), a MESMA função do botão "Comparar: responder sem RAG" da página
(veja em agente.py por que ela não usa prompts/responder.md).

A coluna "números sem fonte" usa a MESMA verificação do agente (agente.verificar) contra o contexto que o agente
completo montou para a pergunta: mostra quantos números de cada resposta não existem nos dados do grupo.
"""
import time

from dotenv import load_dotenv

load_dotenv()
import agente  # noqa: E402

ARQUIVO = "comparacao_com_sem_rag.md"
PAUSA = 4                # segundos entre perguntas (limite por minuto do plano gratuito)
ESPERA_COTA = 30         # se o Gemini responder 429 (cota), espera e tenta de novo uma vez

PERGUNTAS = [
    "Qual a proporção de clientes inadimplentes por escolaridade?",
    "Qual a taxa de inadimplência de quem atrasou 2 ou mais meses em setembro?",
    "Qual a probabilidade de inadimplência de um cliente de 35 anos, pós-graduação, limite de 50000, atraso de 2 meses em "
    "setembro, 1 mês em agosto, pagou tudo em julho, fatura de setembro de 30000 e pagamento de setembro de 0?",
    "Qual variável mais influencia a inadimplência?",
    "Esse modelo é confiável?",
]


def com_retentativa(funcao, *args):
    """Chama o Gemini; se a cota estourar (429), espera e tenta mais uma vez."""
    try:
        return funcao(*args)
    except Exception as e:
        if "429" not in str(e):
            raise
        print(f"   cota do Gemini (429): esperando {ESPERA_COTA} s e tentando de novo...")
        time.sleep(ESPERA_COTA)
        return funcao(*args)


def contexto_do_agente(pergunta: str) -> dict:
    """Guarda o CONTEXTO que o agente completo montou (para conferir os números das duas respostas)."""
    capturado = {}
    original = agente.verificar

    def espiao(resposta, contexto, textos):
        capturado.update(contexto=contexto, textos=textos)
        return original(resposta, contexto, textos)

    agente.verificar = espiao
    try:
        completo = agente.responder(pergunta, [])
    finally:
        agente.verificar = original
    return {"completo": completo, **capturado}


saida = ["# Comparação com × sem RAG (gerado por comparar_sem_rag.py)", "",
         f"Gerado em {time.strftime('%d/%m/%Y %H:%M')} com o modelo {agente.MODELO_GEMINI}.", "",
         "\"Números sem fonte\" = números da resposta que não estão nos dados, no modelo nem na base de conhecimento "
         "(mesma verificação da etapa 5 do agente).", "",
         "| Pergunta | Sem RAG: números sem fonte | Agente completo: números sem fonte |", "|---|---|---|"]
blocos = []
for i, p in enumerate(PERGUNTAS, 1):
    try:
        puro = com_retentativa(agente.responder_sem_rag, p)
    except Exception as e:
        puro = f"ERRO: {type(e).__name__}: {e}"
    try:
        r = com_retentativa(contexto_do_agente, p)
        completo, etapas = r["completo"]["resposta"], " · ".join(r["completo"]["etapas"])
        ctx, textos = r.get("contexto"), r.get("textos", [p])
    except Exception as e:
        completo, etapas, ctx, textos = f"ERRO: {type(e).__name__}: {e}", "-", None, [p]

    if ctx is not None:                         # perguntas de dados/previsão: dá para conferir os números
        s_puro = agente.verificar(puro, ctx, textos)
        s_comp = agente.verificar(completo, ctx, textos)
        n_puro = f"{len(s_puro)}" + (f" ({', '.join(f'{n:g}' for n in s_puro)})" if s_puro else "")
        n_comp = f"{len(s_comp)}" + (f" ({', '.join(f'{n:g}' for n in s_comp)})" if s_comp else "")
    else:
        n_puro = n_comp = "não conferido"
    print("=" * 80, f"\n[{i}/{len(PERGUNTAS)}] {p}\n\n[SEM RAG] números sem fonte: {n_puro}\n{puro}\n\n"
          f"[AGENTE COMPLETO] números sem fonte: {n_comp} | etapas: {etapas}\n{completo}\n")
    saida.append(f"| {i}. {p[:70]}{'…' if len(p) > 70 else ''} | {n_puro} | {n_comp} |")
    blocos += [f"## {i}. {p}", "", "**Sem RAG (Gemini puro):**", "", puro, "",
               f"**Agente completo** (🔧 etapas: {etapas}):", "", completo, ""]
    with open(ARQUIVO, "w", encoding="utf-8") as f:   # salva a cada pergunta
        f.write("\n".join(saida + [""] + blocos))
    if i < len(PERGUNTAS):
        time.sleep(PAUSA)
print(f"Salvo em {ARQUIVO}")
