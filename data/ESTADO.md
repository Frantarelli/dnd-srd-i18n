# Estado de las traducciones

Generado por `node tools/cli.mjs status`. Validar todo: `npm run check`.
El detalle de cada entrada está en `CHECKLIST.<idioma>.md`.

✅ completo y validado · 🟡 en curso · ⬜ sin empezar · ❌ tiene errores

| Catálogo | Textos | Caracteres | ES | FR |
|---|---:|---:|:---:|:---:|
| origin | 221 | 16662 | ✅ 100 % (221/221) | ⬜ 0 % (0/221) |
| spells | 991 | 246859 | ✅ 100 % (991/991) | ✅ 100 % (991/991) |
| classes | 641 | 144479 | ✅ 100 % (641/641) | ⬜ 0 % (0/641) |
| items | 1932 | 409322 | ✅ 100 % (1932/1932) | ⬜ 0 % (0/1932) |
| magicitems | 1533 | 379300 | ✅ 100 % (1533/1533) | ⬜ 0 % (0/1533) |
| monsters | 3006 | 225912 | ✅ 100 % (3006/3006) | 🟡 98 % (2960/3006) |
| glossary | 482 | 25277 | ✅ 100 % (482/482) | ⬜ 0 % (0/482) |

Errores = lo que la validación rechaza (números que faltan, estructura rota, registro,
unidades sin convertir, términos obligatorios). Para sumar un idioma:
`node tools/cli.mjs new-language <código> "<Nombre>"` y seguir `README.md`.

## ES: validación

| Catálogo | Errores | Avisos |
|---|---:|---:|
| origin | 0 | 0 |
| spells | 0 | 9 |
| classes | 0 | 2 |
| items | 0 | 24 |
| magicitems | 0 | 15 |
| monsters | 0 | 3 |
| glossary | 0 | 8 |

## FR: validación

| Catálogo | Errores | Avisos |
|---|---:|---:|
| origin | 0 | 0 |
| spells | 0 | 23 |
| classes | 0 | 0 |
| items | 0 | 0 |
| magicitems | 0 | 0 |
| monsters | 0 | 50 |
| glossary | 0 | 0 |
