# Fuerza de Mayoría · Carta abierta

Sitio de la carta abierta «Por un Partido Socialista con vocación de mayoría».

- `index.html`: el sitio completo (una sola página).
- La lista de firmantes se lee desde una planilla de Google con solo firmas aprobadas (`CONFIG.SHEET_ID`).
- El formulario de firma es propio del sitio y envía las respuestas a un Google Form (`CONFIG.FORM_ACTION` y `CONFIG.ENTRIES`). Vacío = vista previa, no guarda nada.
- `REVISION = true` muestra el panel para comparar identidades de marca. Para el lanzamiento: `REVISION = false` y quitar la etiqueta `robots noindex`.
