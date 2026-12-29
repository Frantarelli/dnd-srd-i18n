# Estado de las traducciones

Generado por `node tools/cli.mjs status`. Validar todo: `npm run check`.
El detalle de cada entrada está en `CHECKLIST.<idioma>.md`.

✅ completo y validado · 🟡 en curso · ⬜ sin empezar · ❌ tiene errores

| Catálogo | Textos | Caracteres | ES |
|---|---:|---:|:---:|
| origin | 221 | 16662 | ✅ 100 % (221/221) |
| spells | 988 | 239429 | ✅ 100 % (988/988) |
| classes | 641 | 144479 | ✅ 100 % (641/641) |
| items | 1932 | 409326 | ✅ 100 % (1932/1932) |
| magicitems | 1533 | 379300 | ✅ 100 % (1533/1533) |
| monsters | 3006 | 225912 | ✅ 100 % (3006/3006) |
| glossary | 482 | 25277 | ✅ 100 % (482/482) |

Errores = lo que la validación rechaza (números que faltan, estructura rota, registro,
unidades sin convertir, términos obligatorios). Para sumar un idioma:
`node tools/cli.mjs new-language <código> "<Nombre>"` y seguir `README.md`.

## ES: validación

| Catálogo | Errores | Avisos |
|---|---:|---:|
| origin | 0 | 0 |
| spells | 0 | 7 |
| classes | 0 | 2 |
| items | 0 | 24 |
| magicitems | 0 | 15 |
| monsters | 0 | 3 |
| glossary | 0 | 8 |
