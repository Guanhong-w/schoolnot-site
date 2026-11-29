import { describe, it, expect } from 'vitest';
import { sortKids, publishedNotes } from '../src/lib/content';
import { site } from '../src/site.config';

const k = (day: number) => ({ id: `day-${day}`, data: { day } });
const n = (title: string, date: string, draft = false) => ({ id: title, data: { title, date: new Date(date), draft } });

describe('content helpers', () => {
  it('sortKids orders day 10 after day 9 numerically (descending list)', () => {
    expect(sortKids([k(9), k(10), k(2)]).map((e) => e.data.day)).toEqual([10, 9, 2]);
  });
  it('publishedNotes drops drafts and sorts newest first', () => {
    const out = publishedNotes([n('a', '2026-11-01'), n('b', '2026-11-20'), n('c', '2026-11-25', true)]);
    expect(out.map((e) => e.data.title)).toEqual(['b', 'a']);
  });
  it('reserved nav items are hidden', () => {
    for (const href of ['/courses', '/events', '/competitions', '/certificates']) {
      const item = site.nav.find((i) => i.href === href);
      expect(item, href).toBeDefined();
      expect(item!.visible).toBe(false);
    }
  });
});

import { readFileSync } from 'node:fs';
describe('cms config', () => {
  const yml = readFileSync('.pages.yml', 'utf8');
  it('note filenames do not depend on (CJK-stripped) title slug', () => {
    expect(yml).not.toMatch(/filename:.*\{primary\}/);
  });
  it('kids fields required by the schema are required in the CMS', () => {
    for (const f of ['domain', 'date']) expect(yml).toMatch(new RegExp(`name: ${f},[^}]*required: true`));
  });
});
