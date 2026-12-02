# Por un Partido Socialista con vocación de mayoría · Convocatoria programática

Sitio de la carta abierta «Por un Partido Socialista con vocación de mayoría».

- `index.html`: el sitio completo (una sola página).
- La lista de firmantes se lee desde una planilla de Google con solo firmas aprobadas (`CONFIG.SHEET_ID`).
- El formulario de firma es propio del sitio y envía las respuestas a un Google Form (`CONFIG.FORM_ACTION` y `CONFIG.ENTRIES`). Vacío = vista previa, no guarda nada.
- Para el lanzamiento: quitar la etiqueta `robots noindex` y el aviso beta.

## Vista previa del equipo (claude.ai)

La vista previa en claude.ai es este mismo `index.html`, sin envío del formulario.
Para regenerarla después de cada cambio:

```
python3 herramientas/vista_previa.py index.html vista_previa.html
```

y se publica `vista_previa.html` como la página de la vista previa.
