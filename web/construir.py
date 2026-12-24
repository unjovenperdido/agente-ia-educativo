#!/usr/bin/env python3
"""Genera web/index.html (un solo archivo, funciona con doble clic) a partir de plantilla.html + nucleo.js."""
import pathlib, sys
aqui = pathlib.Path(__file__).parent
def generar() -> str:
    nucleo = (aqui / "nucleo.js").read_text(encoding="utf-8")
    assert "</script" not in nucleo.lower()
    return (aqui / "plantilla.html").read_text(encoding="utf-8").replace("/*NUCLEO*/", nucleo)
if __name__ == "__main__":
    (aqui / "index.html").write_text(generar(), encoding="utf-8")
    print("web/index.html generado", file=sys.stderr)
