import { readFileSync, readdirSync, statSync } from "node:fs";
import { resolve, join } from "node:path";

const args = process.argv.slice(2);
const indexed = args.includes("--indexed");
const dirFlag = args.indexOf("--dir");
const dist = resolve(dirFlag >= 0 ? args[dirFlag + 1] : "dist");

function fail(message) {
  console.error(message);
  process.exitCode = 1;
}

const htmlPath = join(dist, "index.html");
const robotsPath = join(dist, "robots.txt");
const html = readFileSync(htmlPath, "utf8");
const robots = readFileSync(robotsPath, "utf8");
const robotLines = robots.split(/\r?\n/).map((line) => line.trim());

if (indexed) {
  if (!html.includes('content="index, follow"')) fail("Meta-Tag ist nicht index, follow");
  if (html.includes("noindex")) fail("noindex steht noch im HTML");
  if (!robotLines.includes("Allow: /")) fail("robots.txt erlaubt das Lesen nicht");
  if (robotLines.some((line) => line.startsWith("Disallow"))) fail("robots.txt sperrt noch");
  if (!robotLines.includes("Sitemap: https://cr404-nexus-academy.vercel.app/sitemap.xml")) {
    fail("robots.txt nennt die Sitemap nicht");
  }
} else {
  if (!html.includes('content="noindex, nofollow"')) fail("Meta-Tag ist nicht noindex");
  if (html.includes('content="index, follow"')) fail("Indexierung ist ohne PUBLIC_INDEXING an");
  if (!robotLines.includes("Disallow: /")) fail("robots.txt sperrt nicht");
  if (robotLines.includes("Allow: /")) fail("robots.txt gibt ohne Schalter frei");
}

if (!html.includes('rel="canonical" href="https://cr404-nexus-academy.vercel.app/"')) {
  fail("Canonical-Link fehlt");
}
if (!html.includes('property="og:title"')) fail("Open-Graph-Tags fehlen");
const sitemap = readFileSync(join(dist, "sitemap.xml"), "utf8");
if (!sitemap.includes("<loc>https://cr404-nexus-academy.vercel.app/</loc>")) {
  fail("sitemap.xml enthält die Startseite nicht");
}

const assets = readdirSync(join(dist, "assets")).filter((name) => name.endsWith(".js"));
const bundle = assets.map((name) => readFileSync(join(dist, "assets", name), "utf8")).join("\n");
const required = [
  "https://referral.masterschool.com/uEqPBpLH",
  "sponsored noopener",
  "Werbung / Affiliate-Link",
  "500-€-Amazon-Gutschein",
  "möglich, je nach Bewilligung",
  "https://www.youtube.com/@MSIT.Official",
  "Social Media & Community",
  "https://cr404-nexus-academy.vercel.app",
  "https://cr-404.vercel.app",
  "https://www.youtube.com/@codeproject404",
  "https://www.youtube.com/@Coderogue-n8d",
  "https://www.tiktok.com/@code.rogue0",
  "https://www.instagram.com/coderogueprject404/",
  "https://www.linkedin.com/in/justin-geskes-1a0bb1319/",
  "https://github.com/arondakoa",
  "https://chat.whatsapp.com/Cp0287QWDIoJozhNYE65mC",
  "https://www.facebook.com/share/g/1E2EKrGFji/",
  "Hub / Mission Control",
  "YouTube Lernen",
  "YouTube Musik",
  "WhatsApp-Community",
  "MSIT Affiliate",
  "Links und Kanäle",
];
for (const needle of required) {
  if (!bundle.includes(needle)) fail(`Bundle enthält nicht: ${needle}`);
}
if (/500\s*€\s*verdienen/i.test(bundle) || /500-€\s*verdienen/i.test(bundle)) {
  fail("Bundle enthält ein Einkommensversprechen ohne Bedingungen");
}

const repo = resolve("..");
const forbidden = /500\s*€\s*verdienen|500-€\s*verdienen|500\s*Euro\s*verdienen/i;
function walk(dir) {
  for (const entry of readdirSync(dir)) {
    if (["node_modules", "dist", ".git"].includes(entry)) continue;
    const path = join(dir, entry);
    const info = statSync(path);
    if (info.isDirectory()) walk(path);
    else if (/\.(md|jsx|js|ts|mjs|html|css)$/.test(entry)) {
      const text = readFileSync(path, "utf8");
      if (forbidden.test(text)) fail(`Verbotene Formulierung in ${path}`);
    }
  }
}
walk(join(repo, "docs"));
walk(join(repo, "web", "src"));
walk(join(repo, "web", "scripts"));

if (process.exitCode) {
  process.exit(process.exitCode);
}
console.log(indexed ? "Indexierung: an, wie erwartet." : "Indexierung: aus, wie erwartet.");
