"""
Agregador de postmortems -> lessons.md

Recorre postmortems/*.md, parsea el front matter YAML de cada uno y genera
lessons.md con: indice, advertencias transferibles, lecciones por dominio y
conteo de objetivos. NO editar lessons.md a mano.

Uso:  python build_lessons.py
"""
import os
import glob

try:
    import yaml
except ImportError:
    import subprocess, sys
    print("pyyaml no encontrado — instalando...")
    subprocess.check_call([sys.executable, "-m", "pip", "install", "pyyaml"])
    import yaml

ROOT = os.path.dirname(os.path.abspath(__file__))
PM_DIR = os.path.join(ROOT, "postmortems")
OUT = os.path.join(ROOT, "lessons.md")


def parse_front_matter(path):
    """Devuelve el dict YAML del front matter (--- ... ---) o None si no hay."""
    with open(path, encoding="utf-8") as f:
        text = f.read()
    if not text.lstrip().startswith("---"):
        return None
    body = text.lstrip()
    end = body.find("\n---", 3)
    if end == -1:
        return None
    fm = body[3:end].strip()
    try:
        data = yaml.safe_load(fm)
        return data if isinstance(data, dict) else None
    except yaml.YAMLError as e:
        print(f"  ! YAML invalido en {os.path.basename(path)}: {e}")
        return None


def as_list(v):
    if v is None:
        return []
    return v if isinstance(v, list) else [v]


def main():
    files = sorted(glob.glob(os.path.join(PM_DIR, "*.md")))
    pms = []
    for fp in files:
        fm = parse_front_matter(fp)
        if fm is None:
            print(f"  (sin front matter, ignorado: {os.path.basename(fp)})")
            continue
        fm["_file"] = os.path.relpath(fp, ROOT).replace("\\", "/")
        pms.append(fm)

    out = []
    out.append("<!-- AUTOGENERADO por build_lessons.py — NO EDITAR A MANO -->")
    out.append("# 🪦 Lecciones del Idea Graveyard\n")
    out.append(f"_{len(pms)} idea(s) enterrada(s). Regenerá con `python build_lessons.py`._\n")

    # 1) Tabla indice
    out.append("## Índice\n")
    out.append("| Proyecto | Fecha | Dominio | Causa de muerte | Métrica |")
    out.append("|----------|-------|---------|-----------------|---------|")
    for pm in sorted(pms, key=lambda x: str(x.get("date_closed", ""))):
        proj = f"[{pm.get('project','?')}]({pm['_file']})"
        dom = ", ".join(as_list(pm.get("domain")))
        out.append(f"| {proj} | {pm.get('date_closed','?')} | {dom} | "
                   f"{pm.get('cause_of_death','?')} | {pm.get('metric_that_killed_it','?')} |")
    out.append("")

    # 2) Advertencias transferibles (todas juntas)
    out.append("## ⚠️ Advertencias transferibles\n")
    any_w = False
    for pm in sorted(pms, key=lambda x: str(x.get("date_closed", ""))):
        ws = as_list(pm.get("transferable_warnings"))
        for w in ws:
            any_w = True
            out.append(f"- {w}  \n  ↳ _{pm.get('project','?')} ({pm.get('date_closed','?')})_")
    if not any_w:
        out.append("_(ninguna registrada todavía)_")
    out.append("")

    # 3) Lecciones por dominio
    out.append("## 📚 Lecciones por dominio\n")
    by_domain = {}
    for pm in pms:
        for dom in as_list(pm.get("domain")) or ["(sin dominio)"]:
            by_domain.setdefault(dom, [])
            for les in as_list(pm.get("key_lessons")):
                by_domain[dom].append((les, pm.get("project", "?")))
    for dom in sorted(by_domain):
        out.append(f"### {dom}")
        seen = set()
        for les, proj in by_domain[dom]:
            key = les.strip().lower()
            if key in seen:
                continue
            seen.add(key)
            out.append(f"- {les}  _({proj})_")
        out.append("")

    # 4) Conteo de objetivos
    out.append("## 🎯 ¿Qué me suele mover? (objective_was)\n")
    counts = {}
    for pm in pms:
        for obj in as_list(pm.get("objective_was")):
            counts[obj] = counts.get(obj, 0) + 1
    if counts:
        for obj, c in sorted(counts.items(), key=lambda x: -x[1]):
            bar = "█" * c
            out.append(f"- **{obj}**: {c} {bar}")
        out.append("\n_(útil para ver si lo que me mueve —money/brand/learning/fun— se cumple "
                   "o si arranco proyectos por una razón y los cierro por otra.)_")
    else:
        out.append("_(sin datos)_")
    out.append("")

    with open(OUT, "w", encoding="utf-8") as f:
        f.write("\n".join(out))
    print(f"OK -> {OUT}  ({len(pms)} postmortem(s))")


if __name__ == "__main__":
    main()
