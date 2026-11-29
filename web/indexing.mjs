// Eine Stelle für die Index-Regel. Standard ist noindex.
// Nur der genaue Wert "true" gibt die Seite für Suchmaschinen frei.

export const SITE_URL = "https://cr404-nexus-academy.vercel.app";

export function indexingEnabled(env = process.env) {
  return env.PUBLIC_INDEXING === "true";
}

export function robotsMeta(enabled = indexingEnabled()) {
  return enabled ? "index, follow" : "noindex, nofollow";
}

export function robotsTxt(enabled = indexingEnabled()) {
  if (enabled) {
    return `User-agent: *\nAllow: /\n\nSitemap: ${SITE_URL}/sitemap.xml\n`;
  }
  return "User-agent: *\nDisallow: /\n";
}
