#!/usr/bin/env python3
"""Genera Tutor/indice.md a partir de las Notas del curso.

Para cada unidad (carpeta Notas/NN_*) lista sus secciones (número y título,
tomados del primer encabezado "# N.M Título" de cada archivo) y, debajo de
cada sección, sus ejercicios ("### Ejercicio N.M: Título"), con enlaces
absolutos al repositorio en GitHub.

Uso:
    python3 Tutor/generar_indice.py [--base URL] [--salida ARCHIVO]

Solo usa la biblioteca estándar. Se puede volver a correr cada vez que cambien
las Notas: la salida no depende de la fecha ni del sistema.
"""

import argparse
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
NOTAS = RAIZ / "Notas"
BASE = "https://github.com/python-unsam/programacion1/blob/main"

RE_UNIDAD = re.compile(r"^#\s+(\d+)\.\s+(.+?)\s*$")
RE_SECCION = re.compile(r"^#\s+(\d+)\.(\d+)\s+(.+?)\s*$")
RE_EJERCICIO = re.compile(r"^#{2,4}\s*Ejercicio\s+(\d+)\.(\d+)([a-z]?)\s*[:.]?\s*(.*?)\s*$")
RE_ENCABEZADO = re.compile(r"^(#{1,6})\s+(.+?)\s*#*\s*$")


def lineas_fuera_de_codigo(texto):
    """Devuelve las líneas que no están dentro de bloques de código cercados."""
    dentro = False
    marca = ""
    for linea in texto.splitlines():
        s = linea.strip()
        if not dentro and (s.startswith("```") or s.startswith("~~~")):
            dentro, marca = True, s[:3]
            continue
        if dentro:
            if s.startswith(marca):
                dentro = False
            continue
        yield linea


def titulo_legible(titulo):
    """Texto de un encabezado para mostrar en el índice, con los espacios normalizados."""
    return " ".join(texto_visible(titulo).split())


def texto_visible(titulo):
    """Aproxima el texto que GitHub muestra en un encabezado (sin marcas de formato)."""
    titulo = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", titulo)  # enlaces e imágenes
    partes = re.split(r"(`[^`]*`)", titulo)
    salida = []
    for parte in partes:
        if parte.startswith("`") and parte.endswith("`") and len(parte) > 1:
            salida.append(parte[1:-1])  # el código se muestra tal cual
        else:
            parte = parte.replace("*", "")
            parte = re.sub(r"(?<![\w])_+|_+(?![\w])", "", parte)  # _énfasis_
            salida.append(parte)
    return "".join(salida).strip()


def ancla_github(titulo, usadas):
    """Calcula el ancla que GitHub asigna a un encabezado, con sufijos -1, -2 si se repite."""
    slug = texto_visible(titulo).lower()
    slug = re.sub(r"[^\w\- ]", "", slug)
    slug = slug.replace(" ", "-")
    if slug in usadas:
        usadas[slug] += 1
        return f"{slug}-{usadas[slug]}"
    usadas[slug] = 0
    return slug


def _codificar(texto):
    """Codifica solo lo que rompería un enlace Markdown; deja las tildes legibles."""
    return texto.replace("%", "%25").replace(" ", "%20").replace("(", "%28").replace(")", "%29")


def url(ruta, ancla=None):
    u = f"{BASE}/{_codificar(ruta.relative_to(RAIZ).as_posix())}"
    if ancla:
        u += "#" + _codificar(ancla)
    return u


def leer_seccion(ruta, avisos):
    texto = ruta.read_text(encoding="utf-8")
    usadas = {}
    seccion = None
    ejercicios = []
    for linea in lineas_fuera_de_codigo(texto):
        m = RE_ENCABEZADO.match(linea)
        if not m:
            continue
        titulo = m.group(2)
        ancla = ancla_github(titulo, usadas)
        if seccion is None and len(m.group(1)) == 1:
            ms = RE_SECCION.match(linea)
            if ms:
                seccion = (int(ms.group(1)), int(ms.group(2)), ms.group(3))
                continue
        me = RE_EJERCICIO.match(linea)
        if me:
            numero = f"{me.group(1)}.{me.group(2)}{me.group(3)}"
            ejercicios.append((int(me.group(1)), numero, me.group(4).rstrip(".").strip(), ancla))
    if seccion is None:
        avisos.append(f"{ruta.relative_to(RAIZ)}: no tiene un encabezado '# N.M Título'")
    return seccion, ejercicios


def generar():
    avisos = []
    salida = [
        "# Índice de la guía de Programación 1",
        "",
        "Generado por `Tutor/generar_indice.py` a partir de las Notas del repositorio. No editar a mano:",
        "si cambian las Notas, volver a correr `python3 Tutor/generar_indice.py`.",
        "",
        "Cada unidad lista sus secciones y, debajo de cada sección, sus ejercicios.",
    ]
    vistos = {}
    total_ejercicios = 0
    for carpeta in sorted(p for p in NOTAS.iterdir() if p.is_dir() and re.match(r"\d\d_", p.name)):
        nro_carpeta = int(carpeta.name[:2])
        resumen = carpeta / "00_Resumen.md"
        titulo_unidad = carpeta.name
        if resumen.exists():
            for linea in lineas_fuera_de_codigo(resumen.read_text(encoding="utf-8")):
                mu = RE_UNIDAD.match(linea)
                if mu:
                    titulo_unidad = mu.group(2)
                    if int(mu.group(1)) != nro_carpeta:
                        avisos.append(f"{resumen.relative_to(RAIZ)}: la unidad dice {mu.group(1)} pero la carpeta es {nro_carpeta}")
                    break
        salida += ["", f"## Unidad {nro_carpeta}. {titulo_unidad}", "", f"Resumen: {url(resumen)}", ""]
        for archivo in sorted(carpeta.glob("[0-9][0-9]_*.md")):
            if archivo.name.startswith("00_"):
                continue
            seccion, ejercicios = leer_seccion(archivo, avisos)
            if seccion:
                u, s, titulo = seccion
                if u != nro_carpeta:
                    avisos.append(f"{archivo.relative_to(RAIZ)}: la sección {u}.{s} no corresponde a la unidad {nro_carpeta}")
                salida.append(f"- [{u}.{s} {titulo_legible(titulo)}]({url(archivo)})")
            else:
                salida.append(f"- [{archivo.stem}]({url(archivo)})")
            for unidad_ej, numero, titulo, ancla in ejercicios:
                total_ejercicios += 1
                if unidad_ej != nro_carpeta:
                    avisos.append(f"{archivo.relative_to(RAIZ)}: el Ejercicio {numero} no corresponde a la unidad {nro_carpeta}")
                if numero in vistos:
                    avisos.append(f"{archivo.relative_to(RAIZ)}: el Ejercicio {numero} está repetido (también en {vistos[numero]})")
                vistos[numero] = archivo.relative_to(RAIZ)
                salida.append(f"  - [Ejercicio {numero}: {titulo_legible(titulo)}]({url(archivo, ancla)})")
    return "\n".join(salida) + "\n", avisos, total_ejercicios


def main():
    global BASE
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--base", default=BASE, help=f"URL base de los enlaces (por omisión: {BASE})")
    parser.add_argument("--salida", default=str(RAIZ / "Tutor" / "indice.md"), help="archivo a escribir (por omisión: Tutor/indice.md)")
    args = parser.parse_args()
    BASE = args.base.rstrip("/")
    texto, avisos, total = generar()
    Path(args.salida).write_text(texto, encoding="utf-8")
    for aviso in avisos:
        print("AVISO:", aviso, file=sys.stderr)
    print(f"Escribí {args.salida} ({total} ejercicios).", file=sys.stderr)


if __name__ == "__main__":
    main()
