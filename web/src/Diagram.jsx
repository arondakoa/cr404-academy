export function Diagram() {
  return (
    <figure className="diagram">
      <svg viewBox="0 0 840 470" role="img" aria-labelledby="flow-title flow-desc">
        <defs>
          <marker id="arrowhead" markerWidth="8" markerHeight="8" refX="7" refY="3" orient="auto">
            <polygon points="0 0, 8 3, 0 6" fill="#e3a45d" />
          </marker>
        </defs>
        <title id="flow-title">Datenfluss der Werkstatt</title>
        <desc id="flow-desc">
          Eine Aufgabe geht an den Orchestrator, dann an den Router und von dort
          an genau einen Agenten. Ergebnisse bleiben eine Anzeige. Entwürfe warten
          auf einen Menschen. Der Papiertest schreibt nur ins lokale Heft.
        </desc>
        <rect x="0" y="0" width="840" height="470" rx="18" className="diagram-bg" />
        <FlowBox x={40} y={28} w={170} h={58} label="Deine Aufgabe" tone="warm" />
        <FlowBox x={280} y={28} w={190} h={58} label="Orchestrator" tone="sage" />
        <FlowBox x={540} y={28} w={150} h={58} label="Router" tone="sage" />
        <Arrow x1={210} y1={57} x2={280} y2={57} />
        <Arrow x1={470} y1={57} x2={540} y2={57} />
        <FlowBox x={40} y={150} w={200} h={64} label="Recherche" sub="erklärt, legt Notizen" />
        <FlowBox x={300} y={150} w={220} h={64} label="Entwurf" sub="wartet auf dich" />
        <FlowBox x={580} y={150} w={220} h={64} label="Papiertest" sub="nur lokales Heft" />
        <Arrow x1={615} y1={86} x2={140} y2={150} />
        <Arrow x1={615} y1={86} x2={410} y2={150} />
        <Arrow x1={615} y1={86} x2={690} y2={150} />
        <FlowBox x={40} y={280} w={200} h={58} label="Notizen auf dem Rechner" />
        <FlowBox x={300} y={280} w={220} h={58} label="Du gibst frei" tone="warm" />
        <FlowBox x={580} y={280} w={220} h={58} label="Nichts an eine Börse" tone="warm" />
        <Arrow x1={140} y1={214} x2={140} y2={280} />
        <Arrow x1={410} y1={214} x2={410} y2={280} />
        <Arrow x1={690} y1={214} x2={690} y2={280} />
        <FlowBox x={180} y={380} w={480} h={58} label="Anzeige, nichts geht nach draußen" tone="sage" />
        <Arrow x1={140} y1={338} x2={300} y2={380} />
        <Arrow x1={410} y1={338} x2={420} y2={380} />
        <Arrow x1={690} y1={338} x2={560} y2={380} />
      </svg>
      <figcaption>
        Zeitplan und Gesundheitscheck hängen an der Leitung, sie sind keine eigene
        Fachkraft. Dieselbe Kette steht unter dem Bild noch einmal als Liste.
      </figcaption>
      <ol className="flow-list">
        <li>Du schreibst eine Aufgabe.</li>
        <li>Der Orchestrator nimmt sie an.</li>
        <li>Der Router wählt Recherche, Entwurf oder Papiertest.</li>
        <li>Recherche kann eine Notiz lokal speichern.</li>
        <li>Ein Entwurf wartet, bis du ihn selbst veröffentlichst.</li>
        <li>Der Papiertest schreibt ins Heft und kontaktiert keine Börse.</li>
        <li>Die Anzeige bleibt auf deinem Bildschirm.</li>
      </ol>
    </figure>
  );
}

function FlowBox({ x, y, w, h, label, sub, tone = "plain" }) {
  const nx = Number(x);
  const ny = Number(y);
  const nw = Number(w);
  const nh = Number(h);
  return (
    <g className={`flow-box tone-${tone}`}>
      <rect x={nx} y={ny} width={nw} height={nh} rx="12" />
      <text x={nx + nw / 2} y={sub ? ny + 26 : ny + nh / 2 + 5} textAnchor="middle">
        {label}
      </text>
      {sub ? (
        <text x={nx + nw / 2} y={ny + 46} textAnchor="middle" className="flow-sub">
          {sub}
        </text>
      ) : null}
    </g>
  );
}

function Arrow({ x1, y1, x2, y2 }) {
  return (
    <line x1={x1} y1={y1} x2={x2} y2={y2} className="flow-arrow" markerEnd="url(#arrowhead)" />
  );
}
