import { defineConfig } from "astro/config";
// Prototype (SITE-PLAN Phase 6). Same addresses as the live site: file-per-page, no trailing slash.
export default defineConfig({
  site: "https://bonaventure.wrootpress.com",
  trailingSlash: "never",
  build: { format: "file", inlineStylesheets: "never" },
  devToolbar: { enabled: false },
});
