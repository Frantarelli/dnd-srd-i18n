# Guía de traducción — francés (fr)

Las reglas que valen para todos los idiomas están en `prompts/traductor.md`. Los términos fijos y lo que exige el
validador, en `glossary.json`; los nombres de conjuro, en `glossary-spells.json`.

## La fuente es el SRD oficial en francés

El SRD 5.2.1 existe en francés, publicado por Wizards of the Coast con licencia CC-BY-4.0
(<https://www.dndbeyond.com/srd>, `FR_SRD_CC_v5.2.1.pdf`). El texto **se extrae de ahí**, no se traduce. Solo se
traduce lo que el PDF no trae, y eso se marca en el registro de cambios. Los pasos y los programas están en
`reference/pdf/`.

Lo que sale del PDF no se retoca por estilo. Solo cambia:

- **La estructura**, para que coincida con el inglés: mismos renglones, tablas, viñetas y énfasis. El orden de las
  opciones de un conjuro es el del francés (alfabético en francés).
- **La tipografía**: apóstrofo recto, espacio fino antes de `; ! ? %`, espacio duro antes de `:`.
- **Las erratas del PDF** que cambian una regla, contrastadas con el inglés y con los otros idiomas oficiales:

| Texto | El PDF dice | Acá |
|---|---|---|
| Nuée de météores | termina con «Le nuage s'éloigne de 3 m…» | esa frase es de Nuage incendiaire, y está ahí |
| Tempête de neige | cilindro de «6 m de diamètre» | «6 m de rayon» |
| Contact glacial, Couteau de glace | sin punto final | con punto |

Las demás diferencias corregidas, una por una, están en `correcciones.md`.

Si el PDF dice lo mismo sin repetir una cifra («le quadruple de déplacement» por «4 pies por cada 1»), el
validador lo marca. Después de leer los dos textos, la excepción se anota en `official` de `glossary.json`, con la
clave y la cifra exactas.

## Reglas

1. **«Vous»**, nunca «tu».
2. **Métrico** como el oficial: 1,50 m · 3 m · 4,50 m · 9 m · 18 m · 36 m; 1,5 km por milla; 0,5 kg por libra. Coma
   decimal; miles con espacio fino (1 000).
3. **Monedas**: gp = po, sp = pa, cp = pc, ep = pe, pp = pp.
4. **Condiciones con mayúscula** («l'état Effrayé»), concordadas: À terre, Agrippé, Assourdi, Aveuglé, Charmé, Effrayé,
   Empoisonné, Entravé, Épuisement, Étourdi, Inconscient, Invisible, Neutralisé, Paralysé, Pétrifié. Ojo:
   «Neutralisé» es *Incapacitated*.
5. **También con mayúscula**: Avantage, Désavantage, Repos long, Repos court, action Bonus, Réaction, Résistance, Immunité,
   Vulnérabilité, Concentration, Terrain difficile, Vision dans le noir, las formas de área, Lumière vive / faible,
   Visibilité nulle / réduite.
6. **En minúscula**: points de vie, bonus de maîtrise, emplacement de sort, jet de sauvegarde (JS), jet d'attaque, test de
   caractéristique, y los tipos de daño («dégâts de feu»).
7. **Tamaños** abreviados: TP, P, M, G, TG, Gig («de taille G»).
8. **Nombres** con mayúscula solo en la primera palabra; dentro de un texto, el conjuro va en minúscula («boule de feu»).
9. **MJ** para *GM*. Shadowfell = Gisombre; Feywild = Féerie.

## Falta decidir

Weapon Mastery, Ghast, Wight, Boon y Epic Boon quedan sin término en `glossary.json` hasta llegar a sus catálogos: se toman
del PDF al extraerlos.

## Acierto por archivo

Porcentaje de textos sin errores frente al PDF y al inglés. Un idioma no se publica hasta que cada archivo pase el 95 %. El
revisor recibe errores sembrados a propósito, para saber cuántos se le escapan.

| Archivo | Textos | Antes de corregir | Sembrados que encontró | Falta |
|---|---|---|---|---|
| Conjuros | 991 | 95 % | 19 de 20 | nada |
| Criaturas | 2960 | 98 % | 20 de 20 | 45 descripciones y la Mosca gigante, que el PDF no trae |
