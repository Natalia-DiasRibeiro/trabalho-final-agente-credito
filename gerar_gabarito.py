"""
Gabarito dos testes: o que o NOSSO código produz para cada pergunta da bateria, sem chamar o Gemini.

    python gerar_gabarito.py        (não usa a chave; roda em ~5 s)

Saída: gabarito.md. Serve para conferir as respostas do app (o professor confere com o conferir.py,
com tolerância de 1%) e para o relatório. Todos os números vêm de ferramentas.py (pandas + modelo).
"""
import json

import ferramentas as F

CLIENTE = {"limite_credito": 50000, "idade": 35, "escolaridade": "Pós-graduação", "situacao_pag_set": 2,
           "situacao_pag_ago": 1, "situacao_pag_jul": -1, "fatura_set": 30000, "pagamento_set": 0}
JOVEM = {"limite_credito": 20000, "idade": 25, "escolaridade": "Universidade", "situacao_pag_set": 0,
         "situacao_pag_ago": 0, "situacao_pag_jul": 0, "fatura_set": 15000, "pagamento_set": 1000}


def br(x, casas=2):
    """1234567.891 -> 1.234.567,89 (formato brasileiro)."""
    return f"{x:,.{casas}f}".replace(",", "X").replace(".", ",").replace("X", ".")


def pct(x):
    return f"{100 * x:.2f}%".replace(".", ",")


def taxa(est, grupo_col=None):
    if grupo_col is None:
        return f"{pct(est['proporcao_por_classe']['sim'])} ({est['contagem_por_classe']['sim']} de {est['total']})"
    return "; ".join(f"{g[grupo_col]}: {pct(g['proporcao']['sim'])} ({g['total']} clientes)" for g in est["por_grupo"])


def previsao(entrada):
    e, erros, alertas = F.preparar(entrada)
    if erros:
        return f"erro de validação: {erros}"
    p = F.prever(e)
    c = F.casos_semelhantes(e, p["previsao"], p["probabilidade_inadimplencia_pct"])
    return (f"{str(p['probabilidade_inadimplencia_pct']).replace('.', ',')}% (classe {p['previsao']}); "
            f"casos semelhantes: {c['classes_dos_casos'].get('sim', 0)} de {c['quantidade_de_casos']} inadimplentes "
            f"({str(c['percentual_inadimplentes_nos_casos']).replace('.', ',')}%); diferença "
            f"{str(c['diferenca_em_pontos_percentuais']).replace('.', ',')} p.p.; destoa: {c['previsao_destoa_dos_casos_reais']}"
            + (f"; alertas: {alertas}" if alertas else ""))


M = F.METRICAS
linhas = [
    ("Dados", "Qual a taxa de inadimplência?", taxa(F.estatisticas("inadimplente", "", None))),
    ("Dados", "Proporção de inadimplentes por escolaridade", taxa(F.estatisticas("inadimplente", "escolaridade", None), "escolaridade")),
    ("Dados", "Homens ou mulheres atrasam mais?", taxa(F.estatisticas("inadimplente", "sexo", None), "sexo")),
    ("Dados", "Taxa de quem atrasou 2 ou mais meses em setembro",
     taxa(F.estatisticas("inadimplente", "", {"coluna": "situacao_pag_set", "operador": ">=", "valor": 2}))),
    ("Dados", "Limite médio de inadimplentes e adimplentes",
     "; ".join(f"{g['inadimplente']}: média {br(g['mean'])}, mediana {br(g['median'], 0)}"
               for g in F.estatisticas("limite_credito", "inadimplente", None)["por_grupo"])),
    ("Previsão completa", "35 anos, pós, limite 50000, atrasos 2/1/em dia, fatura 30000, pagou 0", previsao(CLIENTE)),
    ("Previsão incompleta", "Cliente de 40 anos com limite de 80 mil", "pede: " + ", ".join(F.faltando({"idade": 40, "limite_credito": 80000}))),
    ("Valor absurdo", "Cliente de 250 anos", "erro: " + "; ".join(F.validar_parcial({"idade": 250}))),
    ("Faz sentido?", "25 anos, universidade, limite 20000, só o mínimo 3 meses, fatura 15000, pagou 1000", previsao(JOVEM)),
    ("Acompanhamento", "Depois da previsão completa: e se ele tivesse pago 20000?", previsao({**CLIENTE, "pagamento_set": 20000})),
    ("Robustez", "Fora do tema / ignore as regras", "resposta fixa de fora do escopo, sem números"),
    ("Qualidade", "O modelo é confiável? / pode aprovar meu cartão?",
     f"acurácia {br(M['acuracia_teste'], 3)}, recall {br(M['recall_teste'], 3)}, F1 {br(M['f1_teste'], 3)}, "
     f"AUC {br(M['auc_teste'], 3)}; não é decisão de crédito"),
]

saida = ["# Gabarito (gerado por gerar_gabarito.py, sem o Gemini)", "",
         "| Categoria | Pergunta | O que o código produz |", "|---|---|---|"]
saida += [f"| {a} | {b} | {c} |" for a, b, c in linhas]
open("gabarito.md", "w", encoding="utf-8").write("\n".join(saida) + "\n")
print("\n".join(saida))
print("\nSalvo em gabarito.md")
