// La página web del repositorio y los textos que se arman con los datos.
//
//   node tools/site.mjs [--out site]   arma la página (HTML estático, sin dependencias) en `site/`
//   node tools/site.mjs --docs         reescribe `llms.txt` y la tabla de idiomas de los README
//
// Todo sale de `data/languages.json`: un idioma nuevo aparece solo en la página, en `llms.txt` y en los
// README. Sus textos de interfaz son opcionales (`tools/site/strings.json`); sin ellos, la página de ese
// idioma se muestra en inglés, con los nombres en su idioma.

import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
export const SITE = 'https://frantarelli.github.io/dnd-srd-i18n/';
export const REPO = 'https://github.com/Frantarelli/dnd-srd-i18n';
const CATALOGS = ['spells', 'monsters', 'classes', 'origin', 'items', 'magicitems', 'glossary'];

const read = (f) => fs.readFileSync(path.join(ROOT, f), 'utf8');
const json = (f) => JSON.parse(read(f));
const strings = json('tools/site/strings.json');
const { version } = json('package.json');
const languages = json('data/languages.json').languages;

const esc = (s) =>
  String(s).replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' })[c]);
const fill = (s, vars) => s.replace(/\{(\w+)\}/g, (all, k) => vars[k] ?? all);
const number = (n, lang) => n.toLocaleString(lang, { useGrouping: 'always' });

/** El nombre de un idioma, dicho en otro («español» en la página en español, «Spanish» en la inglesa). */
export const languageName = (code, inLang) => {
  try {
    return new Intl.DisplayNames([inLang], { type: 'language' }).of(code) ?? code;
  } catch {
    return languages[code]?.name ?? code;
  }
};
const cap = (s) => s.charAt(0).toUpperCase() + s.slice(1);
const list = (inLang) =>
  new Intl.ListFormat(inLang, { type: 'conjunction' }).format(
    ['en', ...Object.keys(languages)].map((l) => languageName(l, inLang)),
  );
const percent = (l) => `${Math.floor(l.coverage * 100)} %`;

/** Las entradas con nombre propio de un catálogo: `{ id, en, name, summary }`. */
export function entriesOf(catalog, lang) {
  const en = json(`data/en/${catalog}.json`);
  const file = path.join(ROOT, `data/${lang}/${catalog}.json`);
  const map = fs.existsSync(file) ? JSON.parse(fs.readFileSync(file, 'utf8')) : {};
  // El equipo incluye los objetos mágicos, que tienen su propia página.
  const magic = catalog === 'items' ? json('data/en/magicitems.json') : {};
  const deep = ['classes', 'origin', 'glossary'].includes(catalog);
  const out = [];
  for (const key of Object.keys(en)) {
    if (!key.endsWith('.name') || !map[key] || key in magic) continue;
    const id = key.slice(0, -'.name'.length);
    if (!deep && id.includes('.')) continue; // las acciones de una criatura no son una entrada
    out.push({ id, en: en[key], name: map[key], summary: map[`${id}.summary`] ?? '' });
  }
  return out.sort((a, b) => a.name.localeCompare(b.name, lang));
}

const CSS = `
:root{color-scheme:light dark;--bg:#fbfaf7;--ink:#1d2321;--soft:#5b6560;--line:#dcdfd8;--accent:#0b6b57;--code:#f0f1ec}
@media(prefers-color-scheme:dark){:root{--bg:#141816;--ink:#e8ebe6;--soft:#a0aaa4;--line:#2f3632;--accent:#6fd0b6;--code:#1e2421}}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.6 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}
.wrap{max-width:860px;margin:0 auto;padding:0 20px}
header .wrap{display:flex;flex-wrap:wrap;gap:4px 20px;align-items:center;justify-content:space-between;padding-top:18px;padding-bottom:18px}
header{border-bottom:1px solid var(--line)}
nav{display:flex;flex-wrap:wrap;gap:4px 18px}
a{color:var(--accent);text-underline-offset:3px}
header a{text-decoration:none;padding:6px 0}header a:hover{text-decoration:underline}
.brand{font-weight:650;color:var(--ink)}
h1{font-size:clamp(1.8rem,5vw,2.6rem);line-height:1.15;letter-spacing:-.02em;margin:48px 0 16px;text-wrap:balance}
h2{font-size:1.35rem;line-height:1.3;margin:48px 0 12px}h3{font-size:1.05rem;margin:24px 0 4px}
p{margin:0 0 14px;max-width:68ch}.lead{font-size:1.15rem;color:var(--soft)}
pre{background:var(--code);border-radius:8px;padding:14px 16px;overflow-x:auto;font-size:.86rem;line-height:1.55}
.cards{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(240px,100%),1fr));gap:12px;padding:0;margin:16px 0;list-style:none}
.cards a{display:block;border:1px solid var(--line);border-radius:10px;padding:14px 16px;text-decoration:none;font-weight:600}
.cards a:hover{border-color:var(--accent)}.cards span{display:block;color:var(--soft);font-weight:400;font-size:.9rem}
.table{overflow-x:auto}table{width:100%;border-collapse:collapse;font-size:.95rem}
th,td{text-align:start;vertical-align:top;padding:10px 14px 10px 0;border-bottom:1px solid var(--line)}
th{color:var(--soft);font-weight:600}td:first-child{font-weight:600}.sum{color:var(--soft)}
label{display:block;font-weight:600;margin:20px 0 6px}
input{width:100%;max-width:420px;font:inherit;color:inherit;background:transparent;border:1px solid var(--soft);border-radius:8px;padding:10px 12px;min-height:44px}
:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
.names{margin-top:20px}tr:target{background:var(--code)}
footer{border-top:1px solid var(--line);margin-top:64px;padding:24px 0 48px;color:var(--soft);font-size:.9rem;overflow-wrap:anywhere}
@media(max-width:560px){.names thead{display:none}.names tr{display:block;border-bottom:1px solid var(--line);padding:10px 0}.names td{display:block;border:0;padding:0}}
`;

const FILTER = `const q=document.getElementById('q'),rows=[...document.querySelectorAll('tbody tr')],none=document.getElementById('none');
const plain=s=>s.normalize('NFD').replace(/[\\u0300-\\u036f]/g,'').toLowerCase();
const texts=rows.map(r=>plain(r.cells[0].textContent+' '+r.cells[1].textContent));
q.addEventListener('input',()=>{const v=plain(q.value.trim());let n=0;rows.forEach((r,i)=>{r.hidden=!texts[i].includes(v);if(!r.hidden)n++});none.hidden=n>0});`;

/** Una página. `up` = cómo volver a la raíz del sitio desde ella. */
function page({ lang, ui, title, description, url, up, alternates, body, ld, script = '' }) {
  const t = strings[ui];
  const home = lang === 'en' ? up || './' : `${up}${lang}/`;
  const others = ['en', ...Object.keys(languages)]
    .filter((l) => l !== lang)
    .map((l) => `<a href="${l === 'en' ? up || './' : `${up}${l}/`}" lang="${l}" hreflang="${l}">${esc(l === 'en' ? 'English' : languages[l].name)}</a>`)
    .join('');
  return `<!doctype html>
<html lang="${ui}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>${esc(title)}</title>
<meta name="description" content="${esc(description)}">
<link rel="canonical" href="${SITE}${url}">
${alternates.map(([l, u]) => `<link rel="alternate" hreflang="${l}" href="${SITE}${u}">`).join('\n')}
<meta property="og:type" content="website">
<meta property="og:title" content="${esc(title)}">
<meta property="og:description" content="${esc(description)}">
<meta property="og:url" content="${SITE}${url}">
<style>${CSS}</style>
${ld ? `<script type="application/ld+json">${JSON.stringify(ld).replace(/</g, '\\u003c')}</script>` : ''}
</head>
<body>
<header><div class="wrap"><a class="brand" href="${home}">dnd-srd-i18n</a><nav>${others}<a href="${REPO}">GitHub</a></nav></div></header>
<main class="wrap">
${body}
</main>
<footer><div class="wrap"><p>${esc(t.attribution)}</p></div></footer>
${script ? `<script>${script}</script>` : ''}
</body>
</html>
`;
}

function dataset(ui) {
  const t = strings[ui];
  return {
    '@context': 'https://schema.org',
    '@type': 'Dataset',
    name: t.homeTitle,
    description: fill(t.homeDescription, { languages: list(ui) }),
    url: SITE + (ui === 'en' ? '' : `${ui}/`),
    sameAs: REPO,
    version,
    inLanguage: ['en', ...Object.keys(languages)],
    license: 'https://creativecommons.org/licenses/by/4.0/',
    isAccessibleForFree: true,
    creator: { '@type': 'Person', name: 'Frantarelli', url: 'https://github.com/Frantarelli' },
    isBasedOn: 'https://www.dndbeyond.com/srd',
    keywords: json('package.json').keywords,
    distribution: Object.keys(languages).flatMap((l) =>
      catalogsOf(l).map((c) => ({
        '@type': 'DataDownload',
        name: `${l}/${c}.json`,
        encodingFormat: 'application/json',
        contentUrl: `${SITE}data/${l}/${c}.json`,
      })),
    ),
  };
}

/** Los catálogos que un idioma ya tiene: uno a medias no enlaza páginas vacías. */
const catalogsOf = (lang) => CATALOGS.filter((c) => languages[lang].catalogs[c].translated > 0);

/** Todos los archivos del sitio: ruta → contenido. */
export function build() {
  const files = {};
  const codes = Object.keys(languages);
  const homes = [['en', ''], ...codes.map((l) => [l, `${l}/`]), ['x-default', '']];
  for (const lang of ['en', ...codes]) {
    const ui = strings[lang] ? lang : 'en';
    const t = strings[ui];
    const up = lang === 'en' ? '' : '../';
    const vars = { languages: list(ui) };
    // En la portada en inglés se muestran los nombres de todos los idiomas; en las demás, los del suyo.
    const shown = lang === 'en' ? codes : [lang];
    const sample = json(`data/${lang === 'en' ? codes[0] : lang}/spells.json`);
    const body = `<h1>${esc(t.homeTitle)}</h1>
<p class="lead">${esc(t.lead)}</p>
<h2>${esc(t.languages)}</h2>
<div class="table"><table><thead><tr><th>${esc(t.language)}</th><th>${esc(t.coverage)}</th></tr></thead><tbody>
<tr><td>${esc(cap(languageName('en', ui)))} (<code>en</code>)</td><td>${esc(t.source)}</td></tr>
${codes.map((l) => `<tr><td>${esc(cap(languageName(l, ui)))} (<code>${l}</code>)</td><td>${percent(languages[l])} · ${esc(fill(t.texts, { n: number(languages[l].translated, ui) }))}</td></tr>`).join('\n')}
</tbody></table></div>
${shown
  .map((l) => {
    const name = languageName(l, ui);
    return `<h2>${esc(t.browse)}${shown.length > 1 || lang === 'en' ? ` · ${esc(name)}` : ''}</h2>
<p>${esc(fill(t.browseLead, { language: name }))}</p>
<ul class="cards">${catalogsOf(l).map((c) => `<li><a href="${lang === 'en' ? `${l}/` : ''}${c}/">${esc(t.catalogs[c])}<span>${esc(fill(t.entries, { n: number(entriesOf(c, l).length, ui) }))}</span></a></li>`).join('')}</ul>`;
  })
  .join('\n')}
<h2>${esc(t.use)}</h2>
<p>${esc(t.useNpm)}</p>
<pre><code>npm install dnd-srd-i18n</code></pre>
<p>${esc(t.useFile)} <a href="${REPO}/releases/latest">ZIP</a> · ${catalogsOf(lang === 'en' ? codes[0] : lang).map((c) => `<a href="${up}data/${lang === 'en' ? codes[0] : lang}/${c}.json">${c}.json</a>`).join(' · ')}</p>
<h3>${esc(t.example)}</h3>
<pre><code>${esc(`data/en/spells.json\n{ "fireball.name": "${json('data/en/spells.json')['fireball.name']}" }\n\ndata/${lang === 'en' ? codes[0] : lang}/spells.json\n{ "fireball.name": "${sample['fireball.name'] ?? ''}" }`)}</code></pre>
<h2>${esc(t.questions)}</h2>
${t.faq.map(([q, a]) => `<h3>${esc(q)}</h3>\n<p>${esc(fill(a, vars))}</p>`).join('\n')}
<p><a href="${REPO}">${esc(t.repo)}</a></p>`;
    files[lang === 'en' ? 'index.html' : `${lang}/index.html`] = page({
      lang,
      ui,
      title: t.homeTitle,
      description: fill(t.homeDescription, vars),
      url: lang === 'en' ? '' : `${lang}/`,
      up,
      alternates: homes,
      body,
      ld: dataset(ui),
    });
    if (lang === 'en') continue;
    for (const c of catalogsOf(lang)) {
      const entries = entriesOf(c, lang);
      if (!entries.length) continue;
      const name = languageName(lang, ui);
      const summaries = entries.some((e) => e.summary);
      const title = fill(t.catalogTitle, { catalog: t.catalogs[c], language: name });
      files[`${lang}/${c}/index.html`] = page({
        lang,
        ui,
        title,
        description: fill(t.catalogDescription, { catalog: t.catalogs[c].toLowerCase(), language: name, n: number(entries.length, ui) }),
        url: `${lang}/${c}/`,
        up: '../../',
        alternates: [],
        script: FILTER,
        body: `<h1>${esc(title)}</h1>
<p class="lead">${esc(fill(t.entries, { n: number(entries.length, ui) }))} · <a href="../../data/${lang}/${c}.json">${esc(t.file)}</a></p>
<label for="q">${esc(t.filter)}</label><input id="q" type="search" autocomplete="off">
<p id="none" hidden>${esc(t.none)}</p>
<table class="names"><thead><tr><th>${esc(cap(name))}</th><th>${esc(cap(languageName('en', ui)))}</th>${summaries ? `<th>${esc(t.summary)}</th>` : ''}</tr></thead><tbody>
${entries.map((e) => `<tr id="${esc(e.id)}"><td lang="${lang}">${esc(e.name)}</td><td lang="en">${esc(e.en)}</td>${summaries ? `<td class="sum" lang="${lang}">${esc(e.summary.replace(/\*/g, ''))}</td>` : ''}</tr>`).join('\n')}
</tbody></table>`,
      });
    }
  }
  const pages = Object.keys(files).map((f) => f.replace(/index\.html$/, ''));
  files['sitemap.xml'] = `<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
${pages.map((p) => `<url><loc>${SITE}${p}</loc></url>`).join('\n')}
</urlset>
`;
  files['llms.txt'] = llms();
  return files;
}

/** `llms.txt`: qué es esto, para un asistente de IA que llega al repositorio o a la página. */
export function llms() {
  const en = strings.en;
  const codes = Object.keys(languages);
  return `# dnd-srd-i18n

> ${fill(en.homeDescription, { languages: list('en') })}

- Repository: ${REPO}
- Website: ${SITE}
- Current version: ${version}
- Rules: System Reference Document 5.2.1 (D&D 2024 rules, "5.5e"). It does not include SRD 5.1 or content from commercial books.
- License: CC-BY-4.0 for the texts, MIT for the tools. Attribution is required.
- Status: unofficial. Spanish was translated and reviewed with AI help against the official Spanish SRD; no full human review yet.

## Languages

- English (\`en\`): source text
${codes.map((l) => `- ${languageName(l, 'en')} (\`${l}\`, ${languages[l].name}): ${percent(languages[l])} complete, ${number(languages[l].translated, 'en')} texts`).join('\n')}

New languages are added as a new \`data/<code>/\` folder with the same keys. The current list is always in [languages.json](${SITE}data/languages.json).

## Data

Flat JSON files, \`key → text\`, with the same keys in every language (for example \`fireball.name\`, \`fireball.desc\`, \`fireball.summary\`).

${codes.map((l) => catalogsOf(l).map((c) => `- [${languageName(l, 'en')}: ${en.catalogs[c].toLowerCase()}](${SITE}data/${l}/${c}.json)`).join('\n')).join('\n')}

## Docs

- [README in English](${REPO}/blob/main/README.en.md): how to use and contribute
- [README en español](${REPO}/blob/main/README.md)
- [Format reference](${REPO}/blob/main/docs/FORMATO.md) (Spanish)
- [Integration guide](${REPO}/blob/main/docs/INTEGRACION.md) (Spanish)
- [Attribution](${REPO}/blob/main/ATTRIBUTION.md)

## En español

${fill(strings.es.homeDescription, { languages: list('es') })}
`;
}

const START = '<!-- idiomas:inicio (lo escribe `npm run docs`) -->';
const END = '<!-- idiomas:fin -->';

/** Los README con la tabla de idiomas y la versión al día. */
export function readmes() {
  const out = {};
  for (const [file, ui, head, done, src] of [
    ['README.md', 'es', '| Idioma | Estado |', 'textos', 'texto original del SRD'],
    ['README.en.md', 'en', '| Language | Status |', 'texts', 'source text of the SRD'],
  ]) {
    const rows = Object.entries(languages).map(
      ([l, v]) => `| ${cap(languageName(l, ui))} (\`${l}\`) | ${percent(v)}, ${number(v.translated, ui)} ${done} |`,
    );
    const table = [START, head, '|---|---|', `| ${cap(languageName('en', ui))} (\`en\`) | ${src} |`, ...rows, END].join('\n');
    const text = read(file);
    const a = text.indexOf(START);
    const b = text.indexOf(END);
    if (a < 0 || b < 0) throw new Error(`${file}: faltan las marcas de la tabla de idiomas`);
    out[file] = text.slice(0, a) + table + text.slice(b + END.length);
  }
  return out;
}

if (process.argv[1] && fileURLToPath(import.meta.url) === path.resolve(process.argv[1])) {
  if (process.argv.includes('--docs')) {
    const docs = { ...readmes(), 'llms.txt': llms() };
    for (const [f, text] of Object.entries(docs)) fs.writeFileSync(path.join(ROOT, f), text);
    console.log(`Al día: ${Object.keys(docs).join(', ')}`);
  } else {
    const i = process.argv.indexOf('--out');
    const out = path.resolve(i > 0 ? process.argv[i + 1] : path.join(ROOT, 'site'));
    const files = build();
    for (const [f, text] of Object.entries(files)) {
      fs.mkdirSync(path.dirname(path.join(out, f)), { recursive: true });
      fs.writeFileSync(path.join(out, f), text);
    }
    for (const l of ['en', ...Object.keys(languages)]) {
      fs.mkdirSync(path.join(out, 'data', l), { recursive: true });
      for (const f of fs.readdirSync(path.join(ROOT, 'data', l)))
        if (f.endsWith('.json') && !f.startsWith('_')) fs.copyFileSync(path.join(ROOT, 'data', l, f), path.join(out, 'data', l, f));
    }
    for (const f of ['languages.json', 'VERSION.json']) fs.copyFileSync(path.join(ROOT, 'data', f), path.join(out, 'data', f));
    console.log(`${Object.keys(files).length} archivos en ${out}`);
  }
}
