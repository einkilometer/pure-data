# Pd-Klassen: Ports und Rollen

Referenz der Objektklassen, die in den Patches dieses Korpus vorkommen.
Die Bedeutung der Inlets ist das Wissen, das ein Patch selbst nicht enthält —
im JSON stehen nur Indizes und Kanten.

Umfang: 319 Klassen. Erzeugt aus `pd_class_semantics.py`
(nicht von Hand bearbeiten; bei Änderungen das Skript erneut laufen lassen).

| Klasse | Funktion | Inlets | Outlets |
|---|---|---|---|
| `!=` | Vergleich auf Ungleichheit → 0/1 | 0: Wert (heiß) · 1: Vergleichswert (kalt) | 0: 0 oder 1 |
| `!=~` | Vergleich ungleich → 0/1-Signal | 0: Signal · 1: Schwelle | 0: Signal 0/1 |
| `%` | Modulo (Rest) | 0: Wert (heiß) · 1: Teiler (kalt) | 0: Rest |
| `&` | bitweises UND | 0: Wert A · 1: Wert B | 0: Ergebnis |
| `&&` | logisches UND → 0/1 | 0: Wert A · 1: Wert B | 0: 0 oder 1 |
| `&&~` | logisches UND auf Signalen | 0: Signal A · 1: Signal B | 0: Signal 0/1 |
| `*` | Multiplikation | 0: Wert (heiß) · 1: Faktor (kalt) | 0: Produkt |
| `*~` | Multiplikation von Signalen (z. B. Gain) | 0: Signal · 1: Faktor | 0: Signal |
| `+` | Addition | 0: Wert (heiß) · 1: Summand (kalt) | 0: Summe |
| `+~` | Addition von Signalen | 0: Signal · 1: Summand | 0: Signal |
| `-` | Subtraktion | 0: Wert (heiß) · 1: Subtrahend (kalt) | 0: Differenz |
| `-~` | Subtraktion von Signalen | 0: Signal · 1: Subtrahend | 0: Differenz-Signal |
| `/` | Division | 0: Wert (heiß) · 1: Divisor (kalt) | 0: Quotient |
| `/~` | Division von Signalen | 0: Signal · 1: Divisor | 0: Signal |
| `<` | Vergleich kleiner → 0/1 | 0: Wert (heiß) · 1: Vergleichswert (kalt) | 0: 0 oder 1 |
| `<<` | Bitverschiebung nach links | 0: Wert · 1: Stellen | 0: Ergebnis |
| `<=` | Vergleich kleiner/gleich → 0/1 | 0: Wert (heiß) · 1: Vergleichswert (kalt) | 0: 0 oder 1 |
| `<=~` | Vergleich kleiner/gleich → 0/1-Signal | 0: Signal · 1: Schwelle | 0: Signal 0/1 |
| `<~` | Vergleich kleiner als Signal → 0/1-Signal | 0: Signal · 1: Schwelle | 0: Signal 0/1 |
| `==` | Vergleich auf Gleichheit → 0/1 | 0: Wert (heiß) · 1: Vergleichswert (kalt) | 0: 0 oder 1 |
| `==~` | Vergleich gleich → 0/1-Signal | 0: Signal · 1: Schwelle | 0: Signal 0/1 |
| `>` | Vergleich größer → 0/1 | 0: Wert (heiß) · 1: Vergleichswert (kalt) | 0: 0 oder 1 |
| `>=` | Vergleich größer/gleich → 0/1 | 0: Wert (heiß) · 1: Vergleichswert (kalt) | 0: 0 oder 1 |
| `>=~` | Vergleich größer/gleich → 0/1-Signal | 0: Signal · 1: Schwelle | 0: Signal 0/1 |
| `>>` | Bitverschiebung nach rechts | 0: Wert · 1: Stellen | 0: Ergebnis |
| `>~` | Vergleich größer als Signal → 0/1-Signal | 0: Signal · 1: Schwelle | 0: Signal 0/1 |
| `abs` | Betrag | 0: Wert (heiß) | 0: Betrag |
| `abs~` | Betrag eines Signals | 0: Signal | 0: Signal |
| `adc~` | Audioeingang der Soundkarte | — | 0: Signal (links) · 1: Signal (rechts) |
| `adsr` | Abstraktion: ADSR-Hüllkurve | 0: Gate · 1: Attack · 2: Decay · 3: Sustain · 4: Release | 0: Steuerwert |
| `all_guis` | Abstraktion: Sammlung aller GUI-Objekte | — | — |
| `append` | hängt einen Wert an eine Liste | 0: Wert · 1: Liste | 0: Liste |
| `array` | Datenarray (Tabelle im Graph) | — | — |
| `atan` | Arkustangens | 0: Wert (heiß) | 0: Winkel |
| `atan2` | Arkustangens aus zwei Argumenten | 0: y (heiß) · 1: x (kalt) | 0: Winkel |
| `b` | sendet einen Bang | 0: beliebige Nachricht → Bang | 0: Bang |
| `bag` | Behälter für Zahlen (mehrfach enthaltene Werte) | 0: Wert · 1: Bang | 0: Werte |
| `bang` | sendet einen Bang (Kurzform von b) | 0: beliebige Nachricht → Bang | 0: Bang |
| `bang~` | sendet pro DSP-Block einen Bang | — | 0: Bang |
| `bendin` | empfängt MIDI-Pitchbend | — | 0: Wert · 1: Kanal |
| `bendout` | sendet MIDI-Pitchbend | 0: Wert · 1: Kanal | — |
| `biquad~` | Biquad-Filter mit Rohkoeffizienten | 0: Signal · 1: a1 · 2: a2 · 3: b0 · 4: b1 · 5: b2 | 0: Signal |
| `block~` | setzt Blockgröße und Overlap des Unterpatches | 0: Blockgröße · 1: Overlap · 2: … | — |
| `bng` | Bang-Button (UI-Auslöser) | 0: beliebige Nachricht → Bang | 0: Bang |
| `bob~` | Oszillator/Bandpass nach biquad-Modell | 0: Frequenz · 1: Q | 0: Signal |
| `bonk~` | Schlagzeug-/Onset-Erkennung | 0: Signal | 0: Bang · 1: Merkmale |
| `bp~` | Bandpass-Filter | 0: Signal · 1: Mittenfrequenz · 2: Q | 0: Signal |
| `buttercoef3` | berechnet Butterworth-Koeffizienten dritter Ordnung | 0: Frequenz | 0: Koeffizienten |
| `butterworth3~` | Butterworth-Filter dritter Ordnung | 0: Signal · 1: Frequenz · 2: … | 0: Signal |
| `catch~` | summiert einen lokalen Bus zu einem Signal | — | 0: Signal (Summe) |
| `change` | gibt nur bei geändertem Wert aus | 0: Wert | 0: Wert bei Änderung |
| `choice` | wählt zufällig ein Element aus einer Liste | 0: Bang · 1: Liste | 0: gewähltes Element |
| `clip` | begrenzt Werte auf [min, max] | 0: Wert · 1: untere Grenze · 2: obere Grenze | 0: begrenzter Wert |
| `clip~` | begrenzt ein Signal auf [min, max] | 0: Signal · 1: untere Grenze · 2: obere Grenze | 0: Signal |
| `clone` | mehrere Instanzen eines Unterpatches | 0: je nach Inhalt | 0: je nach Inhalt |
| `cnv` | IEM-GUI-Fläche (Anzeige/Schalter) | 0: Wert | 0: Wert |
| `complex-mod~` | Modulo auf komplexen Signalen (Real-/Imaginärteil) | 0: Signal (re) · 1: Signal (im) · 2: Modul | 0: Signal (re) · 1: Signal (im) |
| `cos` | Cosinus (Bogenmaß) | 0: Wert (heiß) | 0: Cosinus |
| `cos~` | Cosinus-Wavetable-Oszillator | 0: Phasenindex | 0: Signal |
| `cpole~` | komplexer einpoliger Resonator | 0: Signal (Realteil) · 1: Signal (Imaginärteil) · 2: Koeffizient | 0: Signal (Realteil) · 1: Signal (Imaginärteil) |
| `cputime` | misst die CPU-Zeit | 0: Bang | 0: Millisekunden |
| `ctlin` | empfängt MIDI-Controller | — | 0: Wert · 1: Controllernummer · 2: Kanal |
| `ctlout` | sendet MIDI-Controller-Werte | 0: Wert · 1: Controller · 2: Kanal | — |
| `cycle` | Noten-Zyklus: spielt Pitch/Velocity als Schleife | 0: Pitch · 1: Velocity | 0: Pitch · 1: Velocity |
| `czero_rev~` | komplexer Allpass | 0: Signal (Realteil) · 1: Signal (Imaginärteil) · 2: Koeffizient | 0: Signal (Realteil) · 1: Signal (Imaginärteil) |
| `czero~` | komplexer Nullstellen-Filter | 0: Signal (Realteil) · 1: Signal (Imaginärteil) · 2: Koeffizient | 0: Signal (Realteil) · 1: Signal (Imaginärteil) |
| `dac~` | Audioausgabe an die Soundkarte | 0: linkes Signal · 1: rechtes Signal | — |
| `data-array` | Abstraktion: Array in einer Datenstruktur | — | — |
| `dbtopow` | dB → Leistung | 0: dB | 0: Leistung |
| `dbtopow~` | dB → Leistung (Signal) | 0: Signal (dB) | 0: Signal |
| `dbtorms` | rechnet dB in lineare Amplitude um | 0: dB | 0: Amplitude |
| `dbtorms~` | dB → Amplitude (Signal) | 0: Signal (dB) | 0: Signal |
| `declare` | Pfad-/Bibliotheksangabe für den Patch — kein Datenfluss | — | — |
| `defer` | verzögert die Ausführung um Beats (Tempo/Beats als Inlets) | 0: Wert (wird verzögert gesendet) · 1: Tempo in BPM (kalt) · 2: Beats (kalt) | 0: verzögerter Wert |
| `del` | gibt die Eingabe nach X ms einmal aus | 0: Wert · 1: Verzögerung in ms | 0: Wert |
| `delay` | sendet einen Bang nach X ms einmal | 0: Bang · 1: Verzögerung in ms (kalt) | 0: Bang |
| `delread4~` | liest verzögert aus einer Leitung mit variablem Abstand | 0: Verzögerungszeit (Signal) | 0: Signal |
| `delread~` | liest aus einer Verzögerungsleitung (delwrite~) | 0: Verzögerungszeit | 0: Signal |
| `delwrite~` | schreibt in eine Verzögerungsleitung | 0: Signal · 1: Verzögerungszeit (Nachricht) | — |
| `direct` | leitete Pulse nach Knotenregeln weiter (Transitionsnetz) | 0: Puls | 0: weitergeleiteter Puls |
| `div` | ganzzahlige Division | 0: Wert (heiß) · 1: Divisor (kalt) | 0: Quotient |
| `dollarsign` | Beispielobjekt für Dollar-Argumente ($1 …) | 0: Wert | 0: Wert mit $1 |
| `dollarsign2` | Beispielobjekt für geschachtelte Dollar-Argumente | 0: Wert | 0: Wert mit $1 |
| `drawcurve` | Datenstruktur: Kurve zeichnen | — | — |
| `drawnumber` | Datenstruktur: Zahl zeichnen | — | — |
| `drawpolygon` | Datenstruktur: Vieleck zeichnen | — | — |
| `drawsymbol` | Datenstruktur: Symbol zeichnen | — | — |
| `drawtext` | Datenstruktur: Text zeichnen | — | — |
| `drums~` | synthetisches Schlagzeug | 0: Trigger · 1: Level | 0: Signal |
| `dspobj~` | Testobjekt aus dem Extern-Beispiel | 0: Signal | 0: Signal |
| `echo~` | Stereo-Echo mit Rückkopplung | 0: Signal · 1: Verzögerung · 2: Rückkopplung | 0: linkes Signal · 1: rechtes Signal |
| `element` | Datenstruktur: Element einer Liste | 0: Zeiger · 1: Index | 0: Element |
| `env~` | Hüllkurvenfolger: Amplitude des Signals | 0: Signal | 0: Amplitude in dB |
| `euclid` | Euclidean-Rhythmus-Generator | 0: Schritte · 1: Treffer · 2: Reset | 0: Bang bei Treffer |
| `exp` | Exponentialfunktion | 0: Wert (heiß) | 0: e^Wert |
| `expr` | berechnet einen Ausdruck | 0: variabler Eingang 1 · 1: variabler Eingang 2 | 0: Ergebnis |
| `expr~` | Ausdruck auf Audiosignale | 0: Signal 1 · 1: Signal 2 | 0: Signal |
| `exp~` | Exponentialfunktion auf Signalen | 0: Signal | 0: Signal |
| `f` | speichert einen Wert | 0: setzen und ausgeben (heiß) · 1: nur setzen, ohne Ausgabe (kalt) | 0: gespeicherter Wert |
| `fexpr~` | Ausdruck auf Audiosignale mit Filterzuständen | 0: Signal 1 · 1: Signal 2 | 0: Signal |
| `fft~` | schnelle Fourier-Transformation | 0: Signal (re) · 1: Signal (im) | 0: Spektrum (re) · 1: Spektrum (im) |
| `fiddle~` | Tonhöhen- und Amplitudenerkennung | 0: Signal | 0: Pitch · 1: Amplitude |
| `file` | Datei-Objekt (lesen/schreiben im Patch-Ordner) | 0: Dateiname · 1: Befehl | 0: Daten |
| `filledcurve` | Datenstruktur: gefüllte Kurve zeichnen | — | — |
| `filledpolygon` | Datenstruktur: gefülltes Vieleck zeichnen | — | — |
| `filter-graph1` | Abstraktion: Filter mit graphischer Frequenzanzeige | 0: Signal · 1: Frequenz | 0: Signal |
| `filter-graph2` | Abstraktion: Filter mit graphischer Frequenzanzeige (Variante) | 0: Signal · 1: Frequenz | 0: Signal |
| `float` | speichert einen Wert (Langform von f) | 0: setzen und ausgeben (heiß) · 1: nur setzen (kalt) | 0: Wert |
| `floatatom` | Zahlenfeld (Eingabe/Anzeige) | 0: Wert | 0: Wert |
| `fm~` | 2-Operator-FM-Synth | 0: Frequenz · 1: Trigger · 2: Modulationstiefe · 3: Modulationsindex | 0: Signal |
| `framp~` | Hüllkurvenfolger (Rampenverfolgung des Signals) | 0: Signal | 0: Hüllkurve · 1: … |
| `ftom` | Frequenz → MIDI-Note | 0: Frequenz | 0: MIDI-Note |
| `ftom~` | Frequenz → MIDI-Note (Signal) | 0: Signal | 0: Signal |
| `fudiformat` | wandelt Nachrichten in das FUDI-Textformat | 0: Nachricht | 0: Text |
| `fudiparse` | wandelt FUDI-Text in Nachrichten | 0: Text | 0: Nachricht |
| `gadsr` | Abstraktion: grafische ADSR-Hüllkurve | 0: Gate | 0: Steuerwert |
| `gain~` | Stereo-/Mono-Lautstärkeregler (UI) | 0: Signal · 1: Verstärkung 0..1 | 0: Signal |
| `gate` | lässt Bangs zufällig mit Wahrscheinlichkeit p durch | 0: Bang · 1: Wahrscheinlichkeit 0..1 | 0: Bang (mit W. p durchgelassen) |
| `gate~` | lässt Audio zufällig mit Wahrscheinlichkeit p durch | 0: Signal · 1: Wahrscheinlichkeit | 0: Signal |
| `get` | Datenstruktur: Feld eines Elements lesen | 0: Zeiger · 1: Feldname | 0: Wert |
| `getsize` | Datenstruktur: Anzahl der Elemente lesen | 0: Zeiger | 0: Anzahl |
| `gop-abs` | Beispiel: Abstraktion mit graph-on-parent | 0: Wert | 0: Wert |
| `hilbert~` | Hilbert-Transformator (Phasenschieber) | 0: Signal | 0: Signal (re) · 1: Signal (im) |
| `hip~` | Hochpass | 0: Signal · 1: Grenzfrequenz | 0: gefiltertes Signal |
| `hradio` | horizontaler Radio-Button (GUI) | 0: Wert | 0: Wert |
| `hsl` | Horizontaler Schieberegler (UI) | 0: Wert | 0: Wert |
| `i` | Kurzform/Abstraktion (Rolle nicht näher bestimmt) | 0: Wert | 0: Wert |
| `ifft~` | inverse Fourier-Transformation | 0: Spektrum (re) · 1: Spektrum (im) | 0: Signal (re) · 1: Signal (im) |
| `inlet` | Eingang eines Unterpatches | — | 0: an den Patch weitergereicht |
| `inlet~` | Signal-Eingang eines Unterpatches | — | 0: Audiosignal |
| `int` | speichert eine Ganzzahl (wie f, rundet) | 0: setzen und ausgeben (heiß) · 1: nur setzen (kalt) | 0: Ganzzahl |
| `key` | gibt Tastendrücke als Nummer aus | — | 0: Tastennummer |
| `keyname` | gibt Tastendrücke als Namen aus | — | 0: Tastenname |
| `keyup` | gibt das Loslassen einer Taste aus | — | 0: Tastennummer |
| `line` | Rampe auf einen Zielwert im Steuerfluss | 0: Zielwert · 1: Dauer in ms · 2: Startwert | 0: Zwischenwerte |
| `line~` | Audio-Rampe auf einen Zielwert | 0: Zielwert · 1: Dauer in ms | 0: Rampensignal |
| `list` | prüft, ob die Eingabe eine Liste ist | 0: beliebige Nachricht | 0: Liste · 1: sonstiger Wert |
| `listbox` | Listenfeld (Eingabe/Anzeige) | 0: Liste | 0: Liste |
| `loadbang` | sendet beim Laden des Patches einen Bang | — | 0: Bang |
| `log` | natürlicher Logarithmus | 0: Wert (heiß) | 0: Logarithmus |
| `log~` | Logarithmus auf Signalen | 0: Signal | 0: Signal |
| `loop~` | phasenstarre Schleife zur Periodendauer-Erkennung | 0: Signal · 1: Frequenz | 0: Phase · 1: Frequenz |
| `lop~` | Tiefpass | 0: Signal · 1: Grenzfrequenz | 0: gefiltertes Signal |
| `lrshift~` | Bitverschiebung auf Signalen | 0: Signal · 1: Stellen | 0: Signal |
| `makefilename` | erzeugt aus Format und Zahl einen Dateinamen | 0: Zahl | 0: Symbol |
| `makenote` | erzeugt aus Note+Dauer Note-On und später Note-Off | 0: Note (heiß) · 1: Velocity · 2: Dauer in ms | 0: Note-On/Off · 1: Velocity |
| `map` | bildet einen Eingangsbereich auf einen Ausgangsbereich ab | 0: Wert · 1: Eingang min · 2: Eingang max · 3: Ausgang min · 4: Ausgang max | 0: abgebildeter Wert |
| `max` | größerer der beiden Werte | 0: Wert (heiß) · 1: Vergleichswert (kalt) | 0: Maximum |
| `max~` | größerer zweier Signalwerte | 0: Signal · 1: Signal | 0: Signal |
| `metro` | sendet regelmäßig Bangs | 0: Start/Stopp (ungleich 0 startet) · 1: Intervall in ms (kalt) | 0: Bang |
| `midi` | MIDI-Eingang des Toolkits (Pitch/Velocity) | 0: je nach Konfiguration | 0: Note · 1: Velocity |
| `midiin` | empfängt rohe MIDI-Bytes | — | 0: Byte |
| `midiout` | sendet rohe MIDI-Bytes | 0: Byte | — |
| `midirealtimein` | empfängt MIDI-Realtime-Meldungen | — | 0: Byte |
| `min` | kleinerer der beiden Werte | 0: Wert (heiß) · 1: Vergleichswert (kalt) | 0: Minimum |
| `min~` | kleinerer zweier Signalwerte | 0: Signal · 1: Signal | 0: Signal |
| `mod` | Modulo (Rest) | 0: Wert (heiß) · 1: Teiler (kalt) | 0: Rest |
| `modrand` | gibt bei Modulo 0 einen Bang auf einen zufälligen Outlet | 0: Zählerwert | 0: Bang (zufälliger Outlet) |
| `moses` | teilt Zahlenstrom an einer Schwelle | 0: Wert · 1: Schwelle (kalt) | 0: < Schwelle · 1: >= Schwelle |
| `msg` | Message-Box: sendet ihren Text als Nachricht bei Bang | 0: Bang löst Ausgabe aus | 0: Nachricht |
| `mtof` | MIDI-Note → Frequenz in Hz | 0: MIDI-Note | 0: Frequenz |
| `mtof~` | MIDI-Note → Frequenz als Signal | 0: MIDI-Note (Signal) | 0: Signal (Hz) |
| `namecanvas` | gibt der Canvas einen Namen für Nachrichten | 0: Symbol | — |
| `nbx` | Zahlenfeld (IEM-GUI) | 0: Wert | 0: Wert |
| `netreceive` | empfängt Nachrichten aus dem Netzwerk | — | 0: Nachricht |
| `netsend` | sendet Nachrichten über das Netzwerk | 0: Nachricht | — |
| `noise~` | weißes Rauschen | 0: Seed (Nachricht) | 0: Signal |
| `notein` | empfängt MIDI-Noten | — | 0: Note · 1: Velocity · 2: Kanal |
| `noteout` | sendet MIDI-Noten | 0: Note · 1: Velocity · 2: Kanal | — |
| `numset` | Abstraktion: Zahlenwert setzen (Synth-Hilfsobjekt) | 0: Wert | 0: Wert |
| `obj1` | Testobjekt aus dem Extern-Beispiel (1) | 0: Wert | 0: Wert |
| `obj2` | Testobjekt aus dem Extern-Beispiel (2) | 0: Wert | 0: Wert |
| `obj3` | Testobjekt aus dem Extern-Beispiel (3) | 0: Wert | 0: Wert |
| `obj4` | Testobjekt aus dem Extern-Beispiel (4) | 0: Wert | 0: Wert |
| `obj5` | Testobjekt aus dem Extern-Beispiel (5) | 0: Wert | 0: Wert |
| `openpanel` | Dateiauswahldialog | 0: Bang | 0: Dateiname |
| `oscformat` | wandelt Nachrichten in OSC-Pakete | 0: Nachricht | 0: OSC-Bytes |
| `oscparse` | wandelt OSC-Pakete in Nachrichten | 0: OSC-Bytes | 0: Nachricht |
| `osc~` | Sinusoszillator | 0: Frequenz | 0: Signal |
| `outlet` | Ausgang eines Unterpatches | 0: Wert | — |
| `outlet~` | Signal-Ausgang eines Unterpatches | 0: Audiosignal | — |
| `output~` | Abstraktion: Audioausgang mit Lautstärkeregler und Pegelanzeige | 0: Signal · 1: Verstärkung | — |
| `out~` | Audioausgang des Toolkits (Argument = Volume, intern auf dac~) | 0: Audiosignal · 1: Volume | — |
| `pack` | bündelt Werte zu einer Liste | 0: Wert 1 (heiß, löst Ausgabe aus) · 1: Wert 2 (kalt) · 2: Wert 3 (kalt) | 0: Liste |
| `panner~` | verteilt ein Signal auf links/rechts | 0: Signal · 1: Position 0..1 | 0: links · 1: rechts |
| `pd-messages` | Beispiel: Nachrichten an Pd selbst | 0: Bang | 0: Pd-Befehl |
| `pdcontrol` | steuert Pd selbst (Pfade, Verzeichnisse) | 0: Befehl | 0: Pfad/Antwort |
| `pd~` | startet einen Pd-Subprozess (getrennte DSP-Kette) | 0: Signal · 1: Nachricht | 0: Signal |
| `periodic` | periodische Wellenform um eine Mitte | 0: Bereich · 1: Mitte | 0: Wert |
| `pgmin` | empfängt MIDI-Programmwechsel | — | 0: Programm · 1: Kanal |
| `pgmout` | sendet MIDI-Programmwechsel | 0: Programm · 1: Kanal | — |
| `phasor~` | Sägezahn 0..1 als Phasenrampe | 0: Frequenz | 0: Signal 0..1 |
| `pipe` | hält Werte eine Zeit lang zurück und gibt sie dann aus | 0: Wert (heiß) · 1: Verzögerung in ms | 0: verzögerter Wert |
| `pique` | spektrale Spitzenanalyse (Peak-Erkennung) | 0: Spektrum | 0: Peaks |
| `plot` | Datenstruktur: Feld als Kurve zeichnen | — | — |
| `pointer` | Zeiger auf ein Datenstruktur-Element | 0: Zeiger | 0: Zeiger |
| `poly` | verteilt Noten auf Stimmen (MIDI-Polyfonie) | 0: Note · 1: Velocity | 0: Stimme · 1: Note · 2: Velocity |
| `polyfm~` | 4-stimmiger polyphoner FM-Synth | 0: Pitch (Inlet 1) · 1: Velocity · 2: Trigger | 0: Signal |
| `polysample~` | 4-stimmige Sample-Wiedergabe | 0: Pitch/Note · 1: Trigger | 0: Signal |
| `polysynth~` | 4-stimmiger polyphoner Synth | 0: Pitch (Inlet 1) · 1: Velocity · 2: Trigger | 0: Signal |
| `polytouchin` | empfängt polyphonen Aftertouch | — | 0: Note · 1: Wert · 2: Kanal |
| `polytouchout` | sendet polyphonen Aftertouch | 0: Note · 1: Wert · 2: Kanal | — |
| `pow` | Potenz | 0: Basis (heiß) · 1: Exponent (kalt) | 0: Ergebnis |
| `powtodb` | Leistung → dB | 0: Leistung | 0: dB |
| `powtodb~` | Leistung → dB (Signal) | 0: Signal | 0: Signal (dB) |
| `pow~` | Potenz auf Signale | 0: Signal · 1: Exponent | 0: Signal |
| `preset` | speichert und ruft Wertegruppen (Presets) ab | 0: Bang (speichern) · 1: Index | 0: Werte |
| `print` | gibt Nachrichten im Pd-Konsolenfenster aus | 0: beliebige Nachricht | — |
| `print~` | gibt Signalwerte im Konsolenfenster aus (Debug) | 0: Signal · 1: Bang | — |
| `q8_rsqrt~` | schnelle Festkomma-Näherung des Kehrwerts der Wurzel | 0: Signal | 0: Signal |
| `q8_sqrt~` | schnelle Festkomma-Näherung der Quadratwurzel | 0: Signal | 0: Signal |
| `qlist` | Ablaufsteuerung: spielt zeitgesteuerte Nachrichtenlisten ab | 0: Bang/Tempo · 1: Liste | 0: Nachricht · 1: Bang |
| `quant` | quantisiert Pitches auf eine Tonklassenliste | 0: Pitch · 1: Tonklassenliste | 0: quantisierter Pitch |
| `r` | Empfänger eines globalen Namens | — | 0: empfangene Nachricht |
| `ramp` | Rampenregler: fährt in einer Dauer auf einen neuen Wert | 0: Zielwert · 1: Dauer in ms | 0: Rampenwert |
| `rand` | Zufallswert (linear oder normalverteilt) | 0: Bang · 1: Bereich | 0: Zufallswert |
| `randchord` | erzeugt einen Akkord mit zufälligen Pitches | 0: Bang | 0: Akkord |
| `random` | Zufallszahl 0..N-1 | 0: Bang (heiß) · 1: Bereich N (kalt) | 0: Ganzzahl |
| `randseq` | erzeugt eine Zufallsfolge von Zahlen | 0: Bang | 0: Liste |
| `readsf~` | streamt eine Audiodatei von der Festplatte | 0: open/start (Nachricht) | 0: Signal (links) · 1: Signal (rechts) |
| `realtime` | gibt die reale Uhrzeit aus | 0: Bang | 0: Zeit |
| `receive` | Empfänger eines globalen Namens (Langform von r) | — | 0: Nachricht |
| `receive~` | Signal-Empfänger über globalen Namen | — | 0: Signal |
| `restore` | Unterpatch/Graph (Box, deren Inhalt separat liegt) | 0: je nach Inhalt | 0: je nach Inhalt |
| `rev1~` | einfacher Hall | 0: Signal · 1: Raumgröße · 2: Dämpfung | 0: Signal |
| `rev2~` | Hall mit zwei Rückkopplungen | 0: Signal · 1: Raumgröße · 2: Dämpfung | 0: Signal |
| `rev3~` | Hall (Reverb) | 0: Signal · 1: Raumgröße · 2: Dämpfung | 0: linkes Signal · 1: rechtes Signal |
| `rfft~` | Fourier-Transformation eines reellen Signals | 0: Signal | 0: Spektrum (re) · 1: Spektrum (im) |
| `rifft~` | inverse Transformation eines reellen Spektrums | 0: Spektrum (re) · 1: Spektrum (im) | 0: Signal |
| `rmstodb` | Amplitude → dB | 0: Amplitude | 0: dB |
| `rmstodb~` | Amplitude → dB (Signal) | 0: Signal | 0: Signal (dB) |
| `route` | verteilt Listen nach erstem Element auf Outlets | 0: Liste | 0: Treffer je Argument · 1: kein Treffer |
| `rpole~` | einpoliger Resonator | 0: Signal · 1: Koeffizient | 0: Signal |
| `rsqrt~` | Kehrwert der Quadratwurzel auf Signalen | 0: Signal | 0: Signal |
| `rzero_rev~` | einpoliger Allpass (umgekehrt) | 0: Signal · 1: Koeffizient | 0: Signal |
| `rzero~` | einpoliger Nullstellenfilter | 0: Signal · 1: Koeffizient | 0: Signal |
| `r~` | Signal-Empfänger über globalen Namen | — | 0: Signal |
| `s` | Sender an globalen Namen | 0: Nachricht | — |
| `samphold~` | Sample-and-Hold: hält den Signalwert bis zum nächsten Trigger | 0: Signal · 1: Trigger-Signal | 0: gehaltenes Signal |
| `samplerate~` | gibt die Samplerate als Signal aus | — | 0: Signal (Samplerate) |
| `sample~` | lädt und spielt ein Mono-/Stereo-Sample (1 oder 60 = normale Geschwindigkeit) | 0: Start · 1: Geschwindigkeit | 0: Signal |
| `savepanel` | Dialog zum Speichern unter einem Dateinamen | 0: Bang | 0: Dateiname |
| `savestate` | speichert und lädt einen Zustand (Liste) beim Laden/Speichern | 0: Bang (speichern) · 1: Liste (laden) | 0: gespeicherte Liste |
| `savestate-ex1` | Beispiel: Zustand speichern und laden (1) | 0: Bang | 0: Werte |
| `savestate-ex2` | Beispiel: Zustand speichern und laden (2) | 0: Bang | 0: Werte |
| `savestate-ex3` | Beispiel: Zustand speichern und laden (3) | 0: Bang | 0: Werte |
| `scalar` | erzeugt ein Element einer Datenstruktur | 0: Struktur-Name · 1: Werte | 0: Zeiger |
| `sel` | vergleicht die Eingabe, feuert den passenden Outlet | 0: Wert | 0: Treffer je Argument · 1: kein Treffer |
| `select` | vergleicht Zahlen oder Symbole, feuert passenden Outlet | 0: Wert oder Symbol | 0: Treffer je Argument · 1: kein Treffer |
| `send` | Sender an globalen Namen (Langform von s) | 0: Nachricht | — |
| `sendnumber` | Abstraktion: sendet Zahlen an einen Empfänger | 0: Wert | — |
| `send~` | Signal-Sender über globalen Namen | 0: Signal | — |
| `set` | Datenstruktur: Feld eines Elements setzen | 0: Zeiger · 1: Feldname · 2: Wert | 0: Zeiger |
| `set-dsp-tgl` | Abstraktion: Schalter, der DSP ein- und ausschaltet | 0: 0/1 | 0: 0/1 |
| `setsize` | Datenstruktur: Anzahl der Elemente setzen | 0: Zeiger · 1: Anzahl | — |
| `siginfo~` | gibt Informationen über das Eingangssignal aus | 0: Signal | — |
| `sigmund~` | spektrale Analyse: Tonhöhe und Teiltöne | 0: Signal | 0: Pitch · 1: Teiltöne |
| `sig~` | wandelt eine Zahl in ein Audiosignal | 0: Zahl | 0: Signal |
| `sin` | Sinus (Bogenmaß) | 0: Wert (heiß) | 0: Sinus |
| `slop~` | Slew-Limiter / einpoliger Filter mit Begrenzung | 0: Signal | 0: Signal |
| `snake~` | Hilfsobjekt für Matrixoperationen (FFT-Beispiele) | 0: Signal | 0: Signal |
| `snapshot~` | wandelt ein Signal auf Anforderung in eine Zahl | 0: Signal · 1: Bang | 0: Wert |
| `soundfiler` | lädt/speichert Audio-Dateien in ein Array | 0: Dateiname (read) · 1: Array-Name · 2: max. Länge · 3: … | 0: Anzahl Samples |
| `spigot` | Tor: lässt Nachrichten durch oder blockiert | 0: Nachricht · 1: 0 = blockiert, ungleich 0 = durch (kalt) | 0: durchgelassene Nachricht |
| `sqrt` | Quadratwurzel | 0: Wert (heiß) | 0: Wurzel |
| `sqrt~` | Quadratwurzel auf Signalen | 0: Signal | 0: Signal |
| `stdout` | gibt Nachrichten auf der Standardausgabe aus | 0: beliebige Nachricht | — |
| `stripnote` | unterdrückt Note-Off (Velocity 0) | 0: Note · 1: Velocity | 0: Note (nur bei Velocity > 0) · 1: Velocity |
| `struct` | definiert eine Datenstruktur-Vorlage | — | — |
| `swap` | tauscht die beiden Eingänge | 0: Wert A · 1: Wert B | 0: B · 1: A |
| `symbol` | Symbol-Box | 0: Symbol | 0: Symbol |
| `symbolatom` | Symbolfeld (Eingabe/Anzeige) | 0: Symbol | 0: Symbol |
| `synth~` | monophoner subtraktiver Synth (Cutoff, Attack, Release, Glide) | 0: Frequenz · 1: Trigger · 2: Velocity | 0: Signal |
| `sysexin` | empfängt MIDI-System-Exclusive-Daten | — | 0: Byte |
| `s~` | Signal-Sender (Kurzform von send~) | 0: Signal | — |
| `t` | verteilt die Eingabe auf mehrere Outlets | 0: Wert | 0: Kopie 1 (rechts zuerst gefeuert) · 1: Kopie 2 · 2: Kopie 3 |
| `table` | legt ein Array (Tabelle) an | 0: Größe | — |
| `tabosc4~` | Tabellen-Oszillator mit 4-Punkt-Interpolation | 0: Frequenz · 1: Tabellenname | 0: Signal |
| `tabplay~` | spielt eine Tabelle ab | 0: Tabellenname · 1: Start | 0: Signal |
| `tabread` | liest einen Wert aus einer Tabelle (Steuerfluss) | 0: Index | 0: Wert |
| `tabread4` | liest einen Wert mit 4-Punkt-Interpolation (Steuerfluss) | 0: Index | 0: Wert |
| `tabread4~` | interpolierendes Auslesen einer Tabelle | 0: Index (Signal) · 1: Array-Name (Nachricht) | 0: Signal |
| `tabread~` | liest eine Tabelle mit Signal-Index | 0: Index (Signal) · 1: Tabellenname | 0: Signal |
| `tabreceive~` | liest eine Tabelle blockweise als Signal | — | 0: Signal |
| `tabsend~` | schreibt ein Signal fortlaufend in eine Tabelle | 0: Signal · 1: Tabellenname | — |
| `tabwrite` | schreibt einen Wert in eine Tabelle (Steuerfluss) | 0: Index · 1: Wert | — |
| `tabwrite~` | schreibt ein Signal in eine Tabelle | 0: Start-Bang · 1: Signal · 2: Array-Name | — |
| `tan` | Tangens (Bogenmaß) | 0: Wert (heiß) | 0: Tangens |
| `template` | Vorlage für Datenstruktur-Elemente | — | — |
| `tempo` | Taktgeber: gibt einen gleichmäßigen Bang-Strom aus (BPM, Taktart) | 0: Start/Stopp · 1: BPM (kalt) · 2: Taktart (kalt) | 0: Bang (Beat) · 1: Beat-Zähler · 2: ms pro Beat · 3: Bang bei Start |
| `text` | Kommentar im Patch — kein Datenfluss | — | — |
| `textfile` | liest und schreibt Textdateien zeilenweise | 0: Dateiname · 1: Befehl | 0: Zeile |
| `tgl` | Toggle-Schalter (UI, 0/1) | 0: 0/1 | 0: 0/1 |
| `threshold~` | meldet das Über-/Unterschreiten einer Schwelle | 0: Signal · 1: Schwelle · 2: Hysterese | 0: Bang (über) · 1: Bang (unter) |
| `throw~` | addiert ein Signal auf einen lokalen Bus | 0: Signal | — |
| `timer` | misst die logische Zeit zwischen zwei Bangs | 0: Bang (Start) · 1: Bang (Stopp) | 0: Millisekunden |
| `touchin` | empfängt MIDI-Aftertouch | — | 0: Wert · 1: Kanal |
| `touchout` | sendet MIDI-Aftertouch | 0: Wert · 1: Kanal | — |
| `trace` | verfolgt Nachrichten und meldet sie im Konsolenfenster | 0: beliebige Nachricht | 0: durchgereichte Nachricht |
| `trans` | transponiert einen Wert oder eine Liste um N Halbtöne | 0: Wert/Liste · 1: Transposition in Halbtönen | 0: transponierter Wert |
| `trigger` | verteilt die Eingabe auf mehrere Outlets (rechts zuerst) | 0: Wert | 0: Kopie 1 · 1: Kopie 2 · 2: Kopie 3 |
| `unpack` | vereinzelt eine Liste auf mehrere Outlets | 0: Liste | 0: Element 1 · 1: Element 2 · 2: Element 3 |
| `until` | wiederholt einen Bang N-mal | 0: Anzahl · 1: Start-Bang | 0: Bang je Durchlauf |
| `v` | Objekt der Pd-Referenz (Kurzform, Rolle nicht näher bestimmt) | 0: Wert | 0: Wert |
| `value` | globaler Wertespeicher | 0: Wert | 0: Wert |
| `vcf~` | Bandpass mit Signalsteuerung | 0: Signal · 1: Frequenz · 2: Q | 0: Bandpass-Signal |
| `vd~` | liest aus einer Verzögerungsleitung mit variablem Abstand | 0: Verzögerungszeit (Signal) | 0: Signal |
| `vline~` | präzise Audio-Rampe mit Zeitplan | 0: Zielwert, Dauer, Verzögerung als Liste | 0: Rampensignal |
| `vpointer` | GUI: Zeiger auf ein Datenstruktur-Element | 0: Zeiger | 0: Zeiger |
| `vradio` | vertikaler Radio-Button (GUI) | 0: Wert | 0: Wert |
| `vsl` | Abstraktion: vertikaler Schieberegler (GUI) | 0: Wert | 0: Wert |
| `vsnapshot~` | Abstraktion: Momentaufnahme eines Signals als Zahl | 0: Signal · 1: Bang | 0: Wert |
| `vu` | VU-Meter (GUI-Anzeige) | 0: Pegel | — |
| `wrap` | Wrap einer Zahl in einen Bereich | 0: Wert · 1: Bereich | 0: Wert |
| `wrap~` | Wrap eines Signals auf 0..1 | 0: Signal | 0: Signal |
| `writesf~` | schreibt ein Signal in eine Audiodatei | 0: Signal (links) · 1: Signal (rechts) | — |
| `|` | bitweises ODER | 0: Wert A · 1: Wert B | 0: Ergebnis |
| `||` | logisches ODER → 0/1 | 0: Wert A · 1: Wert B | 0: 0 oder 1 |
| `||~` | logisches ODER auf Signalen | 0: Signal A · 1: Signal B | 0: Signal 0/1 |
