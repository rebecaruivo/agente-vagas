#!/usr/bin/env python3
"""Reaproveita currículos já gerados quando a vaga nova pede competências parecidas.

Uso:
  python3 scripts/reaproveitar.py indexar
      Lê candidaturas/*/curriculo.json e grava curriculos/indice.json.
  python3 scripts/reaproveitar.py sugerir candidaturas/<vaga>/vaga.md --idioma pt|en --formatura AAAA [--copiar]
      Compara as palavras-chave da vaga ("## Palavras-chave", separadas por · ou ,)
      com o texto de cada currículo compatível e decide:
        >= 80%  REAPROVEITAR  (com --copiar, copia curriculo.json e o PDF para a pasta da vaga)
        60-79%  ADAPTAR       (copie o curriculo.json mais parecido e ajuste só resumo e competências)
        < 60%   NOVO          (gere do zero)
Travas: só compara currículos com o MESMO idioma e ano de formatura. Regras extras de datas ficam no perfil (ver AGENTS.md).
Nunca adiciona competências: a checagem contra o perfil-mestre continua obrigatória (AGENTS.md).
"""
import argparse, json, re, shutil, sys, unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CAND = ROOT / "candidaturas"
INDICE = ROOT / "curriculos" / "indice.json"
def _pdf():
    cfg = ROOT / "perfil" / "config.json"
    try:
        return json.loads(cfg.read_text(encoding="utf-8"))["arquivo_cv"]
    except Exception:
        return "Curriculo.pdf"
PDF = _pdf()


def norm(s):
    s = unicodedata.normalize("NFKD", s.lower())
    return "".join(c for c in s if not unicodedata.combining(c))


def _entradas(cv):
    """Devolve (título, data) de cada experiência, no formato novo (sections/items) ou no antigo (secoes)."""
    for sec in cv.get("sections", []):
        for it in sec.get("items", []):
            if "head" in it:
                yield it["head"], it.get("date", "")
    for sec in cv.get("secoes", []):
        for ent in (sec[1] if isinstance(sec, list) and len(sec) > 1 else []):
            if isinstance(ent, list) and len(ent) > 1:
                yield ent[0], ent[1]


def meta(cv):
    """Idioma, ano de formatura e data de início da experiência marcada em perfil/config.json (opcional)."""
    txt = norm(json.dumps(cv, ensure_ascii=False))
    en = bool(cv.get("en")) or any(s.get("title") in ("Summary", "Experience", "Skills") for s in cv.get("sections", []))
    form = ""
    for h, d in _entradas(cv):
        if re.search(r"(bacharel|b\.sc|graduacao|degree|tecnolog|licenciatura)", norm(h)):
            form = d
    form = form or cv.get("formacao", "")
    m = re.findall(r"(20\d\d)", form)
    ano = m[-1] if m else "?"
    return {"idioma": "en" if en else "pt", "formatura": ano, "base": cv.get("base", "")}


def indexar():
    itens = []
    for p in sorted(CAND.glob("*/curriculo.json")):
        try:
            cv = json.loads(p.read_text(encoding="utf-8"))
        except Exception as e:
            print(f"ignorado {p}: {e}", file=sys.stderr)
            continue
        m = meta(cv)
        m.update(pasta=str(p.parent.relative_to(ROOT)), tem_pdf=(p.parent / PDF).exists(),
                 texto=norm(json.dumps(cv, ensure_ascii=False)))
        itens.append(m)
    INDICE.parent.mkdir(exist_ok=True)
    INDICE.write_text(json.dumps(itens, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{len(itens)} currículos indexados em {INDICE.relative_to(ROOT)}")


def palavras(vaga_md):
    t = Path(vaga_md).read_text(encoding="utf-8")
    m = re.search(r"##\s*Palavras-chave\s*\n+(.+)", t)
    if not m:
        sys.exit("vaga.md sem a seção '## Palavras-chave' (uma linha, separada por · ou ,)")
    return [norm(k).strip() for k in re.split(r"[·,;]", m.group(1)) if k.strip()]


def sugerir(a):
    if not INDICE.exists():
        indexar()
    itens = json.loads(INDICE.read_text(encoding="utf-8"))
    kws = palavras(a.vaga)
    destino = Path(a.vaga).resolve().parent
    res = []
    for it in itens:
        if (it["idioma"], it["formatura"]) != (a.idioma, a.formatura):
            continue
        if (ROOT / it["pasta"]).resolve() == destino:
            continue
        hit = [k for k in kws if k in it["texto"]]
        res.append((len(hit) / len(kws), it, [k for k in kws if k not in hit]))
    res.sort(key=lambda r: -r[0])
    print(f"Vaga: {len(kws)} palavras-chave · filtro {a.idioma}/{a.formatura} · {len(res)} compatíveis")
    for cob, it, falta in res[:5]:
        print(f"  {cob:4.0%}  {it['pasta']}  (falta: {', '.join(falta) or '—'})")
    if not res:
        print("DECISÃO: NOVO (nenhum currículo compatível)"); return
    cob, it, falta = res[0]
    if cob >= 0.8:
        print(f"DECISÃO: REAPROVEITAR {it['pasta']}")
        if a.copiar:
            src = ROOT / it["pasta"]
            shutil.copy(src / "curriculo.json", destino / "curriculo.json")
            if it["tem_pdf"]:
                shutil.copy(src / PDF, destino / PDF)
            (destino / "REAPROVEITADO.txt").write_text(f"Currículo reaproveitado de {it['pasta']} ({cob:.0%} de cobertura).\nFalta: {', '.join(falta) or '—'}\n", encoding="utf-8")
            print(f"copiado para {destino.relative_to(ROOT)}")
    elif cob >= 0.6:
        print(f"DECISÃO: ADAPTAR a partir de {it['pasta']} — mexer só no resumo e nas competências (só o que está no perfil-mestre)")
    else:
        print("DECISÃO: NOVO")


ap = argparse.ArgumentParser()
sp = ap.add_subparsers(dest="cmd", required=True)
sp.add_parser("indexar")
s = sp.add_parser("sugerir")
s.add_argument("vaga"); s.add_argument("--idioma", required=True, choices=["pt", "en"])
s.add_argument("--formatura", required=True, help="ano de formatura usado no currículo (ex.: 2027)")
s.add_argument("--copiar", action="store_true")
a = ap.parse_args()
indexar() if a.cmd == "indexar" else sugerir(a)
