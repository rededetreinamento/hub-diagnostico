#!/usr/bin/env python3
"""Monta uma página HTML autônoma no visual do HUB Diagnóstico.

Uso:
  python3 montar_pagina.py conteudo.html saida.html --titulo "Título da página" [--nav]

conteudo.html traz só o miolo da página (cards, botões etc., com as classes de
assets/hub.css). O script embute o hub.css inteiro num <style>, para que o arquivo
final abra sozinho, em qualquer lugar, sem depender de outros arquivos.
Com --nav, envolve o miolo em <div id="wrap"> (coluna de 1200px) depois da barra
de navegação que já vier no conteúdo; sem --nav, envolve tudo em #wrap.
"""
import argparse, html, pathlib

AQUI = pathlib.Path(__file__).resolve().parent
CSS = (AQUI.parent / "assets" / "hub.css").read_text(encoding="utf-8")

def main():
    p = argparse.ArgumentParser()
    p.add_argument("conteudo")
    p.add_argument("saida")
    p.add_argument("--titulo", required=True)
    p.add_argument("--nav", action="store_true",
                   help="o conteúdo começa com um <div id=\"nav\">…</div> que fica fora do #wrap")
    p.add_argument("--js", help="arquivo .js opcional, embutido no fim do <body>")
    a = p.parse_args()

    corpo = pathlib.Path(a.conteudo).read_text(encoding="utf-8").strip()
    topo = ""
    if a.nav:
        fim = corpo.find("</div></div>")
        if corpo.startswith('<div id="nav"') and fim != -1:
            topo, corpo = corpo[:fim + 12], corpo[fim + 12:].strip()
    js = ""
    if a.js:
        js = "<script>\n" + pathlib.Path(a.js).read_text(encoding="utf-8") + "\n</script>\n"

    doc = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{html.escape(a.titulo)}</title>
<style>
{CSS}
</style>
</head>
<body>
{topo}
<div id="wrap">
{corpo}
</div>
<div id="status-bar"></div>
{js}</body>
</html>
"""
    pathlib.Path(a.saida).write_text(doc, encoding="utf-8")
    print(f"ok: {a.saida} ({len(doc)//1024} KB)")

if __name__ == "__main__":
    main()
