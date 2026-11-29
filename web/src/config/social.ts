// Zentrale Liste für den Bereich „Social Media & Community“.
// Eine Adresse erscheint auf der Startseite und im Footer nur, wenn `url`
// nicht leer ist. Leere Felder sind Platzhalter und werden nicht gerendert.
// Keine Adresse erfinden: erst eintragen, wenn sie wirklich feststeht.

export type SocialLink = {
  id: string;
  label: string;
  platform: string;
  url: string;
  /** true: Kanal von MSIT, auf der Seite als Quelle gekennzeichnet. */
  source: boolean;
};

export const socialLinks: SocialLink[] = [
  {
    id: "msit-youtube",
    label: "MSIT auf YouTube",
    platform: "YouTube",
    url: "https://www.youtube.com/@MSIT.Official",
    source: true,
  },
  {
    id: "justin-facebook",
    label: "CR404 Nexus Community: KI, Agenten und Automatisierung",
    platform: "Facebook-Gruppe",
    url: "https://www.facebook.com/share/g/1E2EKrGFji/",
    source: false,
  },
  {
    id: "justin-youtube",
    label: "Code rogue",
    platform: "YouTube",
    url: "https://www.youtube.com/@Coderogue-n8d",
    source: false,
  },
  {
    id: "justin-tiktok",
    label: "TikTok",
    platform: "TikTok",
    url: "https://www.tiktok.com/@code.rogue0",
    source: false,
  },
  {
    id: "justin-instagram",
    label: "Instagram",
    platform: "Instagram",
    url: "https://www.instagram.com/coderogueprject404/",
    source: false,
  },
  {
    id: "justin-whatsapp",
    label: "WhatsApp-Gruppe",
    platform: "WhatsApp",
    url: "https://chat.whatsapp.com/Cp0287QWDIoJozhNYE65mC",
    source: false,
  },
  {
    id: "nexus-shop",
    label: "CR404 Nexus Shop",
    platform: "Shop",
    url: "https://cr-404.vercel.app",
    source: false,
  },
  {
    id: "nexus-app",
    label: "CR404 Nexus App",
    platform: "App",
    url: "https://cr404-nexus.base44.app",
    source: false,
  },
  {
    id: "justin-github",
    label: "GitHub",
    platform: "GitHub",
    url: "https://github.com/arondakoa",
    source: false,
  },
  {
    id: "justin-linkedin",
    label: "LinkedIn",
    platform: "LinkedIn",
    url: "https://www.linkedin.com/in/justin-geskes-1a0bb1319/",
    source: false,
  },
];

export function visibleSocialLinks(links: SocialLink[] = socialLinks): SocialLink[] {
  return links.filter((item) => item.url.trim() !== "");
}
