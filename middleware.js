// Dieselbe Regel wie web/middleware.js, für einen Bau von der Repository-Wurzel.
// Kein Import: der Laufzeit-Build wandelt die Datei nach CommonJS und kann
// ein benachbartes ESM-Modul nicht per require laden.
export default function middleware() {
  const allow = process.env.PUBLIC_INDEXING === "true";
  return new Response(null, {
    headers: {
      "x-middleware-next": "1",
      "x-robots-tag": allow ? "index, follow" : "noindex, nofollow",
    },
  });
}
