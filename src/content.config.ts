import { defineCollection } from 'astro:content';
import { glob } from 'astro/loaders';
import { z } from 'astro/zod';

const kids = defineCollection({
  loader: glob({ pattern: '**/*.md', base: './src/content/kids' }),
  schema: z.object({
    day: z.number().int().positive(),
    titleEn: z.string(),
    titleZh: z.string(),
    domain: z.string(),
    ages: z.string().default('4–18'),
    date: z.coerce.date(),
    cards: z.array(z.string()).default([]),
  }),
});

const notes = defineCollection({
  loader: glob({ pattern: '**/*.md', base: './src/content/notes' }),
  schema: z.object({
    title: z.string(),
    date: z.coerce.date(),
    tags: z.array(z.string()).default([]),
    cover: z.string().optional(),
    summary: z.string().optional(),
    draft: z.boolean().default(false),
  }),
});

export const collections = { kids, notes };
