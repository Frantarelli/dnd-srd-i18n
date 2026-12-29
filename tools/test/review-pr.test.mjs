// El revisor (review-pr.mjs), sin red: un `gh` y un `claude` de mentira en el PATH y un repositorio temporal.
// Lo que importa: nunca queda en verde sin una revisión completa, y el contenido del PR no puede abusarlo.

import assert from 'node:assert/strict';
import { execFileSync, spawnSync } from 'node:child_process';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { test } from 'node:test';
import { buildPrompt, comment, parseReview, safe, verdict } from '../review-pr.mjs';

const SCRIPT = fileURLToPath(new URL('../review-pr.mjs', import.meta.url));
const grave = { gravedad: 'grave', archivo: 'a.json', linea: 3, problema: 'mal', sugerencia: 'bien' };
const leve = { ...grave, gravedad: 'leve' };

test('un solo hallazgo grave frena; los leves no', () => {
  assert.equal(verdict({ hallazgos: [leve, grave] }).state, 'failure');
  assert.equal(verdict({ hallazgos: [leve] }).state, 'success');
  assert.equal(verdict({ hallazgos: [] }).state, 'success');
});

test('una respuesta incompleta o con error no es una revisión', () => {
  const ok = { resumen: 'x', hallazgos: [] };
  assert.deepEqual(parseReview(JSON.stringify({ structured_output: ok })), ok);
  for (const bad of [
    { is_error: true, result: 'límite', structured_output: ok },
    { result: 'todo bien' },
    { structured_output: { resumen: 'x' } },
    { structured_output: { resumen: 'x', hallazgos: [{ gravedad: 'ninguna', problema: 'x' }] } },
  ])
    assert.throws(() => parseReview(JSON.stringify(bad)));
  assert.throws(() => parseReview('cualquier cosa'));
});

test('el comentario no deja pasar claves, menciones, HTML ni enlaces', () => {
  const key = ['sk', 'ant', 'oat01-abc_DEF'].join('-');
  const text = safe(`${key} @alguien <img src=x> ![a](https://malo.test/x)`);
  for (const bad of [key, '@alguien', '<img', '](', 'https://']) assert.ok(!text.includes(bad), bad);
  const body = comment({ resumen: `ver ${key}`, hallazgos: [{ ...grave, archivo: key }] }, 'abcdef1234');
  assert.ok(!body.includes(key));
  assert.match(body, /abcdef1/);
});

test('las reglas del repositorio llegan al revisor', () => assert.match(buildPrompt('REGLA-X'), /REGLA-X/));

/** Corre los tres pasos como el flujo de GitHub. `answer` es lo que contesta el Claude de mentira. */
function flow({ answer, labels = [], token = 'clave-de-prueba' }) {
  const root = fs.mkdtempSync(path.join(os.tmpdir(), 'revision-'));
  const at = (...p) => path.join(root, ...p);
  for (const d of ['bin', 'work', 'origin']) fs.mkdirSync(at(d));
  const git = (cwd, ...a) =>
    execFileSync('git', ['-c', 'user.name=t', '-c', 'user.email=t@t', '-c', 'commit.gpgsign=false', ...a], { cwd, encoding: 'utf8' }).trim();
  git(at('origin'), 'init', '-q', '-b', 'main');
  fs.writeFileSync(at('origin', 'a.json'), '{"a":"uno"}\n');
  git(at('origin'), 'add', '-A');
  git(at('origin'), 'commit', '-qm', 'base');
  git(at('origin'), 'checkout', '-qb', 'cambio');
  fs.writeFileSync(at('origin', 'a.json'), '{"a":"dos"}\n');
  fs.symlinkSync('/etc/passwd', at('origin', 'trampa'));
  git(at('origin'), 'add', '-A');
  git(at('origin'), 'commit', '-qm', 'cambio');
  const sha = git(at('origin'), 'rev-parse', 'HEAD');
  git(root, 'clone', '-q', at('origin'), at('work', 'pr'));

  fs.writeFileSync(at('pr.json'), JSON.stringify({ title: 't', body: null, head: { sha }, base: { ref: 'main' }, labels: labels.map((name) => ({ name })) }));
  fs.writeFileSync(at('answer.json'), JSON.stringify(answer ?? {}));
  const exe = (name, code) => fs.writeFileSync(at('bin', name), `#!${process.execPath}\n${code}`, { mode: 0o755 });
  exe('gh', `const fs=require('fs');const a=process.argv.slice(2);const body=a.includes('--input')?fs.readFileSync(0,'utf8'):'';
    fs.appendFileSync(${JSON.stringify(at('calls'))},JSON.stringify({path:a[1],method:a[3],body:body&&JSON.parse(body)})+'\\n');
    console.log(/pulls/.test(a[1])?fs.readFileSync(${JSON.stringify(at('pr.json'))},'utf8'):a[3]==='GET'?'[]':'{}');`);
  exe('claude', `const fs=require('fs');fs.writeFileSync(${JSON.stringify(at('seen.json'))},JSON.stringify({env:Object.keys(process.env),args:process.argv.slice(2),diff:fs.readFileSync('cambios.diff','utf8'),pr:fs.readdirSync('pr')}));
    console.log(fs.readFileSync(${JSON.stringify(at('answer.json'))},'utf8'));`);
  fs.writeFileSync(at('reglas.md'), 'reglas');
  const run = (step, extra) =>
    spawnSync(process.execPath, [SCRIPT, step], {
      encoding: 'utf8',
      env: { PATH: `${at('bin')}${path.delimiter}${process.env.PATH}`, HOME: root, GITHUB_REPOSITORY: 'o/r', RUN_URL: 'https://x', GITHUB_OUTPUT: at('out'), PR: '7', SHA: sha, WORK: at('work'), RESULT: at('result.json'), RULES: at('reglas.md'), ...extra },
    });
  const codes = [run('prepare', { GH_TOKEN: 'permiso' }).status];
  const skipped = fs.readFileSync(at('out'), 'utf8').includes('review=false');
  if (!skipped) codes.push(run('review', { CLAUDE_CODE_OAUTH_TOKEN: token, GH_TOKEN: 'permiso' }).status, run('publish', { GH_TOKEN: 'permiso' }).status);
  const calls = fs.readFileSync(at('calls'), 'utf8').trim().split('\n').map((l) => JSON.parse(l));
  const seen = fs.existsSync(at('seen.json')) ? JSON.parse(fs.readFileSync(at('seen.json'), 'utf8')) : null;
  fs.rmSync(root, { recursive: true, force: true });
  return { codes, seen, states: calls.filter((c) => /statuses/.test(c.path)).map((c) => c.body.state), comments: calls.filter((c) => /comments$/.test(c.path) && c.method === 'POST') };
}
const posix = { skip: process.platform === 'win32' ? 'los ejecutables de mentira son de Linux/macOS' : false };

test('de punta a punta: comenta y pone el veredicto', posix, () => {
  const bad = flow({ answer: { structured_output: { resumen: 'r', hallazgos: [grave] } } });
  assert.deepEqual(bad.states, ['pending', 'failure']);
  assert.equal(bad.comments.length, 1);
  assert.deepEqual(flow({ answer: { structured_output: { resumen: 'r', hallazgos: [] } } }).states, ['pending', 'success']);
});

test('Claude no recibe el permiso de GitHub, ni enlaces simbólicos, ni herramientas que ejecuten', posix, () => {
  const { seen } = flow({ answer: { structured_output: { resumen: 'r', hallazgos: [] } } });
  assert.ok(!seen.env.includes('GH_TOKEN'));
  assert.deepEqual(seen.pr, ['a.json']);
  assert.match(seen.diff, /\+\{"a":"dos"\}/);
  assert.equal(seen.args[seen.args.indexOf('--tools') + 1], 'Read,Grep,Glob');
  assert.ok(seen.args.includes('--restricted'));
});

test('si Claude falla o falta la clave, queda en error, nunca en verde', posix, () => {
  for (const r of [flow({ answer: { is_error: true, result: 'límite de uso' } }), flow({ answer: {}, token: '' })]) {
    assert.deepEqual(r.states, ['pending', 'error']);
    assert.equal(r.comments.length, 0);
    assert.deepEqual(r.codes, [0, 1, 1]);
  }
});

test('la etiqueta saltea la revisión', posix, () =>
  assert.deepEqual(flow({ labels: ['revisado-a-mano'] }).states, ['success']));
