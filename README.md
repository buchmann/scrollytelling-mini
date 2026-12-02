# Scrollytelling Mini

Ein GitHub-Copilot-Skill, der aus einer rohen Idee eine Kundengeschichte macht:
zunächst Design-Setup (Farben, Schriften, Marke), dann sieben Erzähl-Schritte
mit Freigabe, am Ende zwei Dateien: `deck.pptx` und eine selbststartende
HTML-Seite. Gedacht für Schulungen: Teilnehmende brauchen nur VS Code mit
Copilot-Login und dieses Repo geöffnet.

## Schnellstart

1. VS Code öffnen (Copilot ist ab VS Code 1.116 eingebaut; Anmelden über das
   Roboter-Symbol unten rechts mit dem GitHub-Account).
2. Dieses Repo als Ordner öffnen, Chat öffnen (Cmd/Ctrl + L), Modus **Agent**
   wählen.
3. Tippen: `Ich habe eine Idee für einen Pitch: <zwei Sätze>.`
   Der Assistent stellt zuerst vier Fragen (Marke, Farben, Schriften, Idee)
   und erst danach entsteht die Geschichte. Alternativ direkt anrufen:
   `/scrollytelling-mini`.

Voraussetzung für das PowerPoint ist das kostenlose Paket `python-pptx`.
Der Assistent installiert es bei Bedarf selbst; Teilnehmende tippen keine
Befehle.

## Inhalt des Repos

| Pfad | Zweck |
|---|---|
| `.github/skills/scrollytelling-mini/SKILL.md` | Der Skill selbst: Ablauf, Regeln, Datenmodelle |
| `.github/skills/scrollytelling-mini/scripts/build-deck.py` | Erzeugt `deck.pptx` aus `story.json` + `tokens.json` |
| `docs/GRUNDLAGEN.md` | Was ein Skill ist, Reasoning, Verdichten und Auslagern, Token-Nutzung |
| `docs/SKILL-ARCHITEKTUR.md` | Aufbau genau dieses Skills: Dateien, Phasen, Datenfluss |
| `docs/COPILOT-VERSIONEN.md` | Welche Copilot-Version was kann und wo der Code läuft |

## Einordnung

Der Mini-Skill ist die Schulungsvariante eines vollständigen
Scrollytelling-Baukastens (13 Schritte, Recherche, Veröffentlichung).
Entfernt sind Recherche-Protokoll, Claims-Register und Publish; erhalten
blieben die beiden didaktischen Kernregeln: das Gate zwischen "Warum
wechseln?" und "Warum wir?", und die Spiegel-Regel (jedes Problem aus Akt I
taucht in Akt II wieder auf).
