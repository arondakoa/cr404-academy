import start from "../../docs/01-start.md?raw";
import architektur from "../../docs/02-architektur.md?raw";
import vorbereitung from "../../docs/03-vorbereitung.md?raw";
import installation from "../../docs/04-installation.md?raw";
import umgebungen from "../../docs/05-abhaengigkeiten.md?raw";
import ersterAgent from "../../docs/06-erster-agent.md?raw";
import intelligenz from "../../docs/07-intelligenz.md?raw";
import automationen from "../../docs/08-automationen.md?raw";
import ideen from "../../docs/09-eigene-ideen.md?raw";
import mvp from "../../docs/10-mvp.md?raw";
import sicherheit from "../../docs/11-sicherheit.md?raw";
import faq from "../../docs/12-fehlerhilfe.md?raw";
import glossar from "../../docs/13-glossar.md?raw";
import quellen from "../../docs/14-quellen.md?raw";
import rechtliches from "../../docs/15-rechtliches.md?raw";
import msit from "../../docs/16-weiterbildung-msit.md?raw";

export const chapters = [
  { id: "start", label: "Start", source: start },
  { id: "architektur", label: "Architektur", source: architektur },
  { id: "vorbereitung", label: "Vorbereitung", source: vorbereitung },
  { id: "installation", label: "Installation", source: installation },
  { id: "umgebungen", label: "Umgebungen", source: umgebungen },
  { id: "erster-agent", label: "Erster Agent", source: ersterAgent },
  { id: "intelligenz", label: "Intelligenz", source: intelligenz },
  { id: "automationen", label: "Automationen", source: automationen },
  { id: "ideen", label: "Eigene Ideen", source: ideen },
  { id: "mvp", label: "MVP", source: mvp },
  { id: "sicherheit", label: "Sicherheit", source: sicherheit },
  { id: "faq", label: "Fehlerhilfe", source: faq },
  { id: "glossar", label: "Glossar", source: glossar },
  { id: "quellen", label: "Quellen", source: quellen },
  { id: "msit", label: "Weiterbildung: MSIT", source: msit },
  { id: "rechtliches", label: "Rechtliches", source: rechtliches },
];

export const linkMap = Object.fromEntries(
  [
    ["01-start.md", "start"],
    ["02-architektur.md", "architektur"],
    ["03-vorbereitung.md", "vorbereitung"],
    ["04-installation.md", "installation"],
    ["05-abhaengigkeiten.md", "umgebungen"],
    ["06-erster-agent.md", "erster-agent"],
    ["07-intelligenz.md", "intelligenz"],
    ["08-automationen.md", "automationen"],
    ["09-eigene-ideen.md", "ideen"],
    ["10-mvp.md", "mvp"],
    ["11-sicherheit.md", "sicherheit"],
    ["12-fehlerhilfe.md", "faq"],
    ["13-glossar.md", "glossar"],
    ["14-quellen.md", "quellen"],
    ["15-rechtliches.md", "rechtliches"],
    ["16-weiterbildung-msit.md", "msit"],
  ],
);
