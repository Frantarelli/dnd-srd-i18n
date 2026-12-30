// El revisor (review-pr.mjs), sin red: un `gh` y un `claude` de mentira en el PATH y un repositorio temporal.
// Lo que importa: nunca queda en verde sin una revisión completa, y el contenido del PR no puede abusarlo.

import assert from 'node:assert/strict';
import { execFileSync, spawnSync } from 'node:child_process';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { test } from 'node:test';
import {
  buildPrompt,
  comment,
  lastResult,
  nextStep,
  parseReview,
  requestReview,
  safe,
  usageText,
  verdict,
} from '../review-pr.mjs';

const SCRIPT = fileURLToPath(new URL('../review-pr.mjs', import.meta.url));
const grave = {
  gravedad: 'grave',
  archivo: 'a.json',
  linea: 3,
  problema: 'mal',
  sugerencia: 'bien',
};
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
  const text = safe(
    `${key} @alguien <img src=x> ![a](https://malo.test/x) hthttps://tps://b.test www.c.test`,
  );
  for (const bad of [key, '@alguien', '<img', '](', '://', 'www.'])
    assert.ok(!text.includes(bad), bad);
  const body = comment(
    { resumen: `ver ${key}`, hallazgos: [{ ...grave, archivo: key }] },
    'abcdef1234',
  );
  assert.ok(!body.includes(key));
  assert.match(body, /abcdef1/);
});

test('las reglas del repositorio llegan al revisor', () =>
  assert.match(buildPrompt('REGLA-X'), /REGLA-X/));

/** Corre los tres pasos como el flujo de GitHub. `answer` es lo que contesta el Claude de mentira. */
function flow({ answer, skip = '', token = 'clave-de-prueba' }) {
  const root = fs.mkdtempSync(path.join(os.tmpdir(), 'revision-'));
  const at = (...p) => path.join(root, ...p);
  for (const d of ['bin', 'work', 'origin']) fs.mkdirSync(at(d));
  const git = (cwd, ...a) =>
    execFileSync(
      'git',
      ['-c', 'user.name=t', '-c', 'user.email=t@t', '-c', 'commit.gpgsign=false', ...a],
      { cwd, encoding: 'utf8' },
    ).trim();
  git(at('origin'), 'init', '-q', '-b', 'main');
  fs.writeFileSync(at('origin', 'a.json'), '{"a":"uno"}\n');
  git(at('origin'), 'add', '-A');
  git(at('origin'), 'commit', '-qm', 'base');
  git(at('origin'), 'checkout', '-qb', 'cambio');
  fs.writeFileSync(at('origin', 'a.json'), '{"a":"dos"}\n');
  fs.writeFileSync(at('origin', 'nul.mjs'), 'const x = "\0";\nconst flojo = true;\n');
  fs.writeFileSync(at('origin', '.gitattributes'), '*.json -diff\n');
  fs.writeFileSync(at('origin', 'foto.PNG'), 'BYTES');
  fs.symlinkSync('/etc/passwd', at('origin', 'trampa'));
  git(at('origin'), 'add', '-A');
  git(at('origin'), 'commit', '-qm', 'cambio');
  const sha = git(at('origin'), 'rev-parse', 'HEAD');
  git(root, 'clone', '-q', at('origin'), at('work', 'pr'));

  fs.writeFileSync(
    at('pr.json'),
    JSON.stringify({
      title: 't',
      body: null,
      head: { sha },
      base: { ref: 'main' },
    }),
  );
  fs.writeFileSync(at('answer.json'), JSON.stringify(answer ?? {}));
  const exe = (name, code) =>
    fs.writeFileSync(at('bin', name), `#!${process.execPath}\n${code}`, { mode: 0o755 });
  exe(
    'gh',
    `const fs=require('fs');const a=process.argv.slice(2);const body=a.includes('--input')?fs.readFileSync(0,'utf8'):'';
    fs.appendFileSync(${JSON.stringify(at('calls'))},JSON.stringify({path:a[1],method:a[3],body:body&&JSON.parse(body)})+'\\n');
    console.log(/pulls/.test(a[1])?fs.readFileSync(${JSON.stringify(at('pr.json'))},'utf8'):a[3]==='GET'?'[]':'{}');`,
  );
  exe(
    'claude',
    `const fs=require('fs');fs.writeFileSync(${JSON.stringify(at('seen.json'))},JSON.stringify({env:Object.keys(process.env),args:process.argv.slice(2),diff:fs.readFileSync('cambios.diff','utf8'),pr:fs.readdirSync('pr')}));
    console.log(fs.readFileSync(${JSON.stringify(at('answer.json'))},'utf8'));`,
  );
  fs.writeFileSync(at('reglas.md'), 'reglas');
  const run = (step, extra) =>
    spawnSync(process.execPath, [SCRIPT, step], {
      encoding: 'utf8',
      env: {
        PATH: `${at('bin')}${path.delimiter}${process.env.PATH}`,
        HOME: root,
        GITHUB_REPOSITORY: 'o/r',
        RUN_URL: 'https://x',
        GITHUB_OUTPUT: at('out'),
        PR: '7',
        SKIP: skip,
        SHA: sha,
        WORK: at('work'),
        RESULT: at('result.json'),
        RULES: at('reglas.md'),
        ...extra,
      },
    });
  const codes = [run('prepare', { GH_TOKEN: 'permiso' }).status];
  const skipped = fs.readFileSync(at('out'), 'utf8').includes('review=false');
  if (!skipped)
    codes.push(
      run('review', { CLAUDE_CODE_OAUTH_TOKEN: token, GH_TOKEN: 'permiso' }).status,
      run('publish', { GH_TOKEN: 'permiso' }).status,
    );
  const calls = fs
    .readFileSync(at('calls'), 'utf8')
    .trim()
    .split('\n')
    .map((l) => JSON.parse(l));
  const seen = fs.existsSync(at('seen.json'))
    ? JSON.parse(fs.readFileSync(at('seen.json'), 'utf8'))
    : null;
  fs.rmSync(root, { recursive: true, force: true });
  return {
    codes,
    seen,
    states: calls.filter((c) => /statuses/.test(c.path)).map((c) => c.body.state),
    comments: calls.filter((c) => /comments$/.test(c.path) && c.method === 'POST'),
  };
}
const posix = {
  skip: process.platform === 'win32' ? 'los ejecutables de mentira son de Linux/macOS' : false,
};

test('de punta a punta: comenta y pone el veredicto', posix, () => {
  const bad = flow({ answer: { structured_output: { resumen: 'r', hallazgos: [grave] } } });
  assert.deepEqual(bad.states, ['pending', 'failure']);
  assert.equal(bad.comments.length, 1);
  assert.deepEqual(
    flow({ answer: { structured_output: { resumen: 'r', hallazgos: [] } } }).states,
    ['pending', 'success'],
  );
});

test(
  'Claude no recibe el permiso de GitHub, ni enlaces simbólicos, ni herramientas que ejecuten',
  posix,
  () => {
    const { seen } = flow({ answer: { structured_output: { resumen: 'r', hallazgos: [] } } });
    assert.ok(!seen.env.includes('GH_TOKEN'));
    assert.deepEqual(seen.pr, ['.gitattributes', 'a.json', 'foto.PNG', 'nul.mjs']);
    assert.match(seen.diff, /\+\{"a":"dos"\}/);
    assert.equal(seen.args[seen.args.indexOf('--tools') + 1], 'Read,Grep,Glob');
    assert.ok(seen.args.includes('--restricted'));
  },
);

test('si Claude falla o falta la clave, queda en error, nunca en verde', posix, () => {
  for (const r of [
    flow({ answer: { is_error: true, result: 'límite de uso' } }),
    flow({ answer: {}, token: '' }),
  ]) {
    assert.deepEqual(r.states, ['pending', 'error']);
    assert.equal(r.comments.length, 0);
    assert.deepEqual(r.codes, [0, 1, 1]);
  }
});

test('saltear deja verde sin gastar una revisión', posix, () => {
  const r = flow({ skip: 'true' });
  assert.deepEqual(r.states, ['success']);
  assert.equal(r.seen, null);
});

test(
  'el diff muestra lo que un NUL o un .gitattributes esconderían, y no vuelca imágenes',
  posix,
  () => {
    const { seen } = flow({ answer: { structured_output: { resumen: 'r', hallazgos: [] } } });
    assert.match(seen.diff, /\+const flojo = true;/);
    assert.match(seen.diff, /\+\{"a":"dos"\}/);
    assert.ok(!seen.diff.includes('\0'));
    assert.ok(!seen.diff.includes('BYTES'));
  },
);

test('el consumo se anota, y si falta no se inventa', () => {
  const usage = {
    input_tokens: 10,
    cache_creation_input_tokens: 90,
    cache_read_input_tokens: 900,
    output_tokens: 50,
  };
  const text = usageText({ usage, total_cost_usd: 0.123 });
  assert.match(text, /1\.000 tokens leídos \(900 de caché\) y 50 escritos.*0\.12/);
  assert.match(comment({ resumen: 'x', hallazgos: [], consumo: text }, 'abcdef1'), /1\.000 tokens/);
  assert.match(usageText({}), /no lo informó/);
});

test('se gasta una revisión solo si el commit no tiene resultado', () => {
  const at = (state) => ({ state, created_at: new Date().toISOString() });
  assert.equal(nextStep(null), 'ask');
  assert.equal(nextStep(at('error')), 'ask');
  assert.equal(nextStep(at('success')), 'use');
  assert.equal(nextStep(at('failure')), 'use');
  assert.equal(nextStep(at('pending')), 'wait');
  assert.equal(nextStep({ state: 'pending', created_at: '2020-01-01T00:00:00Z' }), 'ask');
  assert.equal(nextStep(at('failure'), { skip: true }), 'ask');
  assert.equal(nextStep(at('failure'), { again: true }), 'ask');
});

test('un resultado puesto a mano no cuenta', () => {
  const mine = { context: 'revision-claude', state: 'success', creator: { login: 'alguien' } };
  const bot = { ...mine, state: 'failure', creator: { login: 'github-actions[bot]' } };
  assert.equal(lastResult([mine]), null);
  assert.equal(lastResult([mine, bot]), bot);
});

test('pedir la revisión: la dispara una vez, espera el resultado nuevo y nota un commit nuevo', async () => {
  const bot = (id, state) => ({
    id,
    state,
    description: state,
    context: 'revision-claude',
    created_at: new Date().toISOString(),
    creator: { login: 'github-actions[bot]' },
  });
  const fake = (rounds, heads = ['s']) => {
    const asked = [];
    const call = (path, ...rest) => {
      if (path.startsWith('pulls/'))
        return { head: { sha: heads.length > 1 ? heads.shift() : heads[0] } };
      if (path.includes('/dispatches')) return void asked.push(rest);
      return rounds.length > 1 ? rounds.shift() : rounds[0];
    };
    return { asked, call };
  };
  const old = bot(1, 'error');
  const a = fake([[old], [old], [bot(2, 'pending'), old], [bot(3, 'failure'), old]]);
  assert.equal((await requestReview(7, { api: a.call, every: 0 })).state, 'failure');
  assert.equal(a.asked.length, 1);
  assert.ok(a.asked[0].includes('ref=main'));
  const b = fake([[bot(1, 'success')]]);
  assert.equal((await requestReview(7, { api: b.call, every: 0 })).state, 'success');
  assert.equal(b.asked.length, 0);
  await assert.rejects(
    requestReview(7, { api: fake([[]], ['s', 'otro']).call, every: 0 }),
    /otro commit/,
  );
});
