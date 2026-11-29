import { writeFileSync } from "node:fs";
import { resolve } from "node:path";
import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";
import { fileURLToPath, URL } from "node:url";
import { indexingEnabled, robotsMeta, robotsTxt } from "./indexing.mjs";

const repoRoot = fileURLToPath(new URL("..", import.meta.url));

function indexingPlugin() {
  const enabled = indexingEnabled();
  const meta = robotsMeta(enabled);
  const body = `${robotsTxt(enabled)}\n`;
  let outDir = resolve("dist");

  function serveRobots(req, res, next) {
    const path = req.url?.split("?")[0];
    if (path !== "/robots.txt") {
      next();
      return;
    }
    res.setHeader("Content-Type", "text/plain; charset=utf-8");
    res.end(body);
  }

  return {
    name: "public-indexing",
    configResolved(config) {
      outDir = config.build.outDir;
    },
    transformIndexHtml(html) {
      return html.replace(
        /<meta\s+name="robots"\s+content="[^"]*"\s*\/?>/i,
        `<meta name="robots" content="${meta}" />`,
      );
    },
    configureServer(server) {
      server.middlewares.use(serveRobots);
    },
    configurePreviewServer(server) {
      server.middlewares.use(serveRobots);
    },
    closeBundle() {
      writeFileSync(resolve(outDir, "robots.txt"), body);
    },
  };
}

export default defineConfig({
  plugins: [react(), indexingPlugin()],
  server: {
    host: "127.0.0.1",
    port: 5173,
    fs: { allow: [repoRoot] },
  },
  preview: {
    host: "127.0.0.1",
    port: 4173,
  },
});
