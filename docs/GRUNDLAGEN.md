# Grundlagen: Skills, Reasoning, Tokens

## Was ist ein Skill

Ein Skill ist ein Ordner mit einer Datei `SKILL.md` und optionalen
Hilfsdateien (Skripte, Vorlagen, Referenzen). Er schreibt einem KI-Agenten
eine wiederkehrende Vorgehensweise vor - wie eine Dienstanweisung für eine
Aufgabe, nicht wie ein eigenes Programm.

Der Aufbau folgt einem offenen Standard (agentskills.io). Die `SKILL.md`
beginnt mit einem Kopf (Frontmatter) aus genau zwei Pflichtfeldern:

- `name`: Kleinschreibung mit Bindestrichen, identisch mit dem Ordner.
- `description`: Der Trigger. Sie beschreibt, **wann** der Skill passt.
  Der Agent entscheidet nur über diesen Text, ob er den Skill lädt.

Der Rest der Datei ist Fließtext mit dem Ablauf. Hilfsdateien gehören zum
Ordner und werden nur gelesen, wenn der Ablauf auf sie verweist.

Damit unterscheidet sich ein Skill von zwei Nachbarkonzepten:

| Konzept | Was es ist | Unterschied zum Skill |
|---|---|---|
| Custom Instructions / AGENTS.md | Dauerhafte Regeln für jeden Chat | Gilt immer; ein Skill gilt nur bei passender Aufgabe |
| Agent / App | Eigenständiger Assistent mit eigenem Verhalten | Bringt eigene Orchestrierung mit; ein Skill ist nur Procedur-Wissen im bestehenden Agenten |

### Die drei Stufen des Ladens (progressive disclosure)

1. **Verzeichnis:** Beim Start sieht der Agent nur Name und Beschreibung
   aller installierten Skills. Das kostet wenig Kontext.
2. **Anlass:** Passt eine Anfrage zur Beschreibung, wird der Text der
   `SKILL.md` in den Kontext geladen.
3. **Ressourcen:** Skripte und Referenzdateien liest der Agent erst, wenn
   der Ablauf sie braucht. Nicht referenzierte Dateien bleiben ungelesen.

Diese Stufen sind der Grund, warum Skills skalieren: 50 installierte Skills
kosten nur 50 Beschreibungen, nicht 50 Anleitungen.

## Was ist Reasoning

Reasoning (dt. etwa "Überlegenskette") sind Rechen- und Schrittschritte des
Modells, die vor oder zwischen den sichtbaren Antworten laufen. Der Agent
wägt ab: Welche Dateien lese ich? Welcher Regelzweig gilt? War die letzte
Aktion erfolgreich? Im Copilot CLI ist der Aufwand als "thinking effort"
sogar einstellbar (Quelle: VS Code 1.116 Release Notes).

Reasoning kostet dieselbe Rechnung wie sichtbarer Text, nur unsichtbar.
Ein gut geschriebener Skill senkt den Reasoning-Aufwand: Je klarer der
Ablauf und die harten Regeln (hier: "keine Geschichte vor der Freigabe"),
desto weniger Abwägung braucht das Modell pro Runde. Unklare Anweisungen
erzeugen Denk-Loopings und Ausreißer; präzise Abschnitte mit "immer/niemals"
sparen sie.

## Verdichten und Auslagern - und warum

**Verdichten** heißt: von einem Text nur das in den Anweisungstext
übernehmen, was in *jeder* Runde gelten muss - Grundsätze, Phasenfolge,
Haltelinien. **Auslagern** heißt: Details, die nur in einer Phase gebraucht
werden, in separate Dateien schreiben und per Name abrufbar machen.

Beide Techniken lösen denselben Konflikt: Der Vorrat an Kontext, den ein
Modell pro Runde mit sich trägt, ist begrenzt und ist das Kosten- und
Qualitätsbudget zugleich.

Gründe für die Aufteilung:

1. **Platz:** Ein Anweisungsfeld in Microsofts Declarative Agents fasst
   8.000 Zeichen. Der Originaltext des großen Scrollytelling-Skills misst
   rund 16.500 Zeichen - ohne Verdichten passte er dort nie hinein.
2. **Preis:** Jedes Zeichen im Systemkontext wird in *jeder* Anfrage erneut
   mitgenommen. Wer Details permanent vorhält, zahlt sie in jeder Runde.
3. **Trefferquote:** Modelle befolgen einen knappen Kerntext zuverlässiger
   als eine Wand aus 40 Regeln. Ausgelagerte Fragmente werden bei Bedarf
   gezielt gesucht.

Beispiel aus dem Mutterprojekt: Die 20 Entdeckungsfragen, die
Motion-Tabelle und das Brief-Template wanderten in drei Wissensdateien;
im verbleibenden Anweisungstext (7.105 Zeichen) stehen nur noch der
Phasenablauf, die Grundsätze und die Sätze "öffne die Datei X in Phase Y".

Grenze des Auslagerns: Wissensquellen werden inhaltlich durchsucht, nicht
garantiert vollständig gelesen. Regeln, die **jeden** Turn betreffen
(Wortlimit pro Schritt, Spiegel-Regel, Belegpflicht für Zahlen), müssen
deshalb im Kerntext bleiben.

## Token-Nutzung verstehen

Der Kontext eines Laufs setzt sich zusammen aus:

1. Systemtext des Produkts + Werkzeuglisten (fix, vom Anbieter).
2. Name + Beschreibung aller Skills (klein, immer).
3. Text der zuletzt geladenen `SKILL.md` (mittel, einmal geladen fast
   immer dabei, bis die Session endet).
4. Sprachwechsel, Dateiauszüge, Werkzeugegebnisse (wächst mit der Arbeit).

Als Richtwert gilt: ein Token entspricht grob drei bis vier Zeichen. Der
Mini-Skill (rund 6.000 Zeichen) belegt also etwa 1.500-2.000 Tokens,
nachdem er ausgelöst wurde - vorher kostet er nur seine Beschreibung.

Praktische Folgen:

- **Dateien zählen wie Text.** Ein 100-seitiges PDF als Anlage ist teurer
  als eine dreiseitige Zusammenfassung mit denselben Fakten.
- **Lange Sessions häufen sich an.** Jede Runde schickt den bisherigen
  Verlauf erneut; deshalb ist ein neuer Chat für eine neue Geschichte
  billiger als der zwanzigste Turn im alten.
- **Kontingente sind Interaktions-Kontingente.** Der Copilot-Free-Plan zählt
  Anfragen statt Zeichen. Am Besitzer-Konto dieses Repos gemessen (Dezember
  2026): 2.000 Vervollständigungen und 200 Chat-/Agent-Anfragen pro Monat.
  Die offizielle Doku nennt für Free daneben bis zu 50 Premium-Anfragen und
  stellt schrittweise auf KI-Credits um - reasoning-lastige Modelle zählen
  dort pro Anfrage stärker. Die Zahl hängt also vom Produktstand ab;
  nachprüfbar steht sie in den eigenen Konto-Einstellungen unter Copilot.
- **Komprimierung ist Notbremse, nicht Plan.** Wenn der Kontext voll ist,
  fasst das Produkt den Verlauf zusammen und verliert dabei Details.
  Saubere Auslagerung und neue Chats vermeiden das.
