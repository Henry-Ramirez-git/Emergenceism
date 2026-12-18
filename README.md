# Emergent Atelier – Kausaler Emergentismus

Ein Python-Programm, das Bilder (und optional 3D-Skulpturen) allein aus einfachen Regeln erzeugt. Kein Zufall, keine Vorlage: Fünf winzige „Artists“ arbeiten gemeinsam auf einer Leinwand, und aus ihrer Wechselwirkung entsteht ein Bild, das niemand vorher gezeichnet hat.

**Inhalt**

1. [Manifest des Emergentismus](#1-manifest-des-emergentismus)
2. [Programm in Visual Studio Code starten](#2-programm-in-visual-studio-code-starten)
3. [Was das Programm macht](#3-was-das-programm-macht)
4. [Häufige Fragen](#4-häufige-fragen)

---

## 1. Manifest des Emergentismus

> *„Es gibt keinen Zufall auf der Leinwand, nur unsere Unfähigkeit, die Konsequenzen einfacher Regeln weit genug vorauszudenken.“*

**Emergenz** bedeutet: Ein Ganzes zeigt Eigenschaften, die in keinem seiner Teile stecken. Ein einzelnes Wassermolekül ist nicht nass, „Nässe“ gibt es erst im Zusammenspiel von Milliarden. Eine einzelne Ameise kennt keinen Bauplan, doch die Kolonie baut Straßen, Brücken und Klimaanlagen. Eine Nervenzelle feuert oder feuert nicht, doch aus rund 86 Milliarden davon entstehen Wahrnehmung, Erinnerung und das Gefühl, jemand zu sein. Der Mensch ist das vielleicht erstaunlichste Beispiel: Aus Chemie wird Leben, aus Leben Verstand, aus Verstand Kultur. Auf jeder Stufe gelten dieselben schlichten Naturgesetze, und doch ist jede Stufe etwas Neues.

**Determinismus** heißt: Jeder Zustand folgt zwingend aus dem vorherigen. Wer die Regeln und den Anfangszustand exakt kennt, hat damit alles festgelegt, es gibt keine Würfel. Man könnte meinen, ein deterministisches System sei deshalb durchschaubar. Das Gegenteil ist der Fall. Schon drei Himmelskörper, die sich nach Newtons einfachem Gesetz anziehen, haben keine allgemeine geschlossene Lösung. Die Zukunft ist festgelegt, aber der einzige Weg, sie zu erfahren, ist, die Zeit tatsächlich ablaufen zu lassen. Die Informatik nennt das *Unvorhersagbarkeit durch Rechenaufwand*, die Philosophie unterscheidet hier zwischen **schwacher Emergenz** (das Neue folgt aus den Teilen, lässt sich aber nur durch Simulation ableiten) und **starker Emergenz** (das Neue sei selbst im Prinzip nicht aus den Teilen ableitbar). Ob es Letzteres gibt, etwa beim Bewusstsein, ist umstritten. Dieses Projekt steht auf Seiten der schwachen Emergenz.

**Der Computer** ist dafür das ideale Labor. Er führt Regeln mit absoluter Treue aus, ohne Müdigkeit und ohne Erwartungen. Schon Conways „Spiel des Lebens“ zeigt mit drei Regeln für lebende und tote Zellen Gleiter, Oszillatoren und sogar universelle Rechner. Auch Künstliche Intelligenz ist ein Kind der Emergenz: Ein neuronales Netz besteht aus nichts weiter als Multiplikationen, Additionen und einer simplen Nichtlinearität, milliardenfach wiederholt. Kein Entwickler schreibt dort „Grammatik“, „Humor“ oder „Programmieren“ hinein. Solche Fähigkeiten tauchen im Training auf, und mit wachsender Größe erscheinen manche scheinbar plötzlich. Ob das echte Sprünge oder ein Messartefakt sind, wird in der Forschung diskutiert, aber dass die Fähigkeiten nicht einzeln einprogrammiert wurden, ist unstrittig. Auch ein trainiertes Modell ist im Kern eine deterministische Rechenvorschrift. Der Zufall kommt erst beim Auswählen der Wörter hinzu, und selbst den könnte man festlegen.

**Der Kausale Emergentismus** macht diese Grenze unseres Vorstellungsvermögens zum ästhetischen Erlebnis. Er folgt drei Dogmen:

1. **Atomarität:** Jeder Akteur ist so simpel, dass man seine Regel in Sekunden versteht.
2. **Strenger Determinismus:** Kein `random()`. Dieselben Startwerte ergeben dasselbe Bild. Das Überraschende entsteht allein durch Nichtlinearität und Wechselwirkung.
3. **Sichtbare Emergenz:** Ein Artist allein ist langweilig. Erst viele zusammen erschaffen, was niemand vor dem Start im Kopf rendern könnte.

Das Werk ist damit ein Beweis durch Anschauung: Schönheit braucht weder Zufall noch Absicht, nur einfache Regeln, die einander begegnen.

---

## 2. Programm in Visual Studio Code starten

**Voraussetzungen**

- Python 3.9 oder neuer (python.org). Unter Windows beim Installieren „Add Python to PATH“ anhaken.
- In VS Code die Erweiterung **Python** (von Microsoft) installieren: `Strg+Shift+X`, nach „Python“ suchen.

**Schritt für Schritt**

1. **Ordner öffnen:** In VS Code *Datei → Ordner öffnen…* und den Ordner `emergent_atelier` wählen. `main.py` muss direkt im geöffneten Ordner liegen, sonst findet Python die Module `core` und `artists` nicht.
2. **Terminal öffnen:** `` Strg+Ö `` oder *Terminal → Neues Terminal*.
3. **Virtuelle Umgebung anlegen** (empfohlen):
   ```bash
   python -m venv .venv
   ```
4. **Umgebung aktivieren:**
   - Windows (PowerShell): `.venv\Scripts\Activate.ps1`
   - Mac/Linux: `source .venv/bin/activate`

   Falls PowerShell das blockiert, einmalig ausführen: `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`. Wenn VS Code fragt, ob es die neue Umgebung verwenden soll, bestätige das.
5. **Abhängigkeiten installieren:**
   ```bash
   pip install -r requirements.txt
   ```
6. **Starten:**
   ```bash
   python main.py
   ```
   Das dauert je nach Rechner etwa 20 bis 60 Sekunden. Danach liegen in `output/` die Ergebnisse (die PNG-Datei kannst du in VS Code per Klick öffnen).

> Wird `python` nicht gefunden, versuche `py` (Windows) bzw. `python3` (Mac/Linux). Ein Klick auf ▶ in `main.py` startet nur die Standardvariante ohne Optionen.

**Optionen**

| Befehl | Wirkung |
|---|---|
| `python main.py` | Volles Werk (2D, 1024×1024, 2000 Ticks) |
| `python main.py --size 512 --ticks 800 --no-gif` | Schneller Test (verändert das Bild!) |
| `python main.py --only gravity,walker` | Nur ausgewählte Artists |
| `python main.py --series` | Ablationsreihe: 1 → 3 → 5 Artists als Vergleichstafel `series.png` |
| `python main.py --3d` | Voxel-Skulptur als `.ply` und `.obj` |
| `python main.py --verify` | Rechnet zweimal und vergleicht den Fingerabdruck |
| `python main.py --out output/lauf_02` | Ergebnisse in einen anderen Ordner schreiben |

**Ausgabedateien in `output/`**

| Datei | Inhalt |
|---|---|
| `final_artwork.png` | Das fertige Bild |
| `emergence.gif` | Zeitraffer des Entstehens |
| `manifest.json` | Die „DNA“: alle Parameter, Artist-Liste und ein SHA-256-Fingerabdruck des Ergebnisses |
| `sculpture.ply` / `sculpture.obj` | Nur im 3D-Modus: Punktwolke bzw. Würfel-Mesh |

---

## 3. Was das Programm macht

### Das Grundprinzip in einem Satz

Eine **Leinwand** (Canvas) wird in **2000 Zeitschritten** („Ticks“) von **fünf kleinen Programmen** („Artists“) bearbeitet, die einander nicht kennen und nur über die Leinwand indirekt miteinander kommunizieren, so wie Ameisen über Duftspuren (*Stigmergie*).

### Ablauf eines Programmlaufs

1. `main.py` liest die Startwerte aus `config.py`.
2. Es erzeugt einen leeren, weißen Canvas und die fünf Artists.
3. Die Engine wiederholt 2000-mal: jeder Artist macht **einen** Schritt, immer in derselben Reihenfolge (Gravity → Harmonic → Diffusion → Walker → Threshold). Danach werden alle Werte auf den erlaubten Bereich 0 bis 1 begrenzt.
4. Alle 40 Ticks wird ein Zeitraffer-Bild gespeichert.
5. Am Ende werden Bild, GIF und `manifest.json` geschrieben.

### Der Canvas: Sichtbares und Unsichtbares

Die Leinwand hat mehrere Schichten, jede ein Zahlenfeld mit einem Wert pro Pixel:

- **`rgb`** (sichtbar): die Farbe. Startet weiß.
- **`energy`** (unsichtbar): so etwas wie Duft, Wärme oder Ladung. Man sieht sie nicht, aber die Artists reagieren auf sie.
- **`frozen`** (unsichtbar): markiert „kristallisierte“ Pixel, die nicht mehr übermalt werden.

Die Leinwand ist ein **Torus**: Wer rechts hinausläuft, kommt links wieder herein. Nichts geht verloren. Im 3D-Modus kommt eine Dichte-Schicht hinzu, und die Leinwand wird zum Voxel-Würfel.

### Die Dateien im Überblick

**`main.py`** ist der Einstiegspunkt. Es liest die Kommandozeilen-Optionen, baut die Konfiguration, erzeugt Canvas und Artists und startet die Engine. Die Liste `ARTISTS` legt fest, welche Artists mitspielen und in welcher Reihenfolge: **eine Zeile auskommentieren, und der Artist ist weg.** Zusätzlich enthält die Datei die Ablationsreihe (`--series`) und die Determinismus-Prüfung (`--verify`).

**`config.py`** ist die „DNA“ des Werks. Hier stehen alle Startwerte: Größe, Anzahl Ticks und die Parameter jedes Artists. Wer eine Zahl ändert, erschafft ein anderes Universum. Besonders wirkungsvoll sind die Massen und Geschwindigkeiten der drei Körper (`gravity → bodies`), die Reizschwelle `threshold → level` und `walker → turn_angle`. `CONFIG_3D` enthält die Abweichungen für den 3D-Modus.

**`core/canvas.py`** ist die Leinwand mit den oben beschriebenen Schichten sowie Methoden zum Lesen, Malen, Energie-Hinzufügen und Begrenzen.

**`core/base_artist.py`** definiert das Interface, das jeder Artist erfüllen muss (eine Methode `step`). Hier stehen auch `dsin` und `dcos`, eigene Sinus- und Kosinus-Funktionen, die nur Grundrechenarten benutzen. So kommt auf jedem Rechner exakt dasselbe Ergebnis heraus.

**`core/engine.py`** ist der Orchestrator mit der Tick-Schleife, den Snapshots und dem Export.

### Die fünf Artists

Jeder Artist folgt einer einzigen, leicht verständlichen Regel.

#### 1. `artist_gravity.py` – Die drei Körper
**Regel:** Drei Massen ziehen sich nach Newton an. Je näher, desto stärker.
**Was er tut:** Er bewegt die drei Körper jeden Tick ein Stück weiter, malt hinter ihnen eine farbige Spur (rot, blau, orange) und streut an ihrer Position **Energie** aus.
**Allein:** Drei verschlungene farbige Linien, schön, aber nur Linien. Die gestörte „Achterbahn“ driftet langsam ins Chaos, bleibt aber im Bild.

#### 2. `artist_harmonic.py` – Der Taktgeber
**Regel:** Eine Sinuswelle gibt den Rhythmus vor.
**Was er tut:** An neun festen, symmetrisch angeordneten Punkten (6 außen, 3 innen) gibt er im Takt der Welle Energie-Impulse ab, aber nur in der positiven Halbwelle, also „pulsierend“.
**Allein:** Unsichtbar, denn er schreibt nur ins Energiefeld. Er sorgt dafür, dass im Bild nie völlige Ruhe herrscht, und setzt die symmetrischen Ankerpunkte.

#### 3. `artist_diffusion.py` – Die Entropie
**Regel:** Wärme fließt von heiß nach kalt (Wärmeleitung).
**Was er tut:** Jedes Pixel gleicht seine Energie ein wenig mit den vier Nachbarn aus, und insgesamt klingt die Energie ganz langsam ab. Aus scharfen Punkten und Linien werden weiche Hügel und Gefälle.
**Allein:** Nichts. Ohne Energie gibt es nichts zu verteilen. Er macht aus den punktuellen Spuren der anderen **Landschaften**, in denen die Läufer sich orientieren können.

#### 4. `artist_walker.py` – Die Läufer
**Regel:** Schau nach vorn, links und rechts. Dreh dich weg von der höchsten Energie. Mache einen Schritt und zeichne.
**Was er tut:** 700 virtuelle Pinsel starten in einem Sonnenblumenmuster (gleichmäßig verteilt, ohne Zufall). Jeder prüft die Energie in kurzem Abstand vor sich, dreht sich zur „ruhigeren“ Seite, geht 1,3 Pixel weiter und zieht eine feine, halbtransparente dunkle Linie. Gibt es keinen Reiz, läuft er in einer sanften Kurve.
**Allein:** Gleichförmige Kreisbögen, denn ohne Energie gibt es nichts zu meiden. Zusammen mit den anderen zeichnen die Läufer die **Konturlinien** der Energielandschaft: weiche Membranen um die Planetenbahnen und Ringe um die Harmonic-Punkte.

#### 5. `artist_threshold.py` – Der Kipp-Punkt
**Regel:** Wird es irgendwo zu viel, erstarrt es.
**Was er tut:** Wo die Energie die Schwelle (`0.3`) erreicht, wird das Pixel dauerhaft zum Kristall gefärbt (anfangs dunkelblau, später türkis, wie Jahresringe des Wachstums), und die Energie dort wird auf null zurückgesetzt. Kristalle werden nicht mehr übermalt.
**Allein:** Nichts. Er braucht Energie, die andere liefern. Zusammen mit Gravity entstehen die kräftigen türkisen Bahnen.

### Warum aus fünf simplen Regeln ein komplexes Bild wird

Die Artists bilden einen **Rückkopplungskreislauf**:

```
Gravity & Harmonic  ──erzeugen──▶  Energie
        ▲                              │
        │                         Diffusion verteilt sie
        │                              ▼
   Threshold  ◀──friert ein──   Energielandschaft  ──steuert──▶  Walker
        │                                                          │
        └─────── verbraucht Energie und verändert die ◀────────────┘
                 Landschaft für alle anderen          (malen sichtbare Linien)
```

Die Bahnen der Körper formen die Landschaft, die Läufer weichen ihr aus und zeichnen sie nach, der Kipp-Punkt friert Teile davon ein und verändert dadurch wieder, was die Läufer „spüren“. Keiner der Artists kennt einen anderen, keiner plant das Ergebnis, und doch ist es mehr als die Summe der Teile. Genau das zeigt `python main.py --series`: links nur Gravity, in der Mitte plus Diffusion und Walker, rechts alle fünf.

---

## 4. Häufige Fragen

### Entsteht bei jedem Run ein anderes Bild?

**Nein.** Mit unveränderter `config.py` und gleichen Optionen entsteht jedes Mal exakt dasselbe Bild, Pixel für Pixel. Das Programm benutzt keinerlei Zufallszahlen. Der SHA-256-Wert in `manifest.json` ist ein Fingerabdruck des Ergebnisses: Bei zwei identischen Läufen ist er identisch, und `python main.py --verify` prüft das für dich. Ein **anderes** Bild entsteht erst, wenn du etwas an der DNA änderst: einen Wert in `config.py`, `--size`, `--ticks` oder die Artist-Auswahl. Schon eine winzige Änderung (z. B. eine Masse von `1.01` auf `1.0101`) kann das Bild merklich verändern.

*Hinweis:* Das Programm ist so gebaut, dass es auch auf anderen Computern dasselbe Ergebnis liefern soll. Getestet wurde das aber nur auf einem Rechner. Verschiedene NumPy-Versionen oder Prozessoren könnten im Extremfall abweichen. Die Version steht im Manifest.

### Könnte man theoretisch vorher ausrechnen, welches Bild entsteht?

**Im Prinzip ja, in der Praxis nicht abkürzbar.** Da alles deterministisch ist, ist das Bild durch die Startwerte vollständig festgelegt, es gibt eine eindeutige Antwort. Aber es gibt keine Formel, in die man die Startwerte einsetzt und das Bild abliest. Das Drei-Körper-Problem hat keine allgemeine geschlossene Lösung, und die Wechselwirkung der Artists ist nichtlinear und rückgekoppelt. Der einzige Weg zum Ergebnis ist, alle 2000 Schritte tatsächlich durchzurechnen, und genau das tut das Programm. Man nennt das *Rechenirreduzibilität*. Dazu kommt die Empfindlichkeit chaotischer Systeme: Jede winzige Ungenauigkeit in einer Handrechnung würde sich aufschaukeln und ein anderes Bild liefern. Ein Mensch kann also höchstens *Tendenzen* vorhersagen („dort werden Kristalle wachsen“), nicht das Bild.

### Kann man das Programm mehrmals laufen lassen und alle Runs werden unter `output` gespeichert?

**Nicht automatisch.** Standardmäßig schreibt jeder Lauf in denselben Ordner `output/` und **überschreibt** `final_artwork.png`, `emergence.gif` und `manifest.json` des vorherigen Laufs. Du kannst aber jeden Lauf in einen eigenen Ordner schreiben lassen:

```bash
python main.py --out output/lauf_01
python main.py --out output/lauf_02 --only gravity,walker
```

Wichtig: Weil das Programm deterministisch ist, ergibt derselbe Befehl zweimal ausgeführt zweimal dasselbe Bild. Mehrere Läufe sind nur dann sinnvoll, wenn du zwischen ihnen etwas änderst, etwa Parameter in `config.py` oder die Artist-Auswahl. Das `manifest.json` im jeweiligen Ordner hält dann fest, mit welcher DNA das Bild entstanden ist.
