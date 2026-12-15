#!/usr/bin/env python3
"""Escada das 11 perguntas (0 a 10): ferramenta de pensamento inspirada no vídeo das 10 dimensões.

Uso:
  python3 kit/dimensoes.py "mudar de emprego"                 # pergunta uma a uma e grava saida/<tema>.md
  python3 kit/dimensoes.py "mudar de emprego" --respostas r.json   # sem perguntar (r.json = lista de 11 textos)
  python3 kit/dimensoes.py --perguntas                        # só mostra as perguntas

É metáfora de pensamento, não física. Só lê kit/perguntas.json. Sem internet, sem API.
"""
import argparse
import json
import re
import sys
import unicodedata
from datetime import date
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
ARQ = Path(__file__).with_name("perguntas.json")


def carregar(caminho=ARQ):
    return json.loads(Path(caminho).read_text(encoding="utf-8"))


def slug(texto):
    t = unicodedata.normalize("NFKD", texto).encode("ascii", "ignore").decode()
    t = re.sub(r"[^a-zA-Z0-9]+", "-", t).strip("-").lower()
    return t or "tema"


def montar(tema, respostas, dados=None, hoje=None):
    """Devolve (markdown, em_branco). `respostas` é uma lista com um texto por pergunta (0 a 10)."""
    dados = dados or carregar()
    perguntas = dados["perguntas"]
    if len(respostas) != len(perguntas):
        raise ValueError(f"esperava {len(perguntas)} respostas, vieram {len(respostas)}")
    hoje = hoje or date.today().isoformat()
    linhas = [f"# Escada das 11 perguntas: {tema}", "", f"Data: {hoje}", "", f"> {dados['aviso']}", ""]
    em_branco = []
    for p, r in zip(perguntas, respostas):
        r = (r or "").strip()
        if not r:
            em_branco.append(p["n"])
            r = "(em branco)"
        linhas += [f"## {p['n']}. {p['nome']}", "", f"**{p['pergunta']}**", "", r, ""]
    passo = (respostas[-1] or "").strip()
    linhas += ["---", "", "## Resumo"]
    linhas += [f"- Fato: {(respostas[0] or '(em branco)').strip()}"]
    linhas += [f"- Próximo passo (24 h): {passo or '(em branco)'}"]
    if em_branco:
        linhas += ["", f"Atenção: {len(em_branco)} pergunta(s) em branco: " + ", ".join(str(n) for n in em_branco) + "."]
    if not passo:
        linhas += ["", "Sem próximo passo, a análise não terminou: volte à pergunta 10."]
    return "\n".join(linhas) + "\n", em_branco


def perguntar(dados, entrada=input, saida=print):
    saida(f"\n{dados['titulo']}\n{dados['aviso']}\n")
    respostas = []
    for p in dados["perguntas"]:
        saida(f"\n[{p['n']}] {p['nome']}: {p['pergunta']}\n    dica: {p['dica']}")
        respostas.append(entrada("    > ").strip())
    return respostas


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("tema", nargs="?")
    ap.add_argument("--respostas")
    ap.add_argument("--perguntas", action="store_true")
    ap.add_argument("--saida", default=str(RAIZ / "saida"))
    a = ap.parse_args(argv)
    dados = carregar()
    if a.perguntas:
        for p in dados["perguntas"]:
            print(f"{p['n']:>2}. {p['nome']}: {p['pergunta']}")
        return 0
    if not a.tema:
        ap.print_usage(sys.stderr)
        return 2
    if a.respostas:
        respostas = json.loads(Path(a.respostas).read_text(encoding="utf-8"))
    else:
        respostas = perguntar(dados)
    try:
        md, em_branco = montar(a.tema, respostas, dados)
    except ValueError as e:
        print(e, file=sys.stderr)
        return 2
    Path(a.saida).mkdir(parents=True, exist_ok=True)
    destino = Path(a.saida) / f"{slug(a.tema)}.md"
    destino.write_text(md, encoding="utf-8")
    print(f"gravado: {destino}")
    return 1 if (10 in em_branco) else 0


if __name__ == "__main__":
    sys.exit(main())
