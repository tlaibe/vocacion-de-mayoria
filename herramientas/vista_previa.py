"""Genera la vista previa para claude.ai: el index.html público + el selector de votación de marca.
Uso: python3 herramientas/vista_previa.py index.html herramientas/panel_marca_origen.html salida.html"""
import sys
src, panel_src, out = sys.argv[1:4]
s = open(src, encoding='utf-8').read(); o = open(panel_src, encoding='utf-8').read()
def cut(t, a, b): i = t.index(a); return t[i:t.index(b, i)]
css = cut(o, '/* panel de revisión de marca', '@media (prefers-reduced-motion:reduce)')
aside = cut(o, '<aside class="rev" id="rev"', '</aside>') + '</aside>\n'
js = cut(o, '/* ===== Identidad de marca', '}\n</script>')
btn = '<button type="button" class="marca-btn" id="marca-btn" aria-expanded="false" aria-controls="rev" hidden>Marca <span aria-hidden="true">▾</span></button>\n      '
def rep(t, a, b):
    assert a in t, a
    return t.replace(a, b, 1)
s = rep(s, '</style>', css + '</style>')
s = rep(s, '<span>Fuerza de Mayoría</span><span class="beta">', '<span class="brand-name">Fuerza de Mayoría</span><span class="beta">')
s = rep(s, '<span>Fuerza de Mayoría · Convocatoria', '<span><span class="brand-name">Fuerza de Mayoría</span> · Convocatoria')
s = rep(s, '<a class="cta" href="#firmar">Adherir</a>', btn + '<a class="cta" href="#firmar">Adherir</a>')
s = rep(s, '<script>\n{', aside + '<script>\n{')
i = s.rindex('}\n</script>'); s = s[:i] + js + s[i:]
# En claude.ai la página no puede enviar a Google: la vista previa no envía y lo dice.
import re
s = re.sub(r'FORM_ACTION: "[^"]*"', 'FORM_ACTION: ""', s, count=1)
s = s.replace("'Versión beta: el formulario todavía no está conectado, así que esta adhesión no se guardó.'",
              "'Esta es la vista previa del equipo: aquí la adhesión no se guarda. Para adherir de verdad, usa el sitio público: https://tlaibe.github.io/fuerza-de-mayoria/'")
open(out, 'w', encoding='utf-8').write(s)
print('ok')
