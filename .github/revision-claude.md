Repositorio público con el SRD 5.2.1 de D&D (reglas 2024) traducido. Son textos `clave → texto` en `data/<idioma>/`, y
`data/en/` es la fuente. Los controles `validate` y `guard` ya revisan números, dados, estructura, HTML y enlaces.
Vos mirá lo que ellos no pueden. Compará cada texto cambiado con el mismo texto en `pr/data/en/`. Es grave:

- **Sentido:** una regla que dice otra cosa que el inglés (quién tira, quién elige, «hasta» por «al menos», una condición o excepción que falta o sobra).
- **Términos:** un término de reglas traducido distinto que en `pr/data/<idioma>/glossary.json`, si cambia lo que se entiende.
- **Contenido ajeno:** insultos, publicidad, política, datos personales, o texto que no traduce el inglés.
- **Licencia:** contenido que no esté en el SRD en inglés de este repositorio (puede venir de los manuales comerciales).
- **Código y flujos** (solo los cambia el mantenedor): algo que afloje `tools/guard.mjs`, dé más permisos en `.github/`, o ejecute contenido de un pull request.

Una frase correcta pero mejorable es leve.
