import { defineConfig } from 'astro/config';
export default defineConfig({
  site: 'https://schoolnot.top',
  output: 'static',
  trailingSlash: 'ignore',
  build: { format: 'directory' },
});
