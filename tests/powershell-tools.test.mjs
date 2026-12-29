import test from 'node:test';
import assert from 'node:assert/strict';
import { spawnSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';
import { join } from 'node:path';
import { tmpdir } from 'node:os';

const script = fileURLToPath(new URL('../scripts/tailor.ps1', import.meta.url));
const shell = process.env.VTUBERTAILOR_PWSH || 'pwsh';
// When test.ps1 provides an explicit executable, a broken path must fail the test.
const noShell = !process.env.VTUBERTAILOR_PWSH &&
  spawnSync(shell, ['-Version'], { windowsHide: true }).error?.code === 'ENOENT';
const needsPowerShell = { skip: noShell && 'pwsh not installed for this standalone Node run' };
function run(args) {
  return spawnSync(shell, ['-NoLogo', '-NoProfile', '-File', script, ...args], {
    cwd: tmpdir(), encoding: 'utf8', windowsHide: true,
    env: { ...process.env, VTUBERTAILOR_NODE: join(tmpdir(), 'no-such-vtt-node-executable') },
  });
}
test('help works before installing any runtime', needsPowerShell, () => {
  for (const args of [[], ['help'], ['setup', '--help']]) {
    const result = run(args);
    assert.ifError(result.error);
    assert.equal(result.status, 0, result.stderr);
    assert.match(result.stdout, /^VTuberTailor\s/m);
    assert.match(result.stdout, /setup \[-PythonPath/);
  }
});
test('image QA runs from another working directory without Node', needsPowerShell, () => {
  const result = run(['smoke']);
  assert.ifError(result.error);
  assert.equal(result.status, 0, result.stderr);
  assert.equal(JSON.parse(result.stdout).passed, true);
});
test('the optional packager reports missing Node without altering image QA', needsPowerShell, () => {
  const result = run(['package-vts', '--help']);
  assert.ifError(result.error);
  assert.notEqual(result.status, 0);
  assert.match(result.stderr, /VTUBERTAILOR_NODE/);
});
