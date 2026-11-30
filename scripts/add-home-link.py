#!/usr/bin/env python3
"""
Universidad de La Laguna
Escuela Superior de Ingeniería y Tecnología
Grado en Ingeniería Informática
Programación de Aplicaciones Interactivas

@file add-home-link.py
@author Álvaro Pérez Ramos <alu0101574042@ull.edu.es>
@since  November 2026
@description Añade a cada página del sitio compuesto un botón fijo que vuelve
  al portal de inicio, para no tener que salir con las flechas del navegador.
  El enlace es relativo, así que funciona en local y en GitHub Pages.

Uso (desde la raíz del monorepo, después de componer _site/):
  python3 scripts/add-home-link.py _site
"""

import sys
from pathlib import Path

# Marca para no añadir el botón dos veces si el script se ejecuta de nuevo.
HOME_LINK_MARKER = 'data-pai-home-link'

# Estilos en línea: no dependen de la hoja de estilos de cada práctica.
HOME_LINK_STYLE = (
    'position:fixed;right:16px;bottom:16px;z-index:2147483647;'
    'display:inline-flex;align-items:center;gap:6px;padding:10px 16px;'
    'border-radius:999px;background:#1E3A5F;color:#FFFFFF;'
    'font:600 14px/1 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;'
    'text-decoration:none;box-shadow:0 4px 14px rgba(15,23,42,0.25)'
)


def buildHomeLink(depth: int) -> str:
  """Construye el enlace al portal para una página a cierta profundidad.

  @param depth número de carpetas entre la página y la raíz del sitio.
  @return el HTML del botón.
  """
  homeHref = '../' * depth + 'index.html'
  return (f'<a {HOME_LINK_MARKER} href="{homeHref}" style=\'{HOME_LINK_STYLE}\''
          f' aria-label="Volver al inicio de las prácticas">'
          f'&#8592; Todas las prácticas</a>')


def addHomeLink(pagePath: Path, siteDirectory: Path) -> bool:
  """Inserta el botón antes del cierre del body de una página.

  @param pagePath página HTML del sitio.
  @param siteDirectory raíz del sitio compuesto.
  @return True si la página se ha modificado.
  """
  html = pagePath.read_text(encoding='utf-8', errors='ignore')
  closingIndex = html.lower().rfind('</body>')
  if HOME_LINK_MARKER in html or closingIndex == -1:
    return False
  depth = len(pagePath.parent.relative_to(siteDirectory).parts)
  pagePath.write_text(
      html[:closingIndex] + buildHomeLink(depth) + html[closingIndex:],
      encoding='utf-8')
  return True


def main() -> None:
  if len(sys.argv) != 2:
    sys.exit(f'Uso: {sys.argv[0]} <carpeta-del-sitio>')
  siteDirectory = Path(sys.argv[1])
  portalPath = siteDirectory / 'index.html'
  modifiedPages = sum(
      addHomeLink(pagePath, siteDirectory)
      for pagePath in siteDirectory.rglob('*.html')
      if pagePath != portalPath)
  print(f'Botón de inicio añadido a {modifiedPages} páginas')


if __name__ == '__main__':
  main()
