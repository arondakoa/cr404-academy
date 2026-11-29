import { useEffect, useMemo, useState } from "react";
import { chapters } from "./chapters.js";
import { ReferralBanner, ReferralFooter, SocialList, SocialSection } from "./Community.jsx";
import { Diagram } from "./Diagram.jsx";
import { LinksPage } from "./LinksPage.jsx";
import { MarkdownView } from "./markdown.jsx";

function readTab() {
  const id = window.location.hash.replace(/^#\/?/, "");
  return chapters.some((chapter) => chapter.id === id) ? id : "start";
}

function readView() {
  const path = window.location.pathname.replace(/\/+$/, "") || "/";
  if (path === "/links") return "links";
  return readTab();
}

export default function App() {
  const [tab, setTab] = useState(readView);
  const [query, setQuery] = useState("");
  const isLinks = tab === "links";
  const chapter = useMemo(
    () => chapters.find((item) => item.id === tab) || chapters[0],
    [tab],
  );

  useEffect(() => {
    const onNav = () => setTab(readView());
    window.addEventListener("hashchange", onNav);
    window.addEventListener("popstate", onNav);
    return () => {
      window.removeEventListener("hashchange", onNav);
      window.removeEventListener("popstate", onNav);
    };
  }, []);

  useEffect(() => {
    document.title = isLinks
      ? "Links · CR404 Nexus Academy"
      : `${chapter.label} · CR404 Nexus Academy`;
    setQuery("");
  }, [isLinks, chapter]);

  function open(id) {
    const next = id === "links" ? "/links" : `/#/${id}`;
    window.history.pushState({}, "", next);
    setTab(id === "links" ? "links" : id);
    window.scrollTo({ top: 0, behavior: "smooth" });
  }

  return (
    <>
      <a className="skip" href="#inhalt">
        Zum Inhalt
      </a>
      <header className="top">
        <div className="brand">
          <span className="mark" aria-hidden="true">
            CR
          </span>
          <div>
            <p className="brand-kicker">CR404 Nexus Academy</p>
            <p className="brand-title">Baue dein eigenes KI-Multi-Agenten-System</p>
          </div>
        </div>
        <p className="banner">
          Frei zugängliches Lernmaterial, keine Anlageberatung. Papiertest statt
          echter Aufträge. Nichts wird automatisch veröffentlicht.
        </p>
        <label className="chapter-picker">
          Kapitel
          <select
            value={isLinks ? "links" : chapter.id}
            onChange={(event) => open(event.target.value)}
          >
            {chapters.map((item) => (
              <option key={item.id} value={item.id}>
                {item.label}
              </option>
            ))}
            <option value="links">Links und Kanäle</option>
          </select>
        </label>
        <nav className="tabs" aria-label="Kapitel">
          {chapters.map((item) => (
            <a
              key={item.id}
              href={`/#/${item.id}`}
              aria-current={!isLinks && item.id === chapter.id ? "page" : undefined}
              onClick={(event) => {
                event.preventDefault();
                open(item.id);
              }}
            >
              {item.label}
            </a>
          ))}
          <a
            href="/links"
            aria-current={isLinks ? "page" : undefined}
            onClick={(event) => {
              event.preventDefault();
              open("links");
            }}
          >
            Links
          </a>
        </nav>
      </header>
      <main id="inhalt">
        {isLinks ? (
          <LinksPage onStart={() => open("start")} />
        ) : (
          <>
            {chapter.id === "start" ? (
              <>
                <Hero />
                <ReferralBanner />
                <HeroNext
                  onStart={() => open("architektur")}
                  onFirst={() => open("erster-agent")}
                  onLinks={() => open("links")}
                />
              </>
            ) : null}
            {chapter.id === "msit" ? <ReferralBanner heading="Weiterbildung bei MSIT ansehen" /> : null}
            {chapter.id === "architektur" ? <Diagram /> : null}
            {chapter.id === "glossar" ? (
              <label className="search">
                Begriff suchen
                <input
                  value={query}
                  onChange={(event) => setQuery(event.target.value)}
                  placeholder="Zum Beispiel Orchestrator"
                />
              </label>
            ) : null}
            <MarkdownView source={chapter.source} filter={chapter.id === "glossar" ? query : ""} />
            {chapter.id === "start" ? <SocialSection onOpenLinks={() => open("links")} /> : null}
          </>
        )}
      </main>
      <footer>
        <ReferralFooter />
        <SocialList />
        <p>
          CR404 Nexus Academy ist eine Lernwerkstatt. Die englische Lizenz steht in
          der Datei LICENSE, die deutsche Orientierung in TERMS.md.
        </p>
        <p>
          <a
            href="/links"
            aria-current={isLinks ? "page" : undefined}
            onClick={(event) => {
              event.preventDefault();
              open("links");
            }}
          >
            Links und Kanäle
          </a>
          {" · "}
          <a href="/#/rechtliches" onClick={(event) => { event.preventDefault(); open("rechtliches"); }}>
            Rechtliches
          </a>
          {" · "}
          <a href="/#/quellen" onClick={(event) => { event.preventDefault(); open("quellen"); }}>
            Quellen
          </a>
        </p>
      </footer>
    </>
  );
}

function Hero() {
  return (
    <section className="hero hero-intro">
      <p className="eyebrow">Für Menschen, die gerade anfangen</p>
      <h1>Eine kleine Werkstatt aus Programmen, die du verstehst.</h1>
    </section>
  );
}

function HeroNext({ onStart, onFirst, onLinks }) {
  return (
    <section className="hero">
      <p>
        Du gibst einen Auftrag. Eine Leitung reicht ihn an eine Fachkraft weiter.
        Die Fachkraft macht ihren Teil. Du entscheidest, was den Rechner verlässt.
        So ein Aufbau heißt Multi-Agenten-System. Ein Agent ist dabei einfach ein
        Programm mit einer klaren Rolle.
      </p>
      <div className="hero-actions">
        <button type="button" onClick={onStart}>
          Zur Architektur
        </button>
        <a
          href="/#/erster-agent"
          onClick={(event) => {
            event.preventDefault();
            onFirst();
          }}
        >
          Direkt zum ersten Start
        </a>
        <a
          className="links-cta"
          href="/links"
          onClick={(event) => {
            event.preventDefault();
            onLinks();
          }}
        >
          Alle Links und Kanäle
        </a>
      </div>
      <ul className="hero-points">
        <li>Drei Beispiel-Agenten, nicht fünfzehn auf einmal.</li>
        <li>Texte bleiben Entwürfe, bis du sie selbst veröffentlichst.</li>
        <li>Zahlen bleiben ein Papiertest. Es geht kein Auftrag an eine Börse.</li>
      </ul>
    </section>
  );
}
