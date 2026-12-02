# Copilot-Versionen: Unterschiede und Lauforte

"Der Copilot" ist kein einzelnes Produkt. Fünf Oberflächen nutzen denselben
Skill auf sehr unterschiedliche Weise.

## Überblick

| Oberfläche | Was sie ist | Nutzt den Skill? | Wo läuft der Code? |
|---|---|---|---|
| VS Code (Copilot eingebaut) | Code-Editor mit Chat und Agent-Modus | ja - `.github/skills/` im geöffneten Ordner | auf deinem Rechner |
| Copilot CLI | Agent im Terminal | ja - gleicher Ordner | auf deinem Rechner |
| Copilot Cloud Agent (github.com) | Agent mit Sandbox auf GitHub | ja - Ordner des gewählten Repos | in einer GitHub-Sandbox, nicht bei dir |
| Visual Studio / JetBrains | IDEs mit Copilot | ja, Support teils als "partial" ausgewiesen | auf deinem Rechner |
| Microsoft 365 Copilot (Teams, Web) | Büro-Copilot mit Agent Builder | nein als SKILL.md - Ersatz: Anweisungstext + Wissensdateien (Declarative Agent) | im Microsoft-Tenant; Dateien aus einer Python-Sandbox |

Zwei Begriffe aus der letzten Spalte, weil sie die Laufrichtung bestimmen:

- **Declarative Agent**: Ein Agent, der nur aus Konfiguration besteht -
  Anweisungstext (max. 8.000 Zeichen), Wissensquellen, optionale
  API-/MCP-Werkzeuge. Orchestrator und Modelle stellt Microsoft; eigener
  Code oder Hosting ist nicht vorgesehen. Der Gegenentwurf ("Custom Engine
  Agent") stellt eigene Orchestrierung und Modelle.
- **Sandbox**: Ein weggeworfener Rechner, den der Dienst für eine Session
  mietet. Cloud-Agent-Sessions laufen auf GitHub-eigener Infrastruktur
  (Actions-Technik); die Python-Sandbox von 365-Copilot erzeugt Dateien zum
  Herunterladen. Beides ist nicht dein Rechner: Browser öffnen, Git-Push,
  lokale Dateien sehen - dort nicht ohne Weiteres.

## PPT und HTML: wie sie entstehen, wo sie laufen

**Wie.** Aus derselben Geschichte entstehen zwei Dateien: `build-deck.py`
erzeugt `deck.pptx` programmatisch über python-pptx (eine Folie pro Beat,
Gate-Folie in Akzentfarbe, Sprechernotizen aus den Regie-Informationen);
die HTML-Seite schreibt das Modell als eine einzige Datei ohne
Build-Werkzeug (IntersectionObserver für die Scroll-Effekte, CSS-
Variablen aus den Design-Tokens).

**Wo.** Auf VS Code, CLI und JetBrains läuft beides auf dem eigenen
Rechner: Das Skript startet der Agent dort, `deck.pptx` und HTML öffnen per
Doppelklick. Im Cloud-Agent liefen die Befehle in der GitHub-Sandbox - die
fertigen Dateien muss man dort aus der Session herunterladen, ein
geöffneter Browser oder git push entfallen. In Microsoft 365 Copilot
schließlich gibt es keine lokale Ausführung: Ein Declarative Agent kann
über seine Python-Sandbox HTML- und einfache Datei-Ausgaben erzeugen und
zum Download bereitstellen; das python-pptx-Skript dieses Skills läuft
dort nicht, es wäre durch eine Plugin-Anbindung (API/MCP) zu ersetzen.

**Konsequenz für die Schulung:** Mit diesem Repo und VS Code sind alle
drei oben genannten lokalen Oberflächen vollständig lauffähig; für
einzelne Demo-Geschichten genügt der Free-Plan des GitHub-Kontos. Bei
Workshops mit mehreren Durchläufen pro Teilnehmendem kann das
Free-Kontingent (Stand unten) knapp werden - dann ein Pro-Monat-Upgrade
einplanen. Cloud- und 365-Weg sind
Demonstrationen für "überall dieselbe Geschichte", nicht der Übungsmodus.

## Versions- und Lizenz-Stand

- VS Code: GitHub Copilot ist seit Version 1.116 eingebaut; das frühere
  Zusatz-Paket Copilot Chat und die noch ältere reine Vervollständigungs-
  Erweiterung sind nicht mehr nötig.
- Skill-Ablage: Projekt-Skills liegen im Repo unter `.github/skills/`,
  persönliche im eigenen Konto unter `~/.copilot/skills/`. Beide Orte
  nutzt die Copilot-Oberfläche in VS Code, CLI und Cloud Agent. Die
  zusätzlichen Ordner `.claude/skills/` und `.agents/skills/` liest nur
  eine Teilmenge der Session-Typen mit (Local-Sessions; die experimentelle
  Codex-Integration findet `.github/skills/`).
  (Quelle: VS Code-Agent-Skills-Dokumentation.)
- Free-Plan: am Besitzer-Konto dieses Repos gemessen (Stand Dezember 2026)
  2.000 Vervollständigungen und 200 Chat-/Agent-Anfragen pro Monat. Die
  offizielle Doku nennt für Free bis zu 50 Premium-Anfragen und stellt auf
  KI-Credits um; maßgeblich ist der Stand im eigenen Copilot-Konto. Eine
  Mini-Skill-Geschichte braucht typischerweise 10-20 Anfragen.
