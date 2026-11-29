import { visibleSocialLinks } from "./config/social.ts";
import {
  AD_LABEL,
  FUNDING_NOTE,
  IHK_NOTE,
  LAPTOP_NOTE,
  REFERRAL_PITCH,
  REFERRAL_REL,
  REFERRAL_URL,
} from "./config/referral.js";

function ReferralLink({ className, children }) {
  return (
    <a className={className} href={REFERRAL_URL} target="_blank" rel={REFERRAL_REL}>
      {children}
    </a>
  );
}

export function ReferralBanner({ heading = "Weiterbildung bei MSIT" }) {
  return (
    <aside className="referral-cta" aria-label={AD_LABEL}>
      <p className="ad-flag">{AD_LABEL}</p>
      <h2>{heading}</h2>
      <p>{REFERRAL_PITCH}</p>
      <ul>
        <li>{LAPTOP_NOTE}</li>
        <li>{IHK_NOTE}</li>
        <li>{FUNDING_NOTE}</li>
      </ul>
      <p className="referral-note">
        Die Academy ist unabhängig von MSIT. Das ist kein Gehaltsversprechen.
      </p>
      <ReferralLink className="msit-cta">Zum Empfehlungslink</ReferralLink>
    </aside>
  );
}

export function ReferralFooter() {
  return (
    <div className="footer-referral">
      <p className="ad-flag">{AD_LABEL}</p>
      <p>{REFERRAL_PITCH}</p>
      <p>{FUNDING_NOTE}</p>
      <ReferralLink className="msit-cta">Zum Empfehlungslink</ReferralLink>
    </div>
  );
}

function linkRel(item) {
  return item.source ? "sponsored noopener" : "noopener";
}

export function SocialList({ links = visibleSocialLinks() }) {
  if (links.length === 0) return null;
  return (
    <ul className="social-list">
      {links.map((item) => (
        <li key={item.id}>
          <a href={item.url} target="_blank" rel={linkRel(item)}>
            {item.platform === item.label ? item.label : `${item.platform}: ${item.label}`}
          </a>
          {item.source ? <span className="source-flag">Quelle</span> : null}
        </li>
      ))}
    </ul>
  );
}

export function SocialSection({ onOpenLinks }) {
  return (
    <section className="social-block" aria-labelledby="social-heading">
      <p className="eyebrow">Community</p>
      <h2 id="social-heading">Social Media & Community</h2>
      <p>
        Hier stehen nur Einträge, deren Adresse eingetragen ist. Der YouTube-Kanal
        von MSIT ist eine Quelle des Anbieters. Shop, App und Profile stehen daneben.
      </p>
      <SocialList />
      <p className="social-more">
        <a
          href="/links"
          onClick={(event) => {
            if (!onOpenLinks) return;
            event.preventDefault();
            onOpenLinks();
          }}
        >
          Alle Links und Kanäle auf einer Seite
        </a>
      </p>
    </section>
  );
}
