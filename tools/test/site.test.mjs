// La página, `llms.txt` y los README se arman con los datos: ni idiomas ni versiones escritos a mano.
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import test from 'node:test';
import { fileURLToPath } from 'node:url';
import { build, entriesOf, llms, readmes } from '../site.mjs';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../..');
const read = (f) => fs.readFileSync(path.join(ROOT, f), 'utf8');

test('llms.txt y los README están al día (si falla: npm run docs)', () => {
  assert.equal(read('llms.txt'), llms());
  for (const [file, text] of Object.entries(readmes())) assert.equal(read(file), text, file);
});

test('cada idioma tiene su portada y una página por catálogo, y todo enlace interno existe', () => {
  const files = build();
  const { languages } = JSON.parse(read('data/languages.json'));
  for (const l of Object.keys(languages)) {
    assert.ok(files[`${l}/index.html`]);
    assert.ok(files[`${l}/spells/index.html`]);
  }
  for (const [file, html] of Object.entries(files)) {
    if (!file.endsWith('.html')) continue;
    assert.ok(!/undefined|\{\w+\}/.test(html.replace(/<(style|script)[\s\S]*?<\/\1>/g, '')), `${file}: texto sin completar`);
    for (const [, href] of html.matchAll(/<a[^>]* href="([^"]+)"/g)) {
      if (/^https?:/.test(href)) continue;
      const target = path.posix.join(path.posix.dirname(file), href);
      const ok = target.startsWith('data/') ? fs.existsSync(path.join(ROOT, target)) : path.posix.join(target, 'index.html') in files;
      assert.ok(ok, `${file} → ${href}`);
    }
  }
});

test('las entradas llevan nombre en los dos idiomas y ninguna se repite', () => {
  const spells = entriesOf('spells', 'es');
  assert.equal(spells.length, 339);
  assert.equal(new Set(spells.map((s) => s.id)).size, spells.length);
  assert.equal(spells.find((s) => s.id === 'fireball')?.en, 'Fireball');
});
