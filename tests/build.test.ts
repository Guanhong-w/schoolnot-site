import { describe, it, expect, beforeAll } from 'vitest';
import { execSync } from 'node:child_process';
import { existsSync, readFileSync, readdirSync, statSync } from 'node:fs';
import { join } from 'node:path';

const walk = (d: string): string[] =>
  readdirSync(d).flatMap((f) => {
    const p = join(d, f);
    return statSync(p).isDirectory() ? walk(p) : [p];
  });

describe('static build', () => {
  beforeAll(() => { execSync('npx astro build', { stdio: 'pipe' }); }, 120_000);

  it('generates home, kids and notes index pages', () => {
    for (const p of ['dist/index.html', 'dist/kids/index.html', 'dist/notes/index.html', 'dist/404.html'])
      expect(existsSync(p), p).toBe(true);
  });
  it('never references Google Fonts', () => {
    for (const f of walk('dist').filter((f) => /\.(html|css|js)$/.test(f)))
      expect(readFileSync(f, 'utf8'), f).not.toMatch(/fonts\.(googleapis|gstatic)\.com/);
  });
  it('does not generate reserved routes yet', () => {
    expect(existsSync('dist/courses')).toBe(false);
  });
  it('wraps long words in notes', () => {
    expect(readFileSync('src/styles/notes.css', 'utf8')).toMatch(/overflow-wrap:\s*anywhere/);
  });
  it('hides reserved items from rendered nav', () => {
    expect(readFileSync('dist/index.html', 'utf8')).not.toContain('href="/courses"');
  });
});
