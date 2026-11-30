# PAI 2025-26 — Programación de Aplicaciones Interactivas

**Álvaro Pérez Ramos** · Grado en Ingeniería Informática · Universidad de La Laguna

Monorepo con las 14 prácticas de la asignatura *Programación de Aplicaciones Interactivas* (curso 2025-26): de JavaScript básico a aplicaciones TypeScript con arquitectura MVC, empaquetadas con Vite y probadas con Jest y Vitest.

🌐 **Web con las prácticas desplegadas:** https://srunicornio.github.io/pai-2025-26/

> [!IMPORTANT]
> Estas prácticas son trabajo original de Álvaro Pérez Ramos, entregado y evaluado en su momento: las fechas constan en el historial de commits. Se publican como portfolio. Puedes consultarlas para aprender, pero **entregarlas, total o parcialmente, como trabajo propio en una asignatura es plagio**.

## Prácticas

| # | Práctica | Tecnologías | Código | En la web |
|---|---|---|---|---|
| P01 | Entorno de desarrollo | HTML, JavaScript, Node.js | [Código](https://github.com/SrUnicornio/pai-2025-26/tree/main/practicas/25-26-pai-p01-devenvironment-AlvaroPerezRamos) | [Cálculo de π](https://srunicornio.github.io/pai-2025-26/p01-devenvironment/computePI/) · [Bouncing balls](https://srunicornio.github.io/pai-2025-26/p01-devenvironment/bouncingBalls/) |
| P02 | Introducción a JavaScript | JavaScript, Jest | [Código](https://github.com/SrUnicornio/pai-2025-26/tree/main/practicas/25-26-pai-p02-introtojs-AlvaroPerezRamos) | — |
| P03 | Ejercicios de Exercism | JavaScript, TypeScript | [Código](https://github.com/SrUnicornio/pai-2025-26/tree/main/practicas/25-26-pai-p03-exercism-AlvaroPerezRamos) | — |
| P04 | Introducción a TypeScript | TypeScript, Jest | [Código](https://github.com/SrUnicornio/pai-2025-26/tree/main/practicas/25-26-pai-p04-introts-AlvaroPerezRamos) | — |
| P05 | Programación orientada a objetos | TypeScript, Jest | [Código](https://github.com/SrUnicornio/pai-2025-26/tree/main/practicas/25-26-pai-p05-oop-ts-AlvaroPerezRamos) | — |
| P06 | Diseño orientado a objetos | TypeScript, TypeDoc | [Código](https://github.com/SrUnicornio/pai-2025-26/tree/main/practicas/25-26-pai-p06-oodesign-AlvaroPerezRamos) | [Documentación](https://srunicornio.github.io/pai-2025-26/p06-oodesign/docs/) |
| P07 | Gráficos con Canvas | TypeScript, Canvas API | [Código](https://github.com/SrUnicornio/pai-2025-26/tree/main/practicas/25-26-pai-p07-canvas2-AlvaroPerezRamos) | [Aplicación](https://srunicornio.github.io/pai-2025-26/p07-canvas2/) · [Documentación](https://srunicornio.github.io/pai-2025-26/p07-canvas2/docs/) |
| P08 | Visualización de datos JSON | TypeScript, JSON | [Código](https://github.com/SrUnicornio/pai-2025-26/tree/main/practicas/25-26-pai-p08-json-data-visualization-AlvaroPerezRamos) | [Aplicación](https://srunicornio.github.io/pai-2025-26/p08-json-data-visualization/) · [Documentación](https://srunicornio.github.io/pai-2025-26/p08-json-data-visualization/docs/) |
| P09 | Representación de funciones | TypeScript, Canvas API | [Código](https://github.com/SrUnicornio/pai-2025-26/tree/main/practicas/25-26-pai-p09-canvasapi2-AlvaroPerezRamos) | [Aplicación](https://srunicornio.github.io/pai-2025-26/p09-canvasapi2/) · [Documentación](https://srunicornio.github.io/pai-2025-26/p09-canvasapi2/docs/) |
| P10 | MVC y eventos: tiro parabólico | TypeScript, MVC | [Código](https://github.com/SrUnicornio/pai-2025-26/tree/main/practicas/25-26-pai-p10-mvc-events-projectile-AlvaroPerezRamos) | [Aplicación](https://srunicornio.github.io/pai-2025-26/p10-projectile/) · [Documentación](https://srunicornio.github.io/pai-2025-26/p10-projectile/docs/) |
| P11 | MVC y eventos: curvas de Lissajous | TypeScript, MVC | [Código](https://github.com/SrUnicornio/pai-2025-26/tree/main/practicas/25-26-pai-p11-mvc-events-lissajous-AlvaroPerezRamos) | [Aplicación](https://srunicornio.github.io/pai-2025-26/p11-lissajous/) · [Documentación](https://srunicornio.github.io/pai-2025-26/p11-lissajous/docs/) |
| P12 | El Ahorcado | TypeScript, Vite, Jest | [Código](https://github.com/SrUnicornio/pai-2025-26/tree/main/practicas/25-26-pai-p12-hangman-ghpages-AlvaroPerezRamos) | [Aplicación](https://srunicornio.github.io/pai-2025-26/p12-hangman/) |
| P13 | Juego de cartas tipo Balatro | TypeScript, Vite, Vitest, MVC + Observer | [Código](https://github.com/SrUnicornio/pai-2025-26/tree/main/practicas/25-26-pai-p13-balatro-AlvaroPerezRamos) | [Aplicación](https://srunicornio.github.io/pai-2025-26/p13-balatro/) |
| P14 | Regla del trapecio | TypeScript, Vite, Vitest | [Código](https://github.com/SrUnicornio/pai-2025-26/tree/main/practicas/25-26-pai-p14-trapezoidalrule-AlvaroPerezRamos) | [Aplicación](https://srunicornio.github.io/pai-2025-26/p14-trapezoidalrule/) |

## Estructura

```
practicas/   Una carpeta por práctica, tal y como se entregó
portal/      Página de inicio de la web
scripts/     build-static-app.py y assemble-site.sh: componen la web
.github/     Workflow que construye y publica la web en GitHub Pages
```

## Despliegue

Cada push a `main` lanza el workflow `Publicar en GitHub Pages`:

1. Construye las prácticas con Vite (P12–P14): instala dependencias, genera la documentación con TypeDoc y hace el build con la ruta base de su subcarpeta.
2. Convierte en estáticas las prácticas que en local se servían con Express (P07–P11): compila su TypeScript y `scripts/build-static-app.py` reproduce las rutas del servidor y ajusta los enlaces a la subcarpeta. P08 descarga en el build los datos abiertos que antes pedía su servidor.
3. `scripts/assemble-site.sh` junta todos esos builds con la práctica estática (P01), la documentación de P06 y el portal en `_site/`.
4. Publica `_site/` en GitHub Pages.

Para revisar la web en local antes de subir cambios, se pueden construir las prácticas Vite en `_artifacts/site-<slug>/` y ejecutar `bash scripts/assemble-site.sh` desde la raíz.

## Licencia

Cada práctica conserva la licencia MIT de su repositorio original.
