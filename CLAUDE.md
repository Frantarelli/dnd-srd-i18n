# dnd-srd-i18n — instrucciones para Claude

Textos del SRD 5.2.1 en JSON, un repositorio público. Cómo se traduce y se publica: `docs/MANUAL.md`. Qué se puede
tocar y por qué: `README.md` › Contribuir y `SECURITY.md`.

## Mergear un pull request

Solo se mergea cuando **Franco dijo que se mergee ese pull request**. Recién ahí, y una sola vez:

1. Comprobá que `validate` y `guard` estén en verde y que la rama esté al día con `main`.
2. Pedí la revisión de Claude y esperá el resultado (tarda unos minutos):

   ```bash
   npm run review -- <n>
   ```

3. Con «✅», mergeá **exactamente el commit que imprime** (el parámetro `sha` de la API de merge de GitHub), con squash.
4. Con «⛔», **no se mergea**: contale a Franco lo que dice el comentario del pull request y él decide.

La revisión gasta tokens de la suscripción de Franco (el comentario dice cuántos):

- No la pidas en otro momento ni «para ver cómo viene». No corre con cada commit y no hay que agregarle un disparo solo.
- Si el commit ya tiene resultado, el comando usa ese y no gasta de nuevo. Un commit nuevo necesita otra revisión.
- `npm run review -- <n> --saltear` (falso positivo, o se agotó el límite de uso) solo si Franco lo pide.

`tools/review-pr.mjs` es el mismo archivo que `scripts/review-pr.mjs` de Brandsen: un arreglo va en los dos.
