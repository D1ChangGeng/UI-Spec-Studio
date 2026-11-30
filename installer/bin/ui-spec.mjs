#!/usr/bin/env node
// Self-contained distribution installer: never clones or downloads a source repository.
import { readFile, writeFile, readdir, mkdir, mkdtemp, rename, rm, rmdir, lstat, readlink, open } from 'node:fs/promises';
import { createHash, randomUUID } from 'node:crypto';
import { homedir } from 'node:os';
import { dirname, join, resolve, isAbsolute } from 'node:path';
import { fileURLToPath } from 'node:url';
import { createPresentation } from '../lib/experience.mjs';

const root = fileURLToPath(new URL('../', import.meta.url));
const payload = join(root, 'payload');
const receiptFile = '.ui-spec-install.json';
const sha = (bytes) => createHash('sha256').update(bytes).digest('hex');

const LEGACY_CODEX_ROLES = new Set([
  'agents/ui_researcher.toml',
  'agents/ui_integrator.toml',
  'agents/ui_challenger.toml',
  'agents/ui_experience_observer.toml',
]);
const LEGACY_CODEX_RECEIPT = 'ui-spec-studio/installation.json';
const LEGACY_CODEX_LOCK = 'ui-spec-studio/install.lock';
const LEGACY_CODEX_CONFIG = 'config.toml';
const CODEX_CONFIG_BEGIN = '# >>> UI Spec Studio managed role registrations >>>\n';
const CODEX_CONFIG_END = '# <<< UI Spec Studio managed role registrations <<<\n';

function helpText(lang) {
  const chinese = (lang || Intl.DateTimeFormat().resolvedOptions().locale).toLowerCase().startsWith('zh');
  return (chinese ? [
    'UI Spec Studio',
    '安装：npx --yes ui-spec-studio@latest',
    '',
    '用法：ui-spec install|status|uninstall [选项]',
    '  --agent TOOL       Codex、Claude Code、Cursor、OpenCode 或 Antigravity',
    '  --project PATH     安装到指定项目（默认当前项目）',
    '  --global           安装到当前用户的所有项目',
    '  --migrate          备份并替换旧安装',
    '  --upgrade          更新由本安装器安装的版本',
    '  --adopt            保留并使用一致的现有文件',
    '  --dry-run          仅预览，不修改文件',
    '  --lang en|zh       选择语言',
    '  --no-tui | --json  非交互模式',
  ] : [
    'UI Spec Studio',
    'Install: npx --yes ui-spec-studio@latest',
    '',
    'Usage: ui-spec install|status|uninstall [options]',
    '  --agent TOOL       Codex, Claude Code, Cursor, OpenCode or Antigravity',
    '  --project PATH     Install into a project (default: current project)',
    '  --global           Install for all projects of this user',
    '  --migrate          Back up and replace an existing installation',
    '  --upgrade          Update a version installed by this tool',
    '  --adopt            Keep and use identical existing files',
    '  --dry-run          Preview without changing files',
    '  --lang en|zh       Choose a language',
    '  --no-tui | --json  Non-interactive output',
  ]).join('\n') + '\n';
}

function fail(message) { throw new Error(message); }
function parse(argv) {
  const helpLanguage = (() => {
    const index = argv.indexOf('--lang');
    return index >= 0 ? argv[index + 1] : null;
  })();
  const first = argv.shift();
  const action = (!first || (first.startsWith('-') && !['-h', '--help', '--version', '-V'].includes(first)))
    ? 'install' : first;
  if (first?.startsWith('-') && action === 'install') argv.unshift(first);
  if (['--help', '-h', 'help'].includes(action) || argv.includes('--help') || argv.includes('-h'))
    return { action: 'help', lang: helpLanguage };
  if (['--version', '-V', 'version'].includes(action)) return { action: 'version' };
  if (!['install', 'status', 'uninstall'].includes(action)) fail(`Unknown action: ${action}`);
  const out = { action, agent: null, project: null, global: false, upgrade: false, migrate: false, adopt: false, yes: false, noTui: false, json: false, lang: null, dryRun: false };
  const once = new Set();
  while (argv.length) {
    const arg = argv.shift();
    if (once.has(arg)) fail(`Repeated flag: ${arg}`);
    once.add(arg);
    if (arg === '--agent') out.agent = argv.shift() || fail('Missing --agent value');
    else if (arg === '--project') out.project = argv.shift() || fail('Missing --project value');
    else if (arg === '--global') out.global = true;
    else if (arg === '--upgrade') out.upgrade = true;
    else if (arg === '--migrate') out.migrate = true;
    else if (arg === '--adopt') out.adopt = true;
    else if (arg === '--yes') out.yes = true;
    else if (arg === '--no-tui') out.noTui = true;
    else if (arg === '--json') out.json = true;
    else if (arg === '--lang') out.lang = argv.shift() || fail('Missing --lang value');
    else if (arg === '--dry-run') out.dryRun = true;
    else fail(`Unknown option: ${arg}`);
  }
  if (out.lang && !['zh', 'en', 'zh-CN', 'en-US'].includes(out.lang)) fail('Use --lang en or --lang zh');
  if (out.migrate && out.adopt) fail('--migrate and --adopt are mutually exclusive');
  if ((out.migrate || out.adopt || out.upgrade || out.yes) && action !== 'install') fail('Install-only option used with ' + action);
  if (out.project && out.global) fail('--project and --global are mutually exclusive');
  if (out.json) out.noTui = true;
  return out;
}
function safeRelative(p) {
  if (typeof p !== 'string' || !p || p.includes('\\') || isAbsolute(p) || p.split('/').some((x) => !x || x === '.' || x === '..')) fail(`Unsafe bundle path: ${p}`);
  return p;
}
async function regular(path) {
  try { const st = await lstat(path); if (!st.isFile() || st.isSymbolicLink()) fail(`Refusing non-regular file: ${path}`); return await readFile(path); }
  catch (e) { if (e.code === 'ENOENT') return null; throw e; }
}
async function isLinked(path, stat) {
  if (stat.isSymbolicLink()) return true;
  // Some Windows filesystem providers report junctions as directories from
  // lstat even though readlink still identifies their reparse-point target.
  if (process.platform === 'win32' && stat.isDirectory()) {
    try { await readlink(path); return true; }
    catch (e) {
      if (['EINVAL', 'UNKNOWN', 'ENOTSUP', 'EACCES'].includes(e.code)) return false;
      if (e.code === 'ENOENT') throw e;
      throw e;
    }
  }
  return false;
}
async function assertSafeAncestors(path, boundary) {
  const abs = resolve(path);
  const guard = resolve(boundary);
  const sep = process.platform === 'win32' ? '\\' : '/';
  if (abs !== guard && !abs.startsWith(guard + sep))
    fail('Skill path must stay inside the explicitly selected Harness scope');
  let current = abs;
  while (true) {
    try {
      const st = await lstat(current);
      if (await isLinked(current, st)) fail('Refusing linked destination ancestor: ' + current);
      if (!st.isDirectory()) fail('Refusing non-directory Skill destination: ' + current);
    } catch (e) { if (e.code !== 'ENOENT') throw e; }
    if (current === guard) break;
    current = dirname(current);
  }
}
async function assertSafeDestination(path, boundary, allowLeafLink = false) {
  const abs = resolve(path);
  const guard = resolve(boundary);
  const sep = process.platform === 'win32' ? '\\' : '/';
  if (abs !== guard && !abs.startsWith(guard + sep))
    fail('Skill path must stay inside the explicitly selected Harness scope');
  let current = abs;
  // Check the user-selected project/Harness root and every child path, but not
  // the operating system ancestors. macOS /var -> /private/var is a normal,
  // trusted system path alias, not a project-installed Skill symlink.
  while (true) {
    try {
      const st = await lstat(current);
      if (await isLinked(current, st)) {
        if (!(allowLeafLink && current === abs)) fail('Refusing linked destination ancestor: ' + current);
      } else if (!st.isDirectory()) fail('Refusing non-directory Skill destination: ' + current);
    } catch (e) { if (e.code !== 'ENOENT') throw e; }
    if (current === guard) break;
    current = dirname(current);
  }
}
async function listFiles(base, sub = '') {
  const result = [];
  for (const ent of await readdir(join(base, sub), { withFileTypes: true })) {
    const rel = sub ? `${sub}/${ent.name}` : ent.name;
    if (await isLinked(join(base, rel), await lstat(join(base, rel)))) fail('Refusing linked or unusual file: ' + rel);
    if (ent.isDirectory()) result.push(...await listFiles(base, rel));
    else if (ent.isFile()) result.push(rel);
    else fail(`Refusing linked or unusual file: ${join(base, rel)}`);
  }
  return result.sort();
}
async function verifyBundle() {
  const registry = JSON.parse((await readFile(join(root, 'harnesses.json'))).toString());
  const manifest = JSON.parse((await readFile(join(payload, 'manifest.json'))).toString());
  if (registry.schema_version !== 1 || manifest.schema_version !== 1 || !manifest.files || !Object.keys(registry.harnesses || {}).length) fail('Invalid distribution manifest');
  const declared = Object.keys(manifest.files).sort();
  const actual = (await listFiles(payload)).filter((x) => x !== 'manifest.json');
  if (JSON.stringify(declared) !== JSON.stringify(actual)) fail('Distribution contains unexpected or missing files');
  for (const rel of declared) {
    safeRelative(rel);
    if (!/^[a-f0-9]{64}$/.test(manifest.files[rel]) || sha(await readFile(join(payload, ...rel.split('/')))) !== manifest.files[rel]) fail(`Invalid distribution content: ${rel}`);
  }
  return { registry, manifest };
}
function legacyVersion(content) {
  const body = content.toString('utf8');
  const header = /^---\r?\n([\s\S]*?)\r?\n---/m.exec(body)?.[1] || '';
  if (!/^name:\s*ui-spec\s*$/m.test(header)) fail('Existing directory is not a recognizable ui-spec Skill; refusing to replace it');
  return /^\s*version:\s*["']?(\d+\.\d+\.\d+)/m.exec(header)?.[1] || null;
}
function backupLocation(target, backupName) {
  if (!/^ui-spec-\d{8}T\d{6}Z-[a-f0-9]{8}$/.test(backupName)) fail('Invalid backup identity in the installation receipt');
  return join(dirname(dirname(target)), 'ui-spec-studio', 'backups', backupName);
}
async function inspectTarget(target, next) {
  let stat;
  try { stat = await lstat(target); }
  catch (e) { if (e.code === 'ENOENT') return { exists: false, kind: 'absent', identical: false }; throw e; }
  if (await isLinked(target, stat)) return { exists: true, kind: 'legacy-link', identical: false, version: null };
  if (!stat.isDirectory()) fail('Existing Skill path is not a directory or link: ' + target);
  const old = await regular(join(target, receiptFile));
  if (!old) {
    const entry = await regular(join(target, 'SKILL.md'));
    if (!entry) fail('Existing directory has no regular SKILL.md; no changes made: ' + target);
    const version = legacyVersion(entry);
    let identical = false;
    try {
      const actual = await listFiles(target);
      const expected = Object.keys(next.files).sort();
      if (JSON.stringify(actual) === JSON.stringify(expected)) {
        identical = true;
        for (const name of expected) {
          const observed = await regular(join(target, ...name.split('/')));
          if (!observed || sha(observed) !== next.files[name]) { identical = false; break; }
        }
      }
    } catch (e) {
      if (!/Refusing linked or unusual file/.test(String(e.message))) throw e;
    }
    return { exists: true, kind: 'legacy', identical, version };
  }
  let receipt;
  try { receipt = JSON.parse(old.toString('utf8')); } catch { fail('Unreadable managed receipt; preserve the directory for inspection'); }
  if (![1, 2].includes(receipt.schema_version) || !receipt.files || typeof receipt.version !== 'string')
    fail('Unrecognized managed installation receipt; no changes made');
  const recorded = Object.keys(receipt.files).sort();
  const actual = (await listFiles(target)).filter(name => name !== receiptFile).sort();
  if (JSON.stringify(recorded) !== JSON.stringify(actual)) fail('Managed Skill has added or missing files; no changes made');
  for (const rel of recorded) {
    safeRelative(rel);
    const hash = receipt.files[rel];
    if (!/^[a-f0-9]{64}$/.test(hash) || sha(await readFile(join(target, ...rel.split('/')))) !== hash)
      fail('Managed Skill contains a modified file: ' + rel);
  }
  if (receipt.migration) backupLocation(target, receipt.migration.backupName);
  return {
    exists: true, kind: 'managed', version: receipt.version,
    identical: receipt.version === next.version && JSON.stringify(receipt.files) === JSON.stringify(next.files),
    migration: receipt.migration || null, adopted: receipt.adopted === true,
  };
}
function skillDirectory(spec, options) {
  const home = homedir();
  if (!options.global) return { target: resolve(options.projectRoot, ...safeRelative(spec.project_skill_dir).split('/')), boundary: options.projectRoot };
  let base;
  if (spec.user_base === 'home') base = home;
  else if (spec.user_base === 'xdg-config') base = process.env.XDG_CONFIG_HOME || (process.platform === 'win32' && process.env.APPDATA) || join(home, '.config');
  else if (spec.user_base === 'env-fallback' && spec.user_env && spec.user_fallback)
    base = process.env[spec.user_env] || join(home, safeRelative(spec.user_fallback));
  else fail('Invalid Harness user-scope configuration');
  return { target: resolve(base, ...safeRelative(spec.user_skill_dir).split('/')), boundary: base };
}
async function inspectLegacyShadow(spec, options, boundary) {
  if (!options.global || !spec.legacy_user_shadow_dir) return null;
  const shadowPath = resolve(boundary, ...safeRelative(spec.legacy_user_shadow_dir).split('/'));
  const guard = resolve(boundary);
  const sep = process.platform === 'win32' ? '\\' : '/';
  if (shadowPath !== guard && !shadowPath.startsWith(guard + sep))
    fail('Legacy shadow path must stay inside the selected user scope');
  await assertSafeAncestors(dirname(shadowPath), guard);
  let st;
  try { st = await lstat(shadowPath); }
  catch (e) { if (e.code === 'ENOENT') return null; throw e; }
  return { path: shadowPath, linked: await isLinked(shadowPath, st) };
}
async function removeLegacyShadow(shadow, boundary) {
  if (!shadow) return null;
  const guard = resolve(boundary);
  await assertSafeAncestors(dirname(shadow.path), guard);
  let st;
  try { st = await lstat(shadow.path); }
  catch (e) { if (e.code === 'ENOENT') return null; throw e; }
  if (await isLinked(shadow.path, st)) {
    if (st.isSymbolicLink()) await rm(shadow.path);
    else await rmdir(shadow.path);
  } else {
    await rm(shadow.path, { recursive: true, force: true });
  }
  return shadow.path;
}
function codexScopeRoot(options) {
  if (options.global) return resolve(process.env.CODEX_HOME || join(homedir(), '.codex'));
  return resolve(options.projectRoot, '.codex');
}
async function safeCodexChild(codexDir, rel) {
  safeRelative(rel);
  let cur = codexDir;
  for (const part of rel.split('/')) {
    cur = join(cur, part);
    try {
      const st = await lstat(cur);
      if (await isLinked(cur, st)) fail('Refusing linked legacy Codex path: ' + cur);
    } catch (e) { if (e.code !== 'ENOENT') throw e; }
  }
  return cur;
}
function countBufferOccurrences(haystack, needle) {
  if (!needle.length) return 0;
  let count = 0;
  let idx = -1;
  let first = -1;
  let pos = 0;
  while (pos <= haystack.length - needle.length) {
    idx = haystack.indexOf(needle, pos);
    if (idx === -1) break;
    if (first === -1) first = idx;
    count += 1;
    pos = idx + needle.length;
  }
  return { count, first };
}
async function inspectLegacyCodex(options) {
  if (options.agent !== 'codex') return null;
  const codexDir = codexScopeRoot(options);
  let rootStat;
  try { rootStat = await lstat(codexDir); }
  catch (e) { if (e.code === 'ENOENT') return null; throw e; }
  if (await isLinked(codexDir, rootStat) || !rootStat.isDirectory()) {
    return {
      root: codexDir, present: true, removable: [],
      retained: [{ path: codexDir, reason: 'linked or non-directory legacy .codex root; preserved' }],
      blocked: true,
    };
  }
  let receiptPath;
  try { receiptPath = await safeCodexChild(codexDir, LEGACY_CODEX_RECEIPT); }
  catch (err) {
    return {
      root: codexDir, present: true, removable: [],
      retained: [{ path: LEGACY_CODEX_RECEIPT, reason: err.message }],
      blocked: true,
    };
  }
  let rawReceipt;
  try { rawReceipt = await regular(receiptPath); }
  catch (err) {
    return {
      root: codexDir, present: true, removable: [],
      retained: [{ path: LEGACY_CODEX_RECEIPT, reason: err.message }],
      blocked: true,
    };
  }
  if (!rawReceipt) return null;
  let data;
  try { data = JSON.parse(rawReceipt.toString('utf8')); }
  catch {
    return {
      root: codexDir, present: true, removable: [],
      retained: [{ path: LEGACY_CODEX_RECEIPT, reason: 'unreadable legacy receipt; preserved' }],
      blocked: true,
    };
  }
  const validReceipt = Boolean(
    data && typeof data === 'object' && !Array.isArray(data) &&
    data.schema_version === 1 &&
    typeof data.version === 'string' && /^\d+\.\d+\.\d+$/.test(data.version) &&
    data.files && typeof data.files === 'object' && !Array.isArray(data.files) &&
    Object.keys(data.files).every((k) => LEGACY_CODEX_ROLES.has(k) &&
      data.files[k] && typeof data.files[k].sha256 === 'string' && /^[a-f0-9]{64}$/.test(data.files[k].sha256))
  );
  let validReg = data?.registration === null || data?.registration === undefined;
  if (!validReg && data?.registration && typeof data.registration === 'object') {
    const reg = data.registration;
    if (typeof reg.block === 'string' && typeof reg.created_file === 'boolean' &&
      typeof reg.sha256 === 'string' && /^[a-f0-9]{64}$/.test(reg.sha256) &&
      reg.block.replace(/^\n+/, '').startsWith(CODEX_CONFIG_BEGIN) &&
      reg.block.endsWith(CODEX_CONFIG_END) &&
      sha(Buffer.from(reg.block, 'utf8')) === reg.sha256) {
      validReg = true;
    }
  }
  if (!validReceipt || !validReg) {
    return {
      root: codexDir, present: true, removable: [],
      retained: [{ path: LEGACY_CODEX_RECEIPT, reason: 'unrecognized legacy receipt format; preserved' }],
      blocked: true,
    };
  }
  const retained = [];
  const removable = [];
  let configState = 'none';
  let configRemaining = null;
  let deleteConfig = false;
  if (data.registration) {
    try {
      const cfgPath = await safeCodexChild(codexDir, LEGACY_CODEX_CONFIG);
      const rawCfg = await regular(cfgPath);
      if (!rawCfg) {
        configState = 'forget_missing';
      } else {
        const blockBuf = Buffer.from(data.registration.block, 'utf8');
        const { count, first } = countBufferOccurrences(rawCfg, blockBuf);
        if (count === 1) {
          configState = 'remove_block';
          configRemaining = Buffer.concat([rawCfg.subarray(0, first), rawCfg.subarray(first + blockBuf.length)]);
          deleteConfig = configRemaining.length === 0 && data.registration.created_file === true;
          removable.push(LEGACY_CODEX_CONFIG);
        } else {
          configState = 'modified_retained';
          retained.push({ path: LEGACY_CODEX_CONFIG, reason: 'managed registration block was modified; preserved with referenced roles' });
        }
      }
    } catch (err) {
      configState = 'modified_retained';
      retained.push({ path: LEGACY_CODEX_CONFIG, reason: err.message });
    }
  }
  if (configState === 'modified_retained') {
    for (const rel of Object.keys(data.files).sort()) {
      retained.push({ path: rel, reason: 'referenced by modified config.toml registration; preserved' });
    }
    return { root: codexDir, present: true, version: data.version, removable: [], retained, blocked: true };
  }
  const removableRoles = [];
  const retainedRoles = {};
  for (const rel of Object.keys(data.files).sort()) {
    const row = data.files[rel];
    try {
      const rolePath = await safeCodexChild(codexDir, rel);
      const rawRole = await regular(rolePath);
      if (!rawRole) continue;
      if (sha(rawRole) === row.sha256) {
        removableRoles.push(rel);
        removable.push(rel);
      } else {
        retainedRoles[rel] = row;
        retained.push({ path: rel, reason: 'modified; preserved' });
      }
    } catch (err) {
      retainedRoles[rel] = row;
      retained.push({ path: rel, reason: err.message });
    }
  }
  return {
    root: codexDir, present: true, version: data.version,
    removable, retained, blocked: false,
    configState, configRemaining, deleteConfig,
    removableRoles, retainedRoles,
  };
}
async function tryPruneEmptyDir(dirPath) {
  try { await rmdir(dirPath); }
  catch (e) { if (!['ENOTEMPTY', 'EEXIST', 'ENOENT', 'EPERM', 'EACCES'].includes(e.code)) throw e; }
}
async function cleanLegacyCodex(options) {
  const initial = await inspectLegacyCodex(options);
  if (!initial) return null;
  if (initial.blocked) return { removed: [], retained: initial.retained };
  const lockPath = await safeCodexChild(initial.root, LEGACY_CODEX_LOCK);
  await mkdir(dirname(lockPath), { recursive: true });
  let lockFile;
  try { lockFile = await open(lockPath, 'wx', 0o600); }
  catch (e) {
    if (e.code === 'EEXIST') fail('Another installation may be running. Inspect the lock file: ' + lockPath);
    throw e;
  }
  let removedReceipt = false;
  try {
    await lockFile.writeFile(JSON.stringify({ pid: process.pid }) + '\n');
    const fresh = await inspectLegacyCodex(options);
    if (!fresh) return null;
    if (fresh.blocked) return { removed: [], retained: fresh.retained };
    const removed = [];
    if (fresh.configState === 'remove_block') {
      const cfgPath = await safeCodexChild(fresh.root, LEGACY_CODEX_CONFIG);
      if (fresh.deleteConfig) await rm(cfgPath);
      else await writeFile(cfgPath, fresh.configRemaining);
      removed.push(LEGACY_CODEX_CONFIG);
    }
    for (const rel of fresh.removableRoles) {
      const rolePath = await safeCodexChild(fresh.root, rel);
      await rm(rolePath);
      removed.push(rel);
    }
    const receiptPath = await safeCodexChild(fresh.root, LEGACY_CODEX_RECEIPT);
    if (Object.keys(fresh.retainedRoles).length > 0) {
      const updated = JSON.stringify({
        files: fresh.retainedRoles,
        registration: null,
        schema_version: 1,
        version: fresh.version,
      }, null, 2) + '\n';
      await writeFile(receiptPath, updated);
    } else {
      await rm(receiptPath, { force: true });
      removedReceipt = true;
    }
    return { removed, retained: fresh.retained };
  } finally {
    await lockFile.close();
    await rm(lockPath, { force: true });
    if (removedReceipt) {
      await tryPruneEmptyDir(join(initial.root, 'ui-spec-studio'));
      await tryPruneEmptyDir(join(initial.root, 'agents'));
      await tryPruneEmptyDir(initial.root);
    }
  }
}
function receiptBytes(version, files, extra = {}) {
  return JSON.stringify({ schema_version: 2, version, files, ...extra }, null, 2) + '\n';
}
async function exists(path) {
  try { return await lstat(path); } catch (e) { if (e.code === 'ENOENT') return null; throw e; }
}
async function exclusive(target, fn) {
  const parent = dirname(target);
  await mkdir(parent, { recursive: true });
  const lockName = join(parent, '.ui-spec-install.lock');
  let file;
  try { file = await open(lockName, 'wx', 0o600); }
  catch (e) {
    if (e.code === 'EEXIST') fail('Another installation may be running. Inspect the lock file: ' + lockName);
    throw e;
  }
  try { await file.writeFile(String(process.pid) + '\n'); return await fn(); }
  finally { await file.close(); await rm(lockName, { force: true }); }
}
async function safeBackup(target, boundary) {
  const stamp = new Date().toISOString().replace(/[-:]/g, '').replace(/\.\d{3}/, '').replace('.000', '');
  const backupName = 'ui-spec-' + stamp + '-' + randomUUID().replace(/-/g, '').slice(0, 8);
  const destination = backupLocation(target, backupName);
  await assertSafeDestination(dirname(destination), boundary);
  await mkdir(dirname(destination), { recursive: true });
  if (await exists(destination)) fail('Backup location already exists: ' + destination);
  return { backupName, destination };
}
async function stageSkill(target, files, receipt, onFile = () => {}) {
  const staging = await mkdtemp(join(dirname(target), '.ui-spec-stage-'));
  try {
    for (const rel of Object.keys(files)) {
      safeRelative(rel);
      const dest = join(staging, ...rel.split('/'));
      await mkdir(dirname(dest), { recursive: true });
      await writeFile(dest, await readFile(join(payload, 'skill', ...rel.split('/'))));
      if (sha(await readFile(dest)) !== files[rel]) fail('Staged file failed SHA-256 verification: ' + rel);
      onFile(rel);
    }
    await writeFile(join(staging, receiptFile), receiptBytes(receipt.version, files, receipt.extra));
    return staging;
  } catch (err) {
    await rm(staging, { recursive: true, force: true });
    throw err;
  }
}
function scopeLabel(ui, scope) {
  return scope === 'user'
    ? ui.tr('All my projects', '当前用户的所有项目')
    : ui.tr('This project', '当前项目');
}
function statusLabel(ui, status) {
  const names = {
    absent: ui.tr('Not installed', '未安装'),
    current: ui.tr('Up to date', '已是当前版本'),
    outdated: ui.tr('Update available', '可更新'),
    legacy: ui.tr('Installed previously', '已有旧安装'),
    'legacy-link': ui.tr('Installed via linked folder', '已有链接安装'),
  };
  return names[status] || status;
}
function actionLabel(ui, decision) {
  const names = {
    install: ui.tr('Install', '安装'),
    migrate: ui.tr('Back up and update', '备份并更新'),
    adopt: ui.tr('Keep existing files', '使用现有文件'),
    upgrade: ui.tr('Update', '更新'),
    uninstall: ui.tr('Uninstall', '卸载'),
    'migration-required': ui.tr('Backup and update required', '需先备份并更新'),
    'upgrade-required': ui.tr('Update required', '需要更新'),
  };
  return names[decision] || decision;
}
function cleanupSummaryLines(ui, result) {
  const tr = ui.tr;
  const extra = [];
  if (result.legacy_shadow_path) {
    extra.push(tr(
      'Older Antigravity folder will shadow this installation: ',
      '旧版 Antigravity 目录会遮蔽此安装，请重新运行安装命令清理：'
    ) + result.legacy_shadow_path);
  }
  if (result.legacy_shadow_removed) {
    extra.push(tr('Removed older Antigravity folder: ', '已清理旧版 Antigravity 目录：') + result.legacy_shadow_removed);
  }
  if (result.legacy_codex_cleanup) {
    const removed = result.legacy_codex_cleanup.removed || [];
    const retained = result.legacy_codex_cleanup.retained || [];
    if (removed.length) {
      extra.push(tr('Removed obsolete Codex custom role entries: ', '已清理旧版 Codex 自定义角色项：') + removed.join(', '));
    }
    if (retained.length) {
      extra.push(tr('Preserved modified legacy Codex files: ', '已保留修改过的旧版 Codex 文件：') +
        retained.map((item) => item.path).join(', '));
    }
  }
  return extra;
}
function show(ui, options, result) {
  if (!ui.active || options.json) {
    console.log(JSON.stringify(result, null, 2));
    return;
  }
  const tr = ui.tr;
  const location = tr('Location', '位置') + ': ' + result.skill;
  const context = [
    tr('Tool', '工具') + ': ' + ui.name(result.agent),
    tr('Install for', '安装范围') + ': ' + scopeLabel(ui, result.scope),
    location,
  ];
  const extras = cleanupSummaryLines(ui, result);
  let title, lines, ending;
  switch (result.result) {
    case 'status':
      title = tr('Installation status', '安装状态');
      lines = [
        tr('Status', '状态') + ': ' + statusLabel(ui, result.status),
        ...(result.installed_version ? [tr('Version', '版本') + ': ' + result.installed_version] : []),
        ...context,
        ...extras,
      ];
      ending = tr('Checked', '查询完成');
      break;
    case 'installed':
    case 'upgraded':
      title = result.result === 'installed'
        ? tr('Installed ' + result.version, '已安装 ' + result.version)
        : tr('Updated to ' + result.version, '已更新到 ' + result.version);
      lines = [...context, ...(result.backup
        ? [tr('Previous version backed up', '旧版备份位置') + ': ' + result.backup] : []), ...extras];
      ending = tr('Restart ' + ui.name(result.agent) + ' if it is already open',
        '如 ' + ui.name(result.agent) + ' 已打开，请重新启动后使用');
      break;
    case 'already-current':
      title = tr('Already up to date', '已是当前版本');
      lines = [...context, ...extras];
      ending = tr('Ready to use', '可以直接使用');
      break;
    case 'adopted-without-replacement':
      title = tr('Existing files are ready to use', '现有文件已可使用');
      lines = [...context, ...extras];
      ending = tr('Original files were kept', '保留了原有文件');
      break;
    case 'original-restored':
      title = tr('Previous installation restored', '已恢复原安装');
      lines = [location, ...extras];
      ending = tr('Done', '完成');
      break;
    case 'uninstalled':
      title = tr('UI Spec Studio uninstalled', '已卸载 UI Spec Studio');
      lines = [location, ...extras];
      ending = tr('Done', '完成');
      break;
    case 'adopted-copy-preserved':
      title = tr('Existing files kept', '已保留原有文件');
      lines = [location, ...extras];
      ending = tr('Done', '完成');
      break;
    case 'unmanaged-preserved':
      title = tr('Installation left unchanged', '已有安装未修改');
      lines = [
        tr('This installation was created by another installer and was not removed.',
          '此版本由其他安装方式创建，本次未卸载。'),
        location,
        ...extras,
      ];
      ending = tr('No files changed', '未修改文件');
      break;
    case 'not-installed':
      title = tr('Not installed', '未找到安装');
      lines = [location, ...extras];
      ending = tr('No files changed', '未修改文件');
      break;
    case 'cancelled':
      title = tr('Existing version kept', '已保留当前版本');
      lines = [location];
      ending = tr('No files changed', '未修改文件');
      break;
    default:
      title = tr('Completed', '已完成');
      lines = [...context, ...extras];
      ending = tr('Done', '完成');
  }
  ui.summary(lines.join('\n'), title);
  ui.end(ending);
}
let currentPresentation = null;
async function main() {
  const options = parse(process.argv.slice(2));
  if (options.action === 'help') { process.stdout.write(helpText(options.lang)); return; }
  if (options.action === 'version') {
    const pkg = JSON.parse((await readFile(join(root, 'package.json'))).toString());
    console.log(pkg.name + ' ' + pkg.version);
    return;
  }
  options.projectRoot = resolve(options.project || process.cwd());
  const pkg = JSON.parse((await readFile(join(root, 'package.json'))).toString());
  const ui = await createPresentation({ ...options, version: pkg.version });
  currentPresentation = ui;
  ui.intro();
  // Validate bundled files before any installation choice; no extra progress screen.
  const { registry, manifest } = await verifyBundle();
  if (!options.agent) {
    options.agent = await ui.chooseAgent(Object.keys(registry.harnesses));
    if (!options.agent) return;
  }
  if (options.action === 'install' && !options.project && !options.global) {
    const choice = await ui.chooseScope(options.projectRoot, resolve(homedir()));
    if (choice === 'cancel') return;
    if (choice === 'user') options.global = true;
  }
  const spec = registry.harnesses[options.agent];
  if (!spec) fail('Unsupported Harness: ' + options.agent + '; choose ' + Object.keys(registry.harnesses).join(', '));
  const { target, boundary } = skillDirectory(spec, options);
  await assertSafeDestination(target, boundary, true);
  const files = Object.fromEntries(
    Object.entries(manifest.files).filter(([name]) => name.startsWith('skill/'))
      .map(([name, hash]) => [name.slice(6), hash])
  );
  const installed = await inspectTarget(target, { version: manifest.version, files });
  const legacyShadow = await inspectLegacyShadow(spec, options, boundary);
  const legacyCodex = await inspectLegacyCodex(options);
  const plan = {
    action: options.action, version: manifest.version, agent: options.agent,
    scope: options.global ? 'user' : 'project', skill: target, skill_files: Object.keys(files).length,
    adapter: null, previously_installed: installed.exists,
  };
  if (options.action === 'install' && !options.global && options.projectRoot === resolve(homedir())) {
    ui.warning(ui.tr(
      'This project is your home folder. Choose --global to install for all your projects.',
      '当前项目指向用户主目录。如需在所有项目中使用，请选择 --global。'
    ));
  }
  if (options.action === 'status') {
    const status = !installed.exists ? 'absent' : installed.kind === 'managed'
      ? (installed.identical ? 'current' : 'outdated') : installed.kind;
    show(ui, options, {
      ...plan, status, installed_version: installed.version || null,
      ...(legacyShadow ? { legacy_shadow_path: legacyShadow.path } : {}),
      ...(legacyCodex ? { legacy_codex_cleanup: { removable: legacyCodex.removable, retained: legacyCodex.retained } } : {}),
      result: 'status',
    });
    return;
  }
  if (options.action === 'uninstall' && installed.kind !== 'managed') {
    if (options.dryRun) {
      const preview = {
        ...plan, dry_run: true,
        decision: installed.exists ? 'unmanaged-preserved' : (legacyShadow || legacyCodex ? 'uninstall' : 'not-installed'),
        installed_version: installed.version || null,
        ...(legacyShadow ? { legacy_shadow_cleanup: { path: legacyShadow.path, action: 'remove' } } : {}),
        ...(legacyCodex ? { legacy_codex_cleanup: { removable: legacyCodex.removable, retained: legacyCodex.retained } } : {}),
      };
      if (!ui.active || options.json) console.log(JSON.stringify(preview, null, 2));
      else {
        const previewLines = [
          ui.tr('Action', '操作') + ': ' + actionLabel(ui, preview.decision),
          ui.tr('Tool', '工具') + ': ' + ui.name(preview.agent),
          ui.tr('Install for', '安装范围') + ': ' + scopeLabel(ui, preview.scope),
          ui.tr('Location', '位置') + ': ' + preview.skill,
          ...(legacyShadow ? [ui.tr('Will remove older Antigravity folder', '将清理旧版 Antigravity 目录') + ': ' + legacyShadow.path] : []),
          ...(legacyCodex?.removable?.length ? [ui.tr('Will remove obsolete Codex roles', '将清理旧版 Codex 角色') + ': ' + legacyCodex.removable.join(', ')] : []),
        ];
        ui.summary(previewLines.join('\n'), ui.tr('Preview', '预览'));
        ui.end(ui.tr('No files changed', '未修改文件'));
      }
      return;
    }
    const shadowRemoved = legacyShadow ? await removeLegacyShadow(legacyShadow, boundary) : null;
    const codexCleaned = legacyCodex ? await cleanLegacyCodex(options) : null;
    const cleanedAnything = Boolean(shadowRemoved || codexCleaned?.removed?.length);
    show(ui, options, {
      ...plan,
      ...(shadowRemoved ? { legacy_shadow_removed: shadowRemoved } : {}),
      ...(codexCleaned ? { legacy_codex_cleanup: codexCleaned } : {}),
      result: installed.exists ? 'unmanaged-preserved' : (cleanedAnything ? 'uninstalled' : 'not-installed'),
    });
    return;
  }
  let decision = options.action === 'uninstall' ? 'uninstall' : 'install';
  if (options.action === 'install' && installed.kind !== 'managed' && installed.exists) {
    if (options.adopt) {
      if (!installed.identical || installed.kind !== 'legacy') fail('--adopt requires an unmodified byte-identical legacy Skill; use --migrate for other installations');
      decision = 'adopt';
    } else if (options.migrate) {
      decision = 'migrate';
    } else if (options.dryRun) {
      decision = 'migration-required';
    } else {
      decision = await ui.resolveExisting({ ...installed, path: target });
      if (decision === null) fail('An existing Skill was found. Use --migrate to back it up before replacement, or --adopt for identical files.');
    }
  } else if (options.action === 'install' && installed.kind === 'managed' && !installed.identical) {
    if (options.upgrade) decision = 'upgrade';
    else if (options.dryRun) decision = 'upgrade-required';
    else {
      decision = await ui.resolveUpgrade(installed.version);
      if (decision === null) fail('Existing managed version ' + installed.version + ': use --upgrade to update.');
    }
  }
  if (decision === 'upgrade') options.upgrade = true;
  if (decision === 'keep') {
    show(ui, options, { ...plan, result: 'cancelled' });
    return;
  }
  if (options.dryRun) {
    const result = {
      ...plan, dry_run: true, decision, installed_version: installed.version || null,
      ...(legacyShadow ? { legacy_shadow_cleanup: { path: legacyShadow.path, action: 'remove' } } : {}),
      ...(legacyCodex ? { legacy_codex_cleanup: { removable: legacyCodex.removable, retained: legacyCodex.retained } } : {}),
    };
    if (!ui.active || options.json) console.log(JSON.stringify(result, null, 2));
    else {
      const previewLines = [
        ui.tr('Action', '操作') + ': ' + actionLabel(ui, decision),
        ui.tr('Tool', '工具') + ': ' + ui.name(result.agent),
        ui.tr('Install for', '安装范围') + ': ' + scopeLabel(ui, result.scope),
        ui.tr('Location', '位置') + ': ' + result.skill,
        ...(legacyShadow ? [ui.tr('Will remove older Antigravity folder', '将清理旧版 Antigravity 目录') + ': ' + legacyShadow.path] : []),
        ...(legacyCodex?.removable?.length ? [ui.tr('Will remove obsolete Codex roles', '将清理旧版 Codex 角色') + ': ' + legacyCodex.removable.join(', ')] : []),
        ...(legacyCodex?.retained?.length ? [ui.tr('Will preserve modified legacy Codex files', '将保留修改过的旧版 Codex 文件') + ': ' + legacyCodex.retained.map(i => i.path).join(', ')] : []),
      ];
      ui.summary(previewLines.join('\n'), ui.tr('Preview', '预览'));
      ui.end(ui.tr('No files changed', '未修改文件'));
    }
    return;
  }
  const outcome = await exclusive(target, async () => {
    // Refresh managed and legacy identity inside the lock.
    const current = await inspectTarget(target, { version: manifest.version, files });
    if (current.kind !== installed.kind || current.version !== installed.version || current.identical !== installed.identical)
      fail('Installation changed during preparation; no changes made, please retry');
    if (options.action === 'uninstall') {
      let recovered = null;
      if (current.migration) {
        recovered = backupLocation(target, current.migration.backupName);
        await assertSafeDestination(dirname(recovered), boundary);
        if (!await exists(recovered)) fail('Original backup is missing; refusing uninstall: ' + recovered);
      }
      if (current.adopted) {
        await rm(join(target, receiptFile));
        return { ...plan, result: 'adopted-copy-preserved' };
      }
      if (recovered) {
        const holding = join(dirname(target), '.ui-spec-remove-' + randomUUID().slice(0, 8));
        await rename(target, holding);
        try { await rename(recovered, target); }
        catch (err) { await rename(holding, target); throw err; }
        await rm(holding, { recursive: true });
        // Remove only empty installer-created backup directories.
        try { await rmdir(dirname(recovered)); await rmdir(dirname(dirname(recovered))); }
        catch (e) { if (!['ENOTEMPTY', 'EEXIST', 'ENOENT'].includes(e.code)) throw e; }
        return { ...plan, result: 'original-restored', backup: target };
      }
      await rm(target, { recursive: true });
      return { ...plan, result: 'uninstalled' };
    }
    if (decision === 'migration-required' || decision === 'upgrade-required')
      fail('Explicit migration or upgrade required');
    if (current.kind === 'managed' && current.identical) {
      return { ...plan, result: 'already-current' };
    }
    if (decision === 'adopt') {
      if (!current.identical || current.kind !== 'legacy') fail('Adoption identity changed; no files written');
      await writeFile(join(target, receiptFile), receiptBytes(manifest.version, files, { adopted: true }), { flag: 'wx' });
      return { ...plan, result: 'adopted-without-replacement' };
    }
    let migration = current.migration || null;
    let backup = null;
    let temporaryBackup = false;
    if (decision === 'migrate' || current.adopted) {
      const reserved = await safeBackup(target, boundary);
      migration = { backupName: reserved.backupName };
      backup = reserved.destination;
    } else if (current.kind === 'managed' && !current.identical) {
      backup = join(dirname(target), '.ui-spec-managed-' + randomUUID().slice(0, 8));
      temporaryBackup = true;
    }
    const receipt = { version: manifest.version, extra: {
      ...(migration ? { migration } : {}),
    } };
    const staging = await ui.copyFiles(Object.keys(files).length,
      advance => stageSkill(target, files, receipt, advance));
    let moved = false, swapped = false;
    try {
      if (current.exists) {
        if (!backup) fail('Missing replacement backup location');
        await rename(target, backup);
        moved = true;
      }
      await rename(staging, target);
      swapped = true;
      if (backup && temporaryBackup) await rm(backup, { recursive: true });
      return { ...plan, result: current.exists ? 'upgraded' : 'installed',
        ...(migration ? { backup: backupLocation(target, migration.backupName) } : {}) };
    } catch (err) {
      if (swapped) await rm(target, { recursive: true, force: true });
      if (moved) await rename(backup, target);
      throw err;
    } finally { await rm(staging, { recursive: true, force: true }); }
  });
  const shadowRemoved = legacyShadow ? await removeLegacyShadow(legacyShadow, boundary) : null;
  const codexCleaned = legacyCodex ? await cleanLegacyCodex(options) : null;
  show(ui, options, {
    ...outcome,
    ...(shadowRemoved ? { legacy_shadow_removed: shadowRemoved } : {}),
    ...(codexCleaned ? { legacy_codex_cleanup: codexCleaned } : {}),
  });
}
function userError(ui, message) {
  const tr = ui.tr;
  if (message.startsWith('Unsupported Harness:'))
    return tr('Unsupported tool. Choose Codex, Claude Code, Cursor, OpenCode or Antigravity.',
      '不支持此工具，请选择 Codex、Claude Code、Cursor、OpenCode 或 Antigravity。');
  if (message.startsWith('Another installation may be running.'))
    return tr('Another installation may be running. Check the lock file: ',
      '可能有其他安装正在进行。请检查锁文件：') + message.split(': ').slice(1).join(': ');
  if (message.startsWith('Existing directory is not a recognizable ui-spec Skill'))
    return tr('This folder contains a different Skill. Nothing was replaced.',
      '该位置已有其他 Skill，未替换任何文件。');
  if (message.startsWith('Existing directory has no regular SKILL.md'))
    return tr('This folder is not a UI Spec Studio installation. Nothing was replaced.',
      '该位置不是 UI Spec Studio 的安装目录，未替换任何文件。');
  if (message.startsWith('Managed Skill contains a modified file:'))
    return tr('An installed file has changed. It was not overwritten: ',
      '已有文件被修改，未覆盖：') + message.slice('Managed Skill contains a modified file: '.length);
  if (message.startsWith('Managed Skill has added or missing files'))
    return tr('Installed files have changed. Nothing was replaced.',
      '已有安装的文件发生变化，未替换任何文件。');
  if (message.startsWith('Unreadable managed receipt') || message.startsWith('Unrecognized managed installation receipt'))
    return tr('The existing installation record cannot be read. No files changed.',
      '无法读取现有安装记录，未修改文件。');
  if (message.startsWith('Installation changed during preparation'))
    return tr('The installation changed while checking it. Please try again.',
      '检查期间安装内容发生变化，请重试。');
  if (message.startsWith('Invalid distribution') || message.startsWith('Distribution contains'))
    return tr('The installation files could not be verified. Download the installer again.',
      '安装文件校验失败，请重新获取安装包。');
  return message;
}
main().catch(err => {
  if (currentPresentation?.active) {
    currentPresentation.error(userError(currentPresentation, err.message));
    currentPresentation.end(currentPresentation.tr('Installation not completed', '安装未完成'));
  } else console.error('ui-spec: ' + err.message);
  process.exitCode = 1;
});
