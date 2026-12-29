// Exercise the actual packaged application, with no access to the user's profile or devices.
import assert from 'node:assert/strict';
import { mkdtemp, readFile, rm } from 'node:fs/promises';
import { createRequire } from 'node:module';
import { tmpdir } from 'node:os';
import { join, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';

const engine = fileURLToPath(new URL('../vendor/puppetloom/', import.meta.url));
const requireEngine = createRequire(join(engine, 'package.json'));
const { _electron: electron } = requireEngine('playwright');
const expected = requireEngine('electron/package.json').version;
const executable = process.argv[2];
if (!executable) throw new Error('Expected a packaged Electron executable path');
const config = await readFile(join(engine, 'build/windows/electron-builder.yml'), 'utf8');
assert.equal(config.match(/^electronVersion:\s*(\S+)/m)?.[1], expected);
const profile = await mkdtemp(join(tmpdir(), 'tailor-launch-'));
let app;
try {
  const env = {
    ...process.env,
    PUPPETLOOM_ALLOW_MULTIPLE: '1',
    PUPPETLOOM_E2E_USER_DATA: profile,
    PUPPETLOOM_CONTROL_MANIFEST: join(profile, 'control.json'),
    PUPPETLOOM_TOOLS_ROOT: join(profile, 'tools'),
    PUPPETLOOM_E2E_EXIT_AFTER_MS: '60000'
  };
  delete env.PUPPETLOOM_RUNTIME_ASSET_DIRECTORY;
  delete env.ELECTRON_RUN_AS_NODE;
  app = await electron.launch({
    executablePath: resolve(executable), cwd: profile, env, timeout: 45000,
    args: ['--use-fake-device-for-media-stream', '--no-first-run']
  });
  const page = await app.firstWindow({ timeout: 30000 });
  const errors = [];
  page.on('pageerror', error => errors.push(error.message));
  await page.getByTestId('creator').waitFor({ state: 'visible', timeout: 25000 });
  const noise = page.locator('input[name="preserve-alpha-noise"]');
  await noise.waitFor({ state: 'attached', timeout: 5000 });
  assert.equal(await noise.isChecked(), false);
  const state = await app.evaluate(({ app }) => ({
    packaged: app.isPackaged, electron: process.versions.electron,
    profile: app.getPath('userData')
  }));
  assert.equal(state.packaged, true);
  assert.equal(state.electron, expected);
  assert.equal(resolve(state.profile), resolve(profile));
  assert.deepEqual(errors, []);
  console.log(JSON.stringify({ platform: process.platform, electron: expected, creator: true }));
} finally {
  await app?.close();
  await rm(profile, { recursive: true, force: true, maxRetries: 5 });
}
