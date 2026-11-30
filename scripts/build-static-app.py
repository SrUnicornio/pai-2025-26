#!/usr/bin/env python3
"""
Universidad de La Laguna
Escuela Superior de Ingeniería y Tecnología
Grado en Ingeniería Informática
Programación de Aplicaciones Interactivas

@file build-static-app.py
@author Álvaro Pérez Ramos <alu0101574042@ull.edu.es>
@since  November 2026
@description Convierte en sitio estático una práctica que en local se sirve
  con un servidor Express (P07–P11). Reproduce las rutas del servidor
  copiando cada carpeta en el punto donde Express la monta y reescribe los
  enlaces absolutos ("/x") y los "../" que suben por encima de la raíz,
  para que la práctica funcione dentro de una subcarpeta de GitHub Pages.

Uso (desde la raíz del monorepo):
  python3 scripts/build-static-app.py <slug> <carpeta-de-salida> [ruta-base]

  ruta-base es la ruta pública de la práctica (p. ej. /pai-2025-26/p09-canvasapi2/).
  Se usa para las llamadas fetch('/...') del JavaScript, que se resuelven
  respecto a la página y no al script. Por defecto, "./".
"""

import posixpath
import re
import shutil
import sys
from pathlib import Path

PRACTICES_DIRECTORY = Path('practicas')

# Montajes de cada práctica en el mismo orden que sus app.use(express.static).
# Express devuelve la primera coincidencia, así que el primero tiene prioridad.
#   (ruta pública, carpeta dentro de la práctica)
MOUNTS_BY_SLUG = {
    'p07-canvas2': (
        '25-26-pai-p07-canvas2-AlvaroPerezRamos', [
            ('/', 'web-server'),
            ('/src', 'src'),
            ('/', 'src/home-work/shapes'),
            ('/', 'src/evaluation-session/restangles'),
            ('/docs', 'docs'),
        ], 'server.html'),
    'p08-json-data-visualization': (
        '25-26-pai-p08-json-data-visualization-AlvaroPerezRamos', [
            ('/', 'read-JSON-app/www'),
            ('/docs', 'docs'),
        ], 'index.html'),
    'p09-canvasapi2': (
        '25-26-pai-p09-canvasapi2-AlvaroPerezRamos', [
            ('/', 'public'),
            ('/', 'dist'),
            ('/', 'src/exercises'),
            ('/', 'src/exercises/home-work/uml'),
            ('/docs', 'src/exercises/home-work/docs'),
            ('/', 'src/exercises/home-work/function-rendering'),
            ('/', 'src/exercises/evaluation/ej2'),
        ], 'index.html'),
    'p10-projectile': (
        '25-26-pai-p10-mvc-events-projectile-AlvaroPerezRamos', [
            ('/', 'public'),
            ('/', 'dist'),
            ('/', 'src/exercises'),
            ('/', 'src/exercises/home-work/uml'),
            ('/', 'src/exercises/home-work/projectile-animation'),
            ('/docs', 'src/exercises/home-work/docs'),
            ('/evaluation',
             'src/exercises/evaluation-exercise1-title/browniano-movement'),
            ('/bouncing', 'src/exercises/bouncing-ball-animation-example'),
        ], 'index.html'),
    'p11-lissajous': (
        '25-26-pai-p11-mvc-events-lissajous-AlvaroPerezRamos', [
            ('/', 'public'),
            ('/', 'dist'),
            ('/', 'src/exercises'),
            ('/', 'src/exercises/home-work/uml'),
            ('/', 'src/exercises/home-work/lissajous'),
            ('/docs', 'src/exercises/home-work/docs'),
            ('/evaluation', 'src/exercises/evaluation-exercise1-title'),
        ], 'index.html'),
}

# Ficheros que no se publican: código fuente, tests y configuración.
EXCLUDED_SUFFIXES = ('.ts', '.map')
EXCLUDED_NAMES = {'tsconfig.json', 'node_modules'}

# Llamadas fetch con ruta absoluta en el JavaScript, p. ej. fetch('/x.mmd').
ABSOLUTE_FETCH_PATTERN = re.compile(r"""fetch\((['"`])/(?!/)""")

# Atributos src/href con su valor entre comillas.
URL_ATTRIBUTE_PATTERN = re.compile(r'''\b(src|href)=(["'])([^"']*)\2''')


def copyMount(sourceDirectory: Path, targetDirectory: Path) -> None:
  """Copia una carpeta montada, sin código fuente ni configuración.

  @param sourceDirectory carpeta de la práctica que Express sirve.
  @param targetDirectory carpeta del sitio donde queda publicada.
  """
  for sourcePath in sourceDirectory.rglob('*'):
    relativeParts = sourcePath.relative_to(sourceDirectory).parts
    if any(part in EXCLUDED_NAMES for part in relativeParts):
      continue
    if sourcePath.is_dir() or sourcePath.name.endswith(EXCLUDED_SUFFIXES):
      continue
    targetPath = targetDirectory.joinpath(*relativeParts)
    targetPath.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(sourcePath, targetPath)


def rewriteUrl(url: str, pageDirectory: str) -> str:
  """Convierte una URL de la práctica en una relativa a la página.

  Resuelve la URL como lo hace el navegador en la raíz del servidor local
  (los "../" no pasan de "/") y la vuelve a expresar de forma relativa,
  que funciona igual dentro de una subcarpeta de GitHub Pages.

  @param url valor original del atributo src o href.
  @param pageDirectory carpeta pública de la página, p. ej. "/evaluation".
  @return la URL reescrita, o la original si es externa o un ancla.
  """
  if not url or re.match(r'^([a-z]+:|#|//)', url, re.IGNORECASE):
    return url
  path, suffix = re.match(r'([^?#]*)(.*)', url).groups()
  if not path:
    return url
  absolutePath = path if path.startswith('/') \
      else posixpath.join(pageDirectory, path)
  # normpath deja "/.." en "/": es lo que hace el navegador en la raíz.
  normalizedPath = '/' + posixpath.normpath(absolutePath).lstrip('/')
  relativePath = posixpath.relpath(normalizedPath, pageDirectory)
  if path.endswith('/') and not relativePath.endswith('/'):
    relativePath += '/'
  return relativePath + suffix


def rewritePage(pagePath: Path, siteDirectory: Path) -> None:
  """Reescribe los src y href de una página HTML del sitio.

  @param pagePath página que se reescribe.
  @param siteDirectory raíz del sitio de la práctica.
  """
  pageDirectory = '/' + pagePath.parent.relative_to(siteDirectory).as_posix()
  pageDirectory = posixpath.normpath(pageDirectory)
  html = pagePath.read_text(encoding='utf-8')

  def replaceMatch(match: re.Match) -> str:
    attribute, quote, url = match.groups()
    return f'{attribute}={quote}{rewriteUrl(url, pageDirectory)}{quote}'

  pagePath.write_text(URL_ATTRIBUTE_PATTERN.sub(replaceMatch, html),
                      encoding='utf-8')


def rewriteScriptFetches(scriptPath: Path, basePath: str) -> None:
  """Antepone la ruta base a los fetch('/...') de un script.

  @param scriptPath fichero JavaScript del sitio.
  @param basePath ruta pública de la práctica, terminada en "/".
  """
  code = scriptPath.read_text(encoding='utf-8', errors='ignore')
  rewrittenCode = ABSOLUTE_FETCH_PATTERN.sub(
      lambda match: f'fetch({match.group(1)}{basePath}', code)
  if rewrittenCode != code:
    scriptPath.write_text(rewrittenCode, encoding='utf-8')


def main() -> None:
  if len(sys.argv) not in (3, 4) or sys.argv[1] not in MOUNTS_BY_SLUG:
    sys.exit(f'Uso: {sys.argv[0]} <{"|".join(MOUNTS_BY_SLUG)}> <salida> [base]')
  slug, outputDirectory = sys.argv[1], Path(sys.argv[2])
  basePath = sys.argv[3] if len(sys.argv) == 4 else './'
  if not basePath.endswith('/'):
    basePath += '/'

  practiceName, mounts, rootPage = MOUNTS_BY_SLUG[slug]
  practiceDirectory = PRACTICES_DIRECTORY / practiceName

  shutil.rmtree(outputDirectory, ignore_errors=True)
  outputDirectory.mkdir(parents=True)
  # Se copia de menor a mayor prioridad: lo último en copiarse prevalece.
  for publicPath, mountedFolder in reversed(mounts):
    sourceDirectory = practiceDirectory / mountedFolder
    if not sourceDirectory.is_dir():
      sys.exit(f'ERROR: no existe {sourceDirectory}')
    copyMount(sourceDirectory, outputDirectory / publicPath.lstrip('/'))

  indexPath = outputDirectory / 'index.html'
  if rootPage != 'index.html':
    shutil.copy2(outputDirectory / rootPage, indexPath)
  if not indexPath.is_file():
    sys.exit(f'ERROR: {slug} no tiene página de inicio')

  for pagePath in outputDirectory.rglob('*.html'):
    rewritePage(pagePath, outputDirectory)

  for scriptPath in outputDirectory.rglob('*.js'):
    rewriteScriptFetches(scriptPath, basePath)

  # P08 pedía los datos a la ruta /data del servidor; en estático se leen
  # de data.json, que el workflow descarga antes de llamar a este script.
  if slug == 'p08-json-data-visualization':
    clientPath = outputDirectory / 'read-json.js'
    clientPath.write_text(
        clientPath.read_text(encoding='utf-8').replace(
            f"fetch('{basePath}data')", f"fetch('{basePath}data.json')"),
        encoding='utf-8')
  print(f'  app   → /{slug}/')


if __name__ == '__main__':
  main()
