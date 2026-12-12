#!/usr/bin/env python3
"""nueva.py — crea un proyecto de HyperFrames (0.9.33) desde una plantilla de gramática (motor de huashu-motion, MIT).

Uso:
  python3 -I nueva.py                                   # lista las plantillas
  python3 -I nueva.py <plantilla> <carpeta> [--vertical] [--duracion S]

  <plantilla>   explicador-planeta | collage-vox | pizarra | tipografia-cinetica
  --vertical    1080×1920 (las gramáticas se reacomodan solas); por defecto 1920×1080
  --duracion S  largo del video; los momentos («at» del clip-spec) se editan a mano en index.html

Después, en la carpeta: npm run dev (vista previa), npm run check, npm run render.
Textos, colores e imágenes son variables de la composición (panel Variables o data-composition-variables).
El motor y las fuentes quedan copiados dentro del proyecto (assets/clip, assets/fonts): el proyecto no depende de esta carpeta.
"""
import json
import os
import shutil
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
MOTOR = os.path.join(AQUI, "motor")
FUENTES = os.path.join(AQUI, "fuentes")
PLANTILLAS = os.path.join(AQUI, "plantillas")
HF = "0.9.33"
LIBS = ["util", "paint", "kit", "motion", "camera", "diagram", "typo", "chart", "ui", "collage", "toon"]

SVG_MUESTRA = """<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="800" viewBox="0 0 1200 800">
<rect width="1200" height="800" fill="{fondo}"/>
<rect x="60" y="60" width="1080" height="680" fill="none" stroke="#00000033" stroke-width="6" stroke-dasharray="24 16"/>
<text x="600" y="380" font-family="Helvetica, Arial, sans-serif" font-size="88" font-weight="700" fill="#222" text-anchor="middle">{titulo}</text>
<text x="600" y="470" font-family="Helvetica, Arial, sans-serif" font-size="40" fill="#444" text-anchor="middle">reemplazar por una captura o foto real</text>
</svg>"""


def listar():
    print(__doc__)
    for f in sorted(os.listdir(PLANTILLAS)):
        if f.endswith(".json"):
            p = json.load(open(os.path.join(PLANTILLAS, f)))
            print(f"  {f[:-5]:<22} {p['nombre']}: {p['para']}")


def index_html(p, w, h, dur):
    variables = []
    for v in p["variables"]:
        v = dict(v)
        if v.get("options") == "ICONOS":
            v["options"] = [{"value": i} for i in p["iconos"]]
        variables.append(v)
    spec = dict(p["spec"])
    spec["duration"] = dur
    vars_attr = json.dumps(variables, ensure_ascii=False).replace("'", "&#39;")
    spec_txt = json.dumps(spec, ensure_ascii=False, indent=2)
    scripts = "\n".join(f'<script src="assets/clip/lib/{l}.js"></script>' for l in LIBS)
    return f"""<!doctype html>
<html lang="es" data-composition-variables='{vars_attr}'>
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width={w}, height={h}">
<title>{p['nombre']}</title>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>
  * {{ margin: 0; padding: 0; box-sizing: border-box; }}
  html, body {{ width: {w}px; height: {h}px; overflow: hidden; background: {p['fondo']}; }}
  #film {{ position: relative; width: {w}px; height: {h}px; overflow: hidden; background: {p['fondo']}; }}
  #c {{ position: absolute; inset: 0; display: block; width: 100%; height: 100%; }}
</style>
</head>
<body>
<!--
  {p['nombre']} — gramática {p['gramatica']} (motor de huashu-motion / huashu-art-motion, MIT; ver assets/clip/NOTICE.md).
  Todo el video es el clip-spec de abajo, dibujado en el canvas. Las variables llenan los "{{{{…}}}}".
  «at» es el segundo en que aparece cada momento. {p.get('notas', '')}
  Fuentes: assets/clip/fuentes-es.js (Poppins y Kalam, OFL). Adaptador a HyperFrames: assets/clip/om-hf.js.
-->
<div id="film" data-composition-id="film" data-start="0" data-duration="{dur}" data-width="{w}" data-height="{h}">
  <canvas id="c" width="{w}" height="{h}" data-layout-allow-overflow></canvas>
</div>

<script type="application/json" id="clip-spec">
{spec_txt}
</script>

{scripts}
<script src="assets/clip/cues.js"></script>
<script src="assets/clip/clip.js"></script>
<script src="assets/clip/fuentes-es.js"></script>
<script src="assets/clip/om-hf.js"></script>
<script src="assets/clip/grammars/{p['gramatica']}.js"></script>
<script>
  const tl = gsap.timeline({{ paused: true }});
  CLIP.mount({{
    id: 'film',
    tl,
    apply(spec) {{
      {p['apply']}
    }},
  }});
  window.__timelines['film'] = tl;
</script>
</body>
</html>
"""


def main(argv):
    if len(argv) < 2:
        listar()
        return 1
    nombre, dest = argv[0], os.path.abspath(argv[1])
    ruta = os.path.join(PLANTILLAS, nombre + ".json")
    if not os.path.exists(ruta):
        print(f"No existe la plantilla «{nombre}».")
        listar()
        return 1
    if os.path.exists(dest) and os.listdir(dest):
        print(f"{dest} ya existe y no está vacía: elige otra carpeta.")
        return 1
    p = json.load(open(ruta))
    w, h = (1080, 1920) if "--vertical" in argv else (1920, 1080)
    dur = float(argv[argv.index("--duracion") + 1]) if "--duracion" in argv else p["duracion"]

    clip = os.path.join(dest, "assets", "clip")
    os.makedirs(os.path.join(clip, "lib"))
    os.makedirs(os.path.join(clip, "grammars"))
    for l in LIBS:
        shutil.copy(os.path.join(MOTOR, "lib", l + ".js"), os.path.join(clip, "lib"))
    for f in ["cues.js", "clip.js", "fuentes-es.js", "om-hf.js", "LICENSE", "NOTICE.md", "ORIGEN-commit.txt"]:
        shutil.copy(os.path.join(MOTOR, f), clip)
    shutil.copy(os.path.join(MOTOR, "grammars", p["gramatica"] + ".js"), os.path.join(clip, "grammars"))
    shutil.copytree(FUENTES, os.path.join(dest, "assets", "fonts"))
    for i, img in enumerate(p.get("imagenes_de_muestra", [])):
        fondo = ["#f3efe6", "#e9f0f3"][i % 2]
        open(os.path.join(dest, "assets", img), "w").write(SVG_MUESTRA.format(fondo=fondo, titulo=f"Imagen {i + 1}"))

    open(os.path.join(dest, "index.html"), "w").write(index_html(p, w, h, dur))
    json.dump({"name": os.path.basename(dest), "private": True, "type": "module", "scripts": {
        "dev": f"npx --yes hyperframes@{HF} preview", "check": f"npx --yes hyperframes@{HF} check",
        "render": f"npx --yes hyperframes@{HF} render"}}, open(os.path.join(dest, "package.json"), "w"), indent=2)
    json.dump({"$schema": "https://hyperframes.heygen.com/schema/hyperframes.json",
               "paths": {"blocks": "compositions", "components": "compositions/components", "assets": "assets"},
               "authoringSkill": "hyperframes"}, open(os.path.join(dest, "hyperframes.json"), "w"), indent=2)
    print(f"Listo: {dest}  ({p['nombre']}, {w}×{h}, {dur:g} s)")
    print("Siguiente: cd a esa carpeta y npm run dev")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
