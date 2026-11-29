// Vercel Routing Middleware, ohne Imports, damit der Laufzeit-Build
// die Datei nicht an einem Nachbarmodul scheitern lässt.
// Dieselbe Regel wie web/indexing.mjs: noindex, außer PUBLIC_INDEXING ist genau "true".
export default function middleware() {
  const allow = process.env.PUBLIC_INDEXING === "true";
  return new Response(null, {
    headers: {
      "x-middleware-next": "1",
      "x-robots-tag": allow ? "index, follow" : "noindex, nofollow",
    },
  });
}
