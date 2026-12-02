# Architektur des Skills scrollytelling-mini

## Dateien und ihre Rollen

```
scrollytelling-mini/
├── SKILL.md                  Trigger (Kopf) + Ablauf (Phasen 1-3) + Regeln
└── scripts/
    └── build-deck.py         story.json + tokens.json -> deck.pptx
```

Zwei Dateien, klare Trennung: Die `SKILL.md` enthält alles, was das Modell
entscheiden muss; das Skript enthält alles, was Zahlen exakt können muss
(Folienmaße, Farb-Werte, Schriftgrößen). Das HTML schreibt das Modell
dagegen direkt - Struktur ist dort einfach genug, dass ein Skript nicht
nötig ist.

## Datenfluss

```mermaid
flowchart LR
    A[Idee der Teilnehmer<br/>1-2 Saetze] --> B[Design-Setup<br/>Marke, Farben, Schriften]
    B --> C[Story-Vorschlag<br/>7 Beats, im Chat]
    C --> D{Freigabe?}
    D -- nein --> C
    D -- ja --> E[story.json<br/>+ tokens.json]
    E --> F[build-deck.py<br/>python-pptx]
    E --> G[HTML-Datei<br/>schreibt das Modell selbst]
    F --> H[deck.pptx<br/>PowerPoint, lokal]
    G --> I[slug.html<br/>Browser, Doppelklick]
```

Die beiden Ausgabezweige teilen sich genau eine Wahrheit: `story.json`
(Schritte, Reihenfolge, Gate, Spiegel-Beziehungen) und `tokens.json`
(Marke, Titel, zwei Schriften, drei Farben). Was im Deck steht, steht in
der Seite - und umgekehrt.

### tokens.json (Design-Token, nach Phase 1 eingefroren)

```json
{
  "brand": "allwaysbeginner",
  "title": "<Storytitel>",
  "font_head": "Calibri Light",
  "font_body": "Calibri",
  "colors": {"bg": "FFFFFF", "text": "161616", "accent": "1D4ED8"}
}
```

Farben ohne Rautenzeichen, Schriften müssen in PowerPoint vorhanden sein -
beides trägt dazu bei, dass die Datei auf jedem Schulungsrechner gleich
aussieht.

### story.json

Dasselbe Schema wie im großen Scrollytelling-Skill, nur mit sieben
Schritten statt dreizehn. Wichtig sind vier Felder:

| Feld | Funktion im Ablauf |
|---|---|
| `act` | 1 = vor dem Gate, 2 = danach. Prüft die Vendor-frei-Regel. |
| `gate: true` | genau ein Schritt; färbt im Deck die Folie in Akzentfarbe |
| `text` | <= 45 Woerter, dieselbe Grenze wie im HTML |
| `mirrors` | Schritt 6 nennt die Symptome aus Akt I - die Spiegel-Regel, maschinenlesbar |

Der Validator des großen Skills (`../scrollytelling/scripts/validate-story.py`,
nur Python-Standardbibliothek) prüft genau diese Felder. Er läuft aber nur,
wenn der große Skill im selben Skills-Ordner mitinstalliert ist - ist er
nicht vorhanden, prüft der Assistent dieselben Punkte direkt am Text.

## build-deck.py im Detail

Aufruf: `python3 scripts/build-deck.py <story.json> <tokens.json> <out.pptx>`

Aufbau einer Folie pro Beat, 16:9 (13,33 x 7,5 Zoll):

1. Deckblatt: Marke in Akzentfarbe, Titel groß.
2. je Beat: kleine Kopfzeile "Nr - Beat-Name" (Gate zusätzlich "TOR"),
   mittig der Text. Schriftgröße nach Wortanzahl: 32/28/24 pt - das
   hält jede Folie randfrei, ohne dass die Datei nachbearbeitet werden
   muss.
3. Gate-Folie: Hintergrund in Akzentfarbe, Text in Hintergrundfarbe
   (beim Standard-Preset weiß), fett - der
   dramaturgische Knick wird zum sichtbaren Wechsel, wie im HTML das
   Theme wechselt.
4. Sprechernotiz je Folie: Transformation und Bedeutung des Beats. Damit
   ist das Deck vortragbar, ohne dass Regieanweisungen die Folie füllen.

Abhängigkeit: `python-pptx` (kostenlos via pip). Der Assistent installiert
es selbst; das ist die einzige Kommandozeilen-Aktion im ganzen Ablauf.

## Warum der Ablauf so gebaut ist

- **Design vor Story.** Farben und Schriften werden am Anfang eingefroren,
  damit Spätänderungen beide Ausgaben treffen statt nur eine. Ein Deck mit
  vierzehn einzeln nachgefärbten Folien wäre nicht wartbar.
- **Ein Bildschirm für den Story-Vorschlag.** Sieben Beats passen ohne
  Blättern in den Chat; die Freigabe-Hürde bleibt erhalten, weil ohne sie
  das Modell eine fertige Datei aus einer unerzählten Idee baut.
- **Kein Build-Tool, keine Bibliotheken für das HTML.** IntersectionObserver
  und CSS-Variablen sind Standard; die Datei läuft per Doppelklick ohne
  Server - in Schulungen mit Gast-WLAN entscheidend.
- **Harte Regeln im Text, Zahlenexaktes im Skript.** Wortgrenzen, Gate und
  Spiegelung prüft das Modell selbst (Textfragen); Folienmaße und Farb-
  Hexwerte erdacht es nicht (Zahlenfragen).
