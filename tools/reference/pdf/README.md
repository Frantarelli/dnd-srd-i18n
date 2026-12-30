# Extraer los conjuros del SRD oficial en PDF

Los usó el francés (339 de 339 conjuros). Leen la tipografía y la sangría del PDF, así que recuperan párrafos,
subtítulos y tablas que `pdftotext` pierde. Son de uso manual: ni la validación ni el paquete dependen de ellos.

```bash
pip install pymupdf
export SRD_WORK=<carpeta con EN_x.pdf y FR_x.pdf>
python extract.py EN && python extract.py FR   # renglones con fuente y posición
python compare_en.py      # el inglés del repositorio contra el PDF, palabra por palabra
python pdfspells.py FR    # párrafos, campos y avisos (tablas, perfiles)
python align.py FR        # cada conjuro con su id: nivel, escuela, clases y números
python tables_fr.py       # las tablas y perfiles, armados a mano
python fill_fr.py         # fr-spells.json, listo para `validate` y `merge`
```

Para otro idioma: sus palabras en las tablas del principio de `extract.py` y `pdfspells.py`, y su propio par
`tables_` / `fill_`.

## Criaturas

```bash
python monsters.py EN && python monsters.py FR   # fichas y entradas, por tipografía
python align_monsters.py FR                       # empareja por números y por nombres ya vistos
python fill_monsters_fr.py ../../../data/fr/monsters.json
```
