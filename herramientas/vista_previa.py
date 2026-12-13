"""Genera la vista previa del equipo en claude.ai a partir del index.html público.
En claude.ai la página no puede enviar datos a Google, así que la vista previa no envía la adhesión y lo dice.
Uso: python3 herramientas/vista_previa.py index.html salida.html"""
import sys, re
src, out = sys.argv[1], sys.argv[-1]
s = open(src, encoding='utf-8').read()
s = re.sub(r'FORM_ACTION: "[^"]*"', 'FORM_ACTION: ""', s, count=1)
viejo = "'Versión beta: el formulario todavía no está conectado, así que esta adhesión no se guardó.'"
assert viejo in s
s = s.replace(viejo, "'Esta es la vista previa del equipo: aquí la adhesión no se guarda. Para adherir de verdad, usa el sitio público: https://vocaciondemayoria.cl/'")
s = s.replace('href="documento.pdf"', 'href="https://vocaciondemayoria.cl/documento.pdf"')
import base64, os
base = os.path.dirname(os.path.abspath(src))
def _foto(m):
    ruta = os.path.join(base, m.group(1))
    return 'f:"data:image/jpeg;base64,' + base64.b64encode(open(ruta, 'rb').read()).decode() + '"'
s = re.sub(r'f:"(fotos/[^"]+)"', _foto, s)
open(out, 'w', encoding='utf-8').write(s)
print('ok')
