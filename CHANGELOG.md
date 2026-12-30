# Cambios

El formato sigue [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/). Las versiones
siguen [SemVer](https://semver.org/lang/es/): un cambio de **claves** o de **formato** es mayor;
un idioma nuevo, menor; una corrección de texto, parche.

## [Sin publicar]

### Agregado
- **Francés: los 339 conjuros y 330 criaturas**, extraídos del SRD 5.2.1 oficial en francés, no traducidos. Los
  demás catálogos están vacíos. Cuatro erratas del PDF se corrigieron y figuran en `tools/langs/fr/guia.md`.
- `official` en el glosario de un idioma: la cifra que su texto oficial no repite, clave por clave, para que el validador la acepte.
- `tools/reference/pdf/`: los programas que extraen los conjuros de un PDF oficial y los comparan con el inglés.

### Corregido
- Sanctasanctórum privado (inglés y español) tenía dos viñetas en un renglón.
- Telequinesis (inglés y español) terminaba en coma: es una errata del PDF inglés; los cuatro PDF traducidos cierran ahí la frase.
- Erratas del inglés en nueve conjuros («ends it turn», «longdead», «ninecourse»…) y un resto de texto en Antitoxina.
- La página web ya no enlaza catálogos vacíos de un idioma a medio hacer.

## [0.13.1] — 2026-12-30

### Agregado
- El paquete está en npm: `npm install dnd-srd-i18n`. Cada versión publicada en GitHub se sube sola, sin claves guardadas.

### Cambiado
- Los flujos usan `actions/checkout` 7.0.1 y `actions/setup-node` 7.2.0.

### Corregido
- **15 conjuros con texto faltante**, en inglés y español, frente al PDF oficial: Conjurar celestial (las dos luces), Susurros
  discordantes y Relámpago en cadena (mejora por nivel), Salto (material), Campo antimagia, Orden imperiosa (Acercarse),
  Disipar el bien y el mal (los dos finales), Consagrar (Resistencia), Abrir, Rayo de luna, Teletransporte, y los perfiles de
  criatura de Animar objetos, Hallar corcel, Insecto gigante e Invocar dragón. Tsunami traía un encabezado pegado, y Guardas y
  guardias, dos viñetas en un renglón.
- **Pudin negro**: su reacción se llamaba «Parada» («Parry» en inglés); es «Dividirse» («Split»).
- **Cubo gelatinoso**: Absorber decía «cuyo espacio entre el cubo»; dice «en cuyo espacio entre el cubo».

## [0.13.0] — 2026-12-29

### Agregado
- **Página web** (<https://frantarelli.github.io/dnd-srd-i18n/>), estática y gratis en GitHub Pages: qué es el proyecto, los
  idiomas y todos los nombres en inglés y en cada idioma, con buscador. `tools/site.mjs` la arma con los datos.
- **`llms.txt`**, un resumen para asistentes de IA, y los README con lo que alguien buscaría. La tabla de idiomas y la versión
  salen de los datos (`npm run docs`): un idioma nuevo aparece solo.
- `package.json` listo para publicarse en npm (palabras clave, repositorio, página).
- **471 resúmenes de tarjeta más**, en inglés y español: ahora son **1170 por idioma** (325 hechizos, 588 de criaturas, 242 de
  clase y 15 de especie). Con esto, todo hechizo, toda acción de criatura (también las legendarias) y todo rasgo tiene resumen o
  un texto oficial tan corto que no lo necesita. Quedan sin resumen a propósito las 6 listas de conjuros de clase y las
  descripciones de ambientación de las criaturas. Una parte la escribió Gemma 3 12B y otra Claude; todos se verificaron contra
  el texto oficial y pasan `summary-check`.
- La descripción de **Invisibilidad mejorada**, que faltaba en los dos idiomas.

### Corregido
- **Círculo de la tierra (druida)**: «Protección de la naturaleza» traía el texto de «Santuario de la naturaleza», y este
  repetía el de «Recuperación natural». Los dos tienen ahora su texto del SRD, en inglés y español.
- **Unos 120 nombres en español** de rasgos de clase, rasgos de especie, dotes y criaturas pasan a ser los del SRD 5.2.1 oficial en
  español (por ejemplo «Acción súbita», «Imponer las manos», «Juramento de entrega», «Acechador osgo», «Broza movediza»), también
  donde otros textos los mencionan.
- 23 textos en inglés de criaturas con restos de formato («Cone [Area of Effect]|XPHB|…») y tres nombres en inglés mal
  escritos («Studdied Attacks», «Unarmoed Movement», «Magic Cunning»).
- «Demiplano» pasa a «semiplano», como el conjuro oficial.

### Quitado
- La entrada `druid.feature.wild-shape-uses`: no era un rasgo sino una columna de una tabla, y su texto era «[Column data]».

### Decisiones
- Se mantienen términos de reglas propios de la guía de estilo aunque el SRD oficial en español use otros: Agotamiento,
  Ensangrentado, bonificador de competencia, Retirarse y los «puntos de enfoque» del monje.

## [0.12.0] — 2026-10-18

### Agregado
- **525 resúmenes de tarjeta más**, en inglés y español, con lo que hay **699 por idioma**: 251 hechizos (todos los que
  necesitan resumen y lo admiten), 412 acciones de criaturas (acciones, acciones adicionales y reacciones; las legendarias y
  los rasgos especiales siguen sin resumen), 23 rasgos de clase con acción y 13 de especie. Los escribió Gemma 3 12B en la
  PC (Ollama) y se verificaron **todos, uno por uno**, contra el texto oficial en los dos idiomas: se corrigió o se
  escribió a mano más de la mitad de los de combate (omisiones de lo que decide la mesa, números o condiciones mal
  trasladados, español que no sonaba a tuteo). Otros 80 quedan sin resumir a propósito («?» en `data/en/_summary-source.json`):
  hechizos y rasgos sin nada que tirar en combate o con una tabla de efectos; ahí la aplicación muestra el texto entero.

### Cambiado
- `summary-check --file` en otro idioma corre también el validador contra el resumen inglés, igual que `summary-merge`.
- El chequeo de palabras sin traducir ya no cuenta la que abre una oración («No», «El»).

## [0.11.0] — 2026-10-17

### Agregado
- **Resúmenes de tarjeta** (`<clave>.summary`): la convención, los chequeos (`tools/summary-lib.mjs`: ningún número ni término
  de reglas que el texto oficial no tenga, un renglón, largo, vigencia), los comandos `summary-batch`, `summary-check`,
  `summary-merge` y `summary-review`, el borrador local con Ollama (`local-summarize.mjs`, `summary-night.mjs`), los prompts del
  resumidor y del verificador, y 21 ejemplos hechos a mano en inglés y español (`tools/summary-examples.json`). Todavía sin
  Ver `docs/MANUAL.md` § 13.
- **Los primeros 174 resúmenes**, en inglés y español: 150 hechizos (todos los de nivel 0 a 3 que necesitan resumen, más algunos
  de nivel 4), 15 acciones de criaturas, 5 rasgos de clase y 4 de especie. Escritos con un modelo local (Gemma 3 12B, Ollama) y
  verificados uno por uno contra el texto oficial en los dos idiomas. Otros 26 quedan sin resumir a propósito (hechizos y
  rasgos sin nada que tirar en combate, o con una tabla de efectos: «?» en `data/en/_summary-source.json`); en esos la
  aplicación muestra el texto entero. Informe del piloto: `docs/piloto-resumenes/INFORME.md`.
- `npm run check` corre también `summary-check`.

## [0.10.0] — 2026-10-13

### Agregado
- **Descanso corto y Descanso largo** en el glosario (`rule.short-rest`, `rule.long-rest`): duración, qué se recupera,
  cuándo se interrumpen y la espera de 16 horas entre descansos largos. Inglés y español del SRD 5.2.1 oficial.
- **Las cinco monedas** (`rule.coin-cp`, `-sp`, `-ep`, `-gp`, `-pp`): nombre con su sigla, valor contra la pieza de oro y peso.
  La sigla oficial en español de la pieza de platino es «ppt».

## [0.9.0] — 2026-10-12

### Agregado
- **Opciones de clase de nivel alto** (nombre y descripción de cada una): las 23 **invocaciones sobrenaturales** que faltaban
  (con su requisito de nivel y de pacto), las 10 opciones de **Metamagia**, las de **Golpes benditos** (Clérigo), **Furia
  elemental** (Druida), **El cazador y la presa** y **Tácticas defensivas** (Cazador), los cuatro **terrenos** del Círculo de la
  Tierra y los cinco tipos de daño de la **Afinidad elemental** del Hechicero dracónico. Inglés del SRD 5.2.1; español del SRD
  oficial.

### Nota
- En «Lanza sobrenatural» el SRD oficial en español dice «10 veces tu nivel… metros», que no equivale a los «30 veces… pies» del
  original; el texto conserva la cifra del original y agrega la conversión (9 m por nivel).

## [0.8.0] — 2026-10-12

### Agregado
- **Catálogo `aliases`** (`data/<idioma>/aliases.json`): otros nombres con que la gente conoce un hechizo, para que un
  buscador los encuentre. Español: «Guardia contra la muerte», «Invertir gravedad», «Tormenta de venganza» y
  «Conjurar seres de los bosques», las cuatro variantes de otra traducción comunitaria del SRD 5.2.
  El nombre oficial no cambia. El validador y la barrera de seguridad lo revisan (el `<id>` debe existir en el inglés).

## [0.7.1] — 2026-10-12

### Corregido
- **Alcances y movimientos de las criaturas** sin la cifra imperial suelta: «alcance 80/320 (24/96 m)» → «alcance 24/96 m»,
  «se movió 20 (6 m) o más» → «se movió 6 m o más» (69 textos). La guía dice «nunca pies» y el SRD oficial pone solo metros.
- **Glosario**: terminología oficial («tirada de ataque», «prueba de característica», «golpe crítico», «golpe
  desarmado», «bonificador de competencia») y una frase mal conjugada ("las tiradas de ataque contra ti…", decía «contra tú»).

### Cambiado
- El validador entiende los alcances de dos cifras («80/320 ft») y los «N+ feet», que daban «números extra» falsos.
  Avisos: 139 → 49. Los que quedan se revisaron uno por uno: conversiones correctas que el validador no sabe leer
  («media libra» = 250 g, pintas, onzas, °F, «un pie» = 30 cm) y nombres propios (Valhalla, Ioun, Bafomet).

## [0.7.0] — 2026-10-12

### Agregado
- **Golpe desarmado** en el glosario (`action.unarmed-strike`): el ataque básico con el cuerpo, 1 más el modificador
  de Fuerza.

## [0.6.0] — 2026-10-12

### Agregado
- **Descripción de cada opción de nivel 1 de clase** (`.desc` junto a cada `.name`): Orden divina ×2, Orden primigenia ×2 e
  invocaciones sobrenaturales ×5. Inglés del SRD 5.2.1; español del SRD oficial.
- **Glosario de creación de personaje**: Dado de golpe de la clase (`rule.class-hit-die`), Matriz estándar
  (`rule.standard-array`) y Compra de puntos (`rule.point-buy`).

## [0.5.1] — 2026-10-11

### Aviso
- **No usar `v0.5.0`**: la etiqueta se creó por error sobre el mismo commit que `v0.4.0` (no tiene el contenido de abajo)
  y las etiquetas son inmutables. Todo lo que se describe en 0.5.0 está en **0.5.1**.

## [0.5.0] — 2026-10-11

### Agregado
- **Opciones de creación de personaje**: las elecciones de especie (ascendencia dracónica ×10, linaje élfico ×3,
  linaje gnómico ×2, linaje gigante ×6, legado infernal ×3), los idiomas estándar (×10), los nueve alineamientos
  más «sin alineamiento», y las opciones de nivel 1 de clase (Orden divina ×2, Orden primigenia ×2, invocaciones
  sobrenaturales sin requisito ×5). Español tomado del SRD oficial.

## [0.4.0] — 2026-10-11

### Agregado
- **Canalizadores arcanos y libro de conjuros** (`arcane-focus-crystal`, `-orb`, `-rod`, `-staff`, `-wand`,
  `spellbook`): el equipo inicial de Brujo, Hechicero y Mago los nombra y no estaban. Textos del SRD 5.2.1 en
  inglés y español (el de español, del SRD oficial).

### Cambiado
- **Nombres de equipo sin el precio incrustado** (`Alchemist's Supplies (50 GP)` → `Alchemist's Supplies`,
  19 nombres): el precio es un dato del ítem, no parte del nombre; así el nombre se puede mostrar solo.
- Corregidos `Holy Symbol, Amulet)` y `Holy Symbol, Emblem)` (paréntesis suelto) y, en español, «varita de tejo»
  (el SRD oficial dice «varita», no «vara») y el formato de «Símbolo sagrado, relicario».

## [0.3.4] — 2026-10-11

### Cambiado
- **La atribución a las traducciones es obligatoria y está explícita.** `ATTRIBUTION.md` trae la línea lista para
  copiar (español e inglés) que nombra a Wizards of the Coast y a «Frantarelli y colaboradores»; `LICENSE-DATA.md`
  la exige; el README (y `README.en.md`) la muestran arriba de todo. El uso sigue siendo libre: la atribución es la
  única condición.

## [0.3.3] — 2026-10-11

### Cambiado
- Documentación y ejemplos sin referencias a aplicaciones concretas: el repositorio es neutral para cualquier
  consumidor.

## [0.3.2] — 2026-10-11

### Cambiado
- Se saca `ui` de los catálogos admitidos por la barrera: este repo es solo contenido y vocabulario de
  reglas del SRD, neutral para cualquier aplicación (Foundry VTT, otros VTT, bots). Los textos de
  interfaz de cada aplicación se traducen en su propio repositorio. `docs/FORMATO.md` lo aclara.

## [0.3.1] — 2026-10-11

### Agregado
- Documentación para integrar (`docs/INTEGRACION.md`) y referencia del formato y sus garantías
  (`docs/FORMATO.md`); README en inglés (`README.en.md`); `SECURITY.md`; plantilla de *pull request* y de
  *issues* (idioma nuevo, regla de enlazado); edición desde el navegador explicada.
- Dependabot para las acciones de GitHub; las acciones están fijadas por commit.

### Cambiado
- La barrera deja pasar U+200C/U+200D (no-unión/unión de ancho cero) y U+200E/U+200F (marcas de
  dirección): el persa, el hindi, el árabe y el hebreo no se pueden escribir bien sin ellos. Sigue
  rechazando el espacio de ancho cero, los controles de dirección que reordenan el texto
  («Trojan Source») y los joiners de palabra.

## [0.3.0] — 2026-10-11

### Agregado
- **Catálogo `prose`** (inglés y español): las **reglas de enlazado**, cómo aparece cada término del
  glosario en un texto largo. Son listas de **formas literales** (`<término>.forms`, `.case`,
  `.before`, `.after`), nunca expresiones regulares: la aplicación escapa cada forma, así que no
  hay código ajeno. Un idioma nuevo suma las suyas sin tocar la aplicación.
- La barrera valida `prose.json` (términos que existen, formas válidas, límites) y `npm run check`
  revisa también todo el árbol de datos con ella.
- README: sección «Contribuir» completa (reglas, paso a paso, formato de cada catálogo, reglas de
  enlazado, cómo sumar un idioma, estilo, licencia y cómo llegan los cambios a las aplicaciones).

## [0.2.0] — 2026-10-11

### Agregado
- **Catálogo `glossary`** (inglés y español, 170 términos, 616 textos): las explicaciones de las
  reglas que usan las aplicaciones (condiciones, acciones, reglas, características, habilidades,
  sentidos, tipos de daño y de criatura, hechizos, rarezas y tipos de ítem mágico, sintonía,
  cargas, propiedades y maestrías de armas, categorías de armadura). Claves
  `<término>.name`, `<término>.summary` y `<término>.rules.<n>`. Los ids y las categorías de
  los términos los define la aplicación; acá está solo el texto.
- **Barrera de seguridad** (`tools/guard.mjs`, job `guard`): un pull request solo puede traer
  traducciones; rechaza archivos ajenos a los datos, borrados, enlaces simbólicos y todo
  contenido que no sea texto plano (HTML, scripts, enlaces, plantillas, caracteres invisibles).
  Corre con el código de la rama principal, no con el del pull request.
- `.github/CODEOWNERS`: todo cambio pasa por el mantenedor.

### Cambiado
- El glosario en español pasa de voseo a tuteo y a unidades métricas, como el resto del repo.

## [0.1.1] — 2026-10-10

### Cambiado
- El paquete npm incluye `tools/`, para que quien consuma los datos pueda validarlos
  (`node node_modules/dnd-srd-i18n/tools/cli.mjs validate all`).

## [0.1.0] — 2026-10-10

### Agregado
- Español completo del SRD 5.2.1: 8157 textos (origen 177, hechizos 987, clases 534, objetos
  1920, objetos mágicos 1533, criaturas 3006).
- Español alineado con el SRD 5.2.1 oficial en español (nombres de hechizo, Recuperación
  infernal, Tumulario, Ghast y Gul, «infrecuente», «acertar»).
- Herramientas: validador por perfil de idioma, circuito de lotes, traductor con modelo local,
  `new-language`, `snapshot` y `stale`.
- Manual de traducción (`docs/MANUAL.md`).
- `data/languages.json`: índice de idiomas disponibles y su cobertura (generado por `status`).
- Publicación automática de cada versión (release con ZIP), guía de contribución y plantilla
  para reportar errores de traducción.

### Notas
- Primera versión. El español se tradujo y revisó antes de publicarse como repositorio.
