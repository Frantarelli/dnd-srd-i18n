# Atribución — SRD 5.2.1

Este repositorio contiene material del **System Reference Document 5.2.1 ("SRD 5.2.1")** de
Wizards of the Coast LLC, disponible en <https://www.dndbeyond.com/srd>.

El SRD 5.2.1 está licenciado bajo la **Creative Commons Attribution 4.0 International License**,
disponible en <https://creativecommons.org/licenses/by/4.0/legalcode>.

## Cómo atribuir (obligatorio)

El uso de los textos es **libre**: aplicaciones, hojas de personaje, bots, módulos, proyectos comerciales o
no. **La única condición es la atribución**, que tiene que estar visible en algún lado de tu producto
(una pantalla de créditos, el pie de la aplicación, una página de licencias o el README). Copiá esta línea:

> Traducciones del SRD 5.2.1 de D&D: © 2026 Frantarelli y colaboradores, CC-BY-4.0 — https://github.com/Frantarelli/dnd-srd-i18n. Basadas en el System Reference Document 5.2.1 de Wizards of the Coast LLC (CC-BY-4.0). No avaladas por Wizards of the Coast.

In English:

> D&D SRD 5.2.1 translations: © 2026 Frantarelli and contributors, CC-BY-4.0 — https://github.com/Frantarelli/dnd-srd-i18n. Based on the System Reference Document 5.2.1 by Wizards of the Coast LLC (CC-BY-4.0). Not endorsed by Wizards of the Coast.

- La atribución nombra a **dos** titulares: Wizards of the Coast (el SRD original, lo exige su licencia) y
  **Frantarelli y colaboradores** (las traducciones, el glosario y las reglas de enlazado).
- Si usás solo el inglés (`data/en/`), alcanza con la atribución a Wizards of the Coast.
- Si modificás los textos, decilo («adaptado de…»).
- Quienes contribuyen al repositorio quedan comprendidos en «colaboradores»: su autoría figura en el
  historial de git.

## Qué es cada cosa

- `data/en/` es el **texto en inglés del SRD 5.2.1**, tal cual lo publica Open5e API v2
  (documento `srd-2024`), separado en claves estables, con unas pocas correcciones contra el PDF oficial (detalladas en `CHANGELOG.md`). **Salvo las claves `.summary`**
  (ver abajo).
- Las claves `<clave>.summary` (en `data/en/` y en cada idioma) son **resúmenes cortos adaptados** del
  texto oficial de la misma entrada, para mostrar en una tarjeta. Son una adaptación (escritos con ayuda
  de IA y verificados contra el texto oficial), **no** texto del SRD: el texto oficial completo sigue en su
  clave de siempre (`.desc`, `.text`).
- `data/<idioma>/` son **traducciones derivadas** de ese texto. Son una adaptación: están
  traducidas con ayuda de IA y revisadas (ver `ESTADO` de cada idioma), con las unidades
  imperiales convertidas a métricas. **No** son una versión oficial ni están avaladas por
  Wizards of the Coast.
- El SRD 5.2.1 oficial en español, francés, alemán e italiano (también CC-BY-4.0) se usa como
  **referencia terminológica** para el español, no se copia. La excepción es el **francés** (`data/fr/`, en preparación y sin
  publicar): sus textos salen del PDF oficial en francés, con las correcciones de `tools/langs/fr/correcciones.md`.

## Proyectos que usamos como referencia

- [**Compendio SRD 2024**](https://github.com/Ismaelbase/compendio-srd), de Ismael Sevilla: el SRD 5.2.1 en español, inglés,
  francés, alemán e italiano, para Obsidian. Comparamos nuestros textos con los suyos para encontrar errores de extracción y
  erratas. Las diferencias se resuelven contra los PDF oficiales: la fuente de los textos sigue siendo el SRD y no se copian los
  suyos. Su código es MIT y los textos del SRD que incluye, CC-BY-4.0 de Wizards of the Coast.

## Lo que no se puede hacer

- Usar contenido que no esté en el SRD (criaturas, hechizos u objetos que solo aparecen en los
  manuales comerciales): tiene copyright y **no** entra a este repositorio.
- Sugerir que Wizards of the Coast respalda este trabajo.

## Licencias de este repositorio

- **Los textos** (`data/`): CC-BY-4.0, con esta atribución. Ver `LICENSE-DATA.md`.
- **El código** (`tools/`): MIT. Ver `LICENSE`.
