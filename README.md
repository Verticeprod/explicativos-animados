# Explicativos animados en español (plantillas HTML para HyperFrames)

Cuatro plantillas para hacer **videos explicativos animados en español** con código: se escriben los textos, se eligen los colores y sale un MP4 en horizontal o vertical. Todo es HTML y canvas, renderizado con [HyperFrames](https://hyperframes.heygen.com), sin After Effects ni plantillas de pago.

| Planeta (estilo Kurzgesagt) | Collage de escritorio (estilo Vox) |
|---|---|
| ![Explicador planeta](docs/explicador-planeta.gif) | ![Collage Vox](docs/collage-vox.gif) |
| **Pizarra dibujada a mano** | **Tipografía cinética** |
| ![Pizarra](docs/pizarra.gif) | ![Tipografía cinética](docs/tipografia-cinetica.gif) |

Página con las demos en video y la guía paso a paso: `[a confirmar: verticeprod.com/herramientas/explicativos-animados/]`

## Qué trae

| Plantilla | Para qué sirve |
|---|---|
| `explicador-planeta` | Qué hay dentro de algo, partes de un sistema, niveles y escalas, narración tranquila |
| `collage-vox` | Documental con capturas o fotos reales unidas por una línea roja, como un tablero de investigación |
| `pizarra` | Un proceso paso a paso: se escribe una frase y se dibuja lo que nombra |
| `tipografia-cinetica` | Ganchos, listas y frases fuertes, una página por momento (funciona muy bien en vertical para reels) |

Las cuatro **funcionan en español de verdad**:
- **Fuentes latinas** con tildes, ñ, ¿ y ¡.
- Los textos largos **cortan entre palabras**, no al medio de una con tilde.
- Las variables y los textos de ejemplo vienen **en español**.

## Requisitos

- [Node.js](https://nodejs.org/) 22 o más nuevo y Chrome (HyperFrames lo usa para renderizar).
- Python 3 (solo para crear el proyecto; no usa paquetes externos).

## Uso

```bash
python3 nueva.py                                              # lista las plantillas
python3 nueva.py pizarra mi-video                             # 1920×1080
python3 nueva.py tipografia-cinetica mi-reel --vertical       # 1080×1920, para reels
cd mi-video
npm run dev       # vista previa en el navegador, con el panel de variables
npm run check     # revisa la composición
npm run render    # exporta el MP4
```

- **Textos, colores, imágenes e íconos** son variables: se cambian en el panel de la vista previa o en `data-composition-variables` dentro de `index.html`.
- **Los momentos** (cuándo aparece cada cosa) están en el bloque `clip-spec` de `index.html`, en segundos (`"at"`). Para cortar al ritmo de una canción, pon ahí los tiempos de los pulsos.
- **Fuentes de una marca:** en `assets/clip/fuentes-es.js` se cambia qué archivo usa cada familia (por ejemplo, `CLIP.FACES['PuHui-Heavy'] = ['MiMarca-ExtraBold.woff']`), copiando el `.woff` a `assets/fonts/`.
- Cada proyecto lleva su propia copia del motor y de las fuentes: no depende de esta carpeta después de creado.

Probado con HyperFrames 0.9.33: `check` sin errores, horizontal y vertical, y un render de 10 s en unos 16 s.

## Cómo funciona

Cada plantilla es una **gramática**: un estilo completo con sus reglas de cámara, ritmo y tipografía, que dibuja en un canvas a partir de un `clip-spec` en JSON (qué aparece y en qué segundo). Un adaptador pequeño (`motor/om-hf.js`) conecta ese motor con la línea de tiempo pausada de HyperFrames, así que cada cuadro es una función del tiempo y dos renders salen iguales.

## Créditos y licencias

- **Motor de gramáticas:** de [huashu-motion](https://github.com/alchaincyf/huashu-motion) (que lo tomó de huashu-art-motion), MIT, © Huashu. Ver `motor/LICENSE` y `motor/NOTICE.md`, que detalla lo que se cambió: adaptador a HyperFrames, fuentes latinas, corte de palabras en español, compatibilidad con `hyperframes check`, y quitar el personaje del autor (no tiene licencia de uso) y la plantilla que lo usaba.
- **Fuentes:** Poppins, Kalam, Caveat, Inter y Roboto Condensed, SIL Open Font License 1.1 (`fuentes/OFL.txt` y `fuentes/LICENSES.md`).
- **Adaptación al español, plantillas y `nueva.py`:** MIT (`LICENSE`).

Hecho por **Nico Amaya Garcés · Vértice Producciones · Chile**.

## Contacto

Vértice Producciones · contacto@verticeprod.com · https://verticeprod.com/
