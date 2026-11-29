import { channelLinks } from "./config/channels.js";

function linkRel(item) {
  return item.adLabel ? "sponsored nofollow noopener noreferrer" : "noopener noreferrer";
}

const AFFILIATE_IDS = new Set(["msit"]);

function LinkList({ items }) {
  return (
    <ul className="channel-list">
      {items.map((item) => (
        <li key={item.id} className={item.adLabel ? "is-ad" : undefined}>
          <a href={item.url} target="_blank" rel={linkRel(item)}>
            <span className="channel-label">{item.label}</span>
            <span className="channel-hint">{item.hint}</span>
            {item.adLabel ? <span className="ad-flag">{item.adLabel}</span> : null}
            <span className="visually-hidden">Öffnet in einem neuen Tab.</span>
          </a>
        </li>
      ))}
    </ul>
  );
}

export function LinksPage({ onStart }) {
  return (
    <article className="links-page">
      <p className="eyebrow">An einem Ort</p>
      <h1>Links und Kanäle</h1>
      <p>
        Hier findest du die öffentlichen Seiten und Kanäle von Justin. Jeder
        Kasten ist ein Link. Ein Klick oder ein Tippen öffnet die Seite in einem
        neuen Tab. Werbung ist direkt am Eintrag gekennzeichnet: Hub / Mission Control
        und, in einem eigenen Block weiter unten, MSIT Affiliate.
      </p>
      <LinkList items={channelLinks.filter((item) => !AFFILIATE_IDS.has(item.id))} />
      <section className="links-affiliate" aria-labelledby="links-weiterbildung">
        <h2 id="links-weiterbildung">Weiterbildung</h2>
        <p>
          <strong>Werbung.</strong> Förderung möglich je nach Bewilligung. Der
          folgende Link ist ein Empfehlungslink und kein Teil dieser Academy.
        </p>
        <LinkList items={channelLinks.filter((item) => AFFILIATE_IDS.has(item.id))} />
      </section>
      <p className="links-back">
        <a
          href="/#/start"
          onClick={(event) => {
            event.preventDefault();
            onStart();
          }}
        >
          Zurück zum Start
        </a>
      </p>
    </article>
  );
}
