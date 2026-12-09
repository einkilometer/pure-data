#!/usr/bin/env python3
"""
pd_class_semantics.py — Rollen- und Port-Semantik für Pd-Objektklassen.

Zweck: Ein Patch als JSON enthält nur Indizes und Kanten. Was ein Inlet
bedeutet (heiß/kalt, Tempo, Dauer …) steht in der Klasse, nicht im Patch.
Diese Tabelle liefert das Wissen, damit ein Sprachmodell die Kette lesen kann,
statt sie aus Indexzahlen zu rekonstruieren.

Format:  KLASSEN[name] = {
             "desc":  Kurzbeschreibung der Funktion,
             "in":    [Bedeutung von Inlet 0, 1, …]   (leer = keine Inlets),
             "out":   [Bedeutung von Outlet 0, 1, …],
             "src":   "help" (aus Help-Patch abgeleitet) oder "kuratiert",
         }

Abdeckung: alle 109 Klassen, die im Live-Coding-Toolkit vorkommen.
"""

KLASSEN = {
    # ---- UI / Darstellung -------------------------------------------------
    "floatatom":   {"desc": "Zahlenfeld (Eingabe/Anzeige)", "in": ["Wert"], "out": ["Wert"], "src": "kuratiert"},
    "symbolatom":  {"desc": "Symbolfeld (Eingabe/Anzeige)", "in": ["Symbol"], "out": ["Symbol"], "src": "kuratiert"},
    "listbox":     {"desc": "Listenfeld (Eingabe/Anzeige)", "in": ["Liste"], "out": ["Liste"], "src": "kuratiert"},
    "bng":         {"desc": "Bang-Button (UI-Auslöser)", "in": ["beliebige Nachricht → Bang"], "out": ["Bang"], "src": "help"},
    "tgl":         {"desc": "Toggle-Schalter (UI, 0/1)", "in": ["0/1"], "out": ["0/1"], "src": "kuratiert"},
    "hsl":         {"desc": "Horizontaler Schieberegler (UI)", "in": ["Wert"], "out": ["Wert"], "src": "kuratiert"},
    "text":        {"desc": "Kommentar im Patch — kein Datenfluss", "in": [], "out": [], "src": "help"},
    "msg":         {"desc": "Message-Box: sendet ihren Text als Nachricht bei Bang", "in": ["Bang löst Ausgabe aus"], "out": ["Nachricht"], "src": "kuratiert"},

    # ---- Struktur / Unterpatches -----------------------------------------
    "inlet":       {"desc": "Eingang eines Unterpatches", "in": [], "out": ["an den Patch weitergereicht"], "src": "kuratiert"},
    "inlet~":      {"desc": "Signal-Eingang eines Unterpatches", "in": [], "out": ["Audiosignal"], "src": "kuratiert"},
    "outlet":      {"desc": "Ausgang eines Unterpatches", "in": ["Wert"], "out": [], "src": "kuratiert"},
    "outlet~":     {"desc": "Signal-Ausgang eines Unterpatches", "in": ["Audiosignal"], "out": [], "src": "kuratiert"},
    "restore":     {"desc": "Unterpatch/Graph (Box, deren Inhalt separat liegt)", "in": ["je nach Inhalt"], "out": ["je nach Inhalt"], "src": "kuratiert"},
    "array":       {"desc": "Datenarray (Tabelle im Graph)", "in": [], "out": [], "src": "kuratiert"},
    "clone":       {"desc": "mehrere Instanzen eines Unterpatches", "in": ["je nach Inhalt"], "out": ["je nach Inhalt"], "src": "help"},

    # ---- globaler Nachrichtenbus -----------------------------------------
    "s":           {"desc": "Sender an globalen Namen", "in": ["Nachricht"], "out": [], "src": "kuratiert"},
    "r":           {"desc": "Empfänger eines globalen Namens", "in": [], "out": ["empfangene Nachricht"], "src": "kuratiert"},
    "loadbang":    {"desc": "sendet beim Laden des Patches einen Bang", "in": [], "out": ["Bang"], "src": "help"},

    # ---- Steuerfluss ------------------------------------------------------
    "f":           {"desc": "speichert einen Wert", "in": ["setzen und ausgeben (heiß)", "nur setzen, ohne Ausgabe (kalt)"], "out": ["gespeicherter Wert"], "src": "kuratiert"},
    "int":         {"desc": "speichert eine Ganzzahl (wie f, rundet)", "in": ["setzen und ausgeben (heiß)", "nur setzen (kalt)"], "out": ["Ganzzahl"], "src": "help"},
    "t":           {"desc": "verteilt die Eingabe auf mehrere Outlets", "in": ["Wert"], "out": ["Kopie 1 (rechts zuerst gefeuert)", "Kopie 2", "Kopie 3"], "src": "kuratiert"},
    "sel":         {"desc": "vergleicht die Eingabe, feuert den passenden Outlet", "in": ["Wert"], "out": ["Treffer je Argument", "kein Treffer"], "src": "kuratiert"},
    "select":      {"desc": "vergleicht Zahlen oder Symbole, feuert passenden Outlet", "in": ["Wert oder Symbol"], "out": ["Treffer je Argument", "kein Treffer"], "src": "help"},
    "route":       {"desc": "verteilt Listen nach erstem Element auf Outlets", "in": ["Liste"], "out": ["Treffer je Argument", "kein Treffer"], "src": "kuratiert"},
    "spigot":      {"desc": "Tor: lässt Nachrichten durch oder blockiert", "in": ["Nachricht", "0 = blockiert, ungleich 0 = durch (kalt)"], "out": ["durchgelassene Nachricht"], "src": "help"},
    "moses":       {"desc": "teilt Zahlenstrom an einer Schwelle", "in": ["Wert", "Schwelle (kalt)"], "out": ["< Schwelle", ">= Schwelle"], "src": "help"},
    "pack":        {"desc": "bündelt Werte zu einer Liste", "in": ["Wert 1 (heiß, löst Ausgabe aus)", "Wert 2 (kalt)", "Wert 3 (kalt)"], "out": ["Liste"], "src": "kuratiert"},
    "unpack":      {"desc": "vereinzelt eine Liste auf mehrere Outlets", "in": ["Liste"], "out": ["Element 1", "Element 2", "Element 3"], "src": "help"},
    "list":        {"desc": "prüft, ob die Eingabe eine Liste ist", "in": ["beliebige Nachricht"], "out": ["Liste", "sonstiger Wert"], "src": "help"},
    "change":      {"desc": "gibt nur bei geändertem Wert aus", "in": ["Wert"], "out": ["Wert bei Änderung"], "src": "help"},
    "until":       {"desc": "wiederholt einen Bang N-mal", "in": ["Anzahl", "Start-Bang"], "out": ["Bang je Durchlauf"], "src": "help"},
    "stripnote":   {"desc": "unterdrückt Note-Off (Velocity 0)", "in": ["Note", "Velocity"], "out": ["Note (nur bei Velocity > 0)", "Velocity"], "src": "help"},
    "makenote":    {"desc": "erzeugt aus Note+Dauer Note-On und später Note-Off", "in": ["Note (heiß)", "Velocity", "Dauer in ms"], "out": ["Note-On/Off", "Velocity"], "src": "help"},
    "poly":        {"desc": "verteilt Noten auf Stimmen (MIDI-Polyfonie)", "in": ["Note", "Velocity"], "out": ["Stimme", "Note", "Velocity"], "src": "help"},
    "pipe":        {"desc": "hält Werte eine Zeit lang zurück und gibt sie dann aus", "in": ["Wert (heiß)", "Verzögerung in ms"], "out": ["verzögerter Wert"], "src": "help"},
    "timer":       {"desc": "misst die logische Zeit zwischen zwei Bangs", "in": ["Bang (Start)", "Bang (Stopp)"], "out": ["Millisekunden"], "src": "help"},
    "line":        {"desc": "Rampe auf einen Zielwert im Steuerfluss", "in": ["Zielwert", "Dauer in ms", "Startwert"], "out": ["Zwischenwerte"], "src": "help"},
    "delay":       {"desc": "sendet einen Bang nach X ms einmal", "in": ["Bang", "Verzögerung in ms (kalt)"], "out": ["Bang"], "src": "help"},
    "metro":       {"desc": "sendet regelmäßig Bangs", "in": ["Start/Stopp (ungleich 0 startet)", "Intervall in ms (kalt)"], "out": ["Bang"], "src": "help"},
    "defer":       {"desc": "verzögert die Ausführung um Beats (Tempo/Beats als Inlets)", "in": ["Wert (wird verzögert gesendet)", "Tempo in BPM (kalt)", "Beats (kalt)"], "out": ["verzögerter Wert"], "src": "help"},
    "random":      {"desc": "Zufallszahl 0..N-1", "in": ["Bang (heiß)", "Bereich N (kalt)"], "out": ["Ganzzahl"], "src": "help"},
    "expr":        {"desc": "berechnet einen Ausdruck", "in": ["variabler Eingang 1", "variabler Eingang 2"], "out": ["Ergebnis"], "src": "help"},
    "print":       {"desc": "gibt Nachrichten im Pd-Konsolenfenster aus", "in": ["beliebige Nachricht"], "out": [], "src": "help"},
    "gate":        {"desc": "lässt Bangs zufällig mit Wahrscheinlichkeit p durch", "in": ["Bang", "Wahrscheinlichkeit 0..1"], "out": ["Bang (mit W. p durchgelassen)"], "src": "help"},

    # ---- Rechnen (Steuer) -------------------------------------------------
    "+":           {"desc": "Addition", "in": ["Wert (heiß)", "Summand (kalt)"], "out": ["Summe"], "src": "kuratiert"},
    "-":           {"desc": "Subtraktion", "in": ["Wert (heiß)", "Subtrahend (kalt)"], "out": ["Differenz"], "src": "kuratiert"},
    "*":           {"desc": "Multiplikation", "in": ["Wert (heiß)", "Faktor (kalt)"], "out": ["Produkt"], "src": "kuratiert"},
    "/":           {"desc": "Division", "in": ["Wert (heiß)", "Divisor (kalt)"], "out": ["Quotient"], "src": "kuratiert"},
    "%":           {"desc": "Modulo (Rest)", "in": ["Wert (heiß)", "Teiler (kalt)"], "out": ["Rest"], "src": "kuratiert"},
    "mod":         {"desc": "Modulo (Rest)", "in": ["Wert (heiß)", "Teiler (kalt)"], "out": ["Rest"], "src": "kuratiert"},
    "max":         {"desc": "größerer der beiden Werte", "in": ["Wert (heiß)", "Vergleichswert (kalt)"], "out": ["Maximum"], "src": "kuratiert"},
    "min":         {"desc": "kleinerer der beiden Werte", "in": ["Wert (heiß)", "Vergleichswert (kalt)"], "out": ["Minimum"], "src": "kuratiert"},
    "pow":         {"desc": "Potenz", "in": ["Basis (heiß)", "Exponent (kalt)"], "out": ["Ergebnis"], "src": "kuratiert"},
    "==":          {"desc": "Vergleich auf Gleichheit → 0/1", "in": ["Wert (heiß)", "Vergleichswert (kalt)"], "out": ["0 oder 1"], "src": "kuratiert"},
    "!=":          {"desc": "Vergleich auf Ungleichheit → 0/1", "in": ["Wert (heiß)", "Vergleichswert (kalt)"], "out": ["0 oder 1"], "src": "kuratiert"},
    "<":           {"desc": "Vergleich kleiner → 0/1", "in": ["Wert (heiß)", "Vergleichswert (kalt)"], "out": ["0 oder 1"], "src": "kuratiert"},
    "clip":        {"desc": "begrenzt Werte auf [min, max]", "in": ["Wert", "untere Grenze", "obere Grenze"], "out": ["begrenzter Wert"], "src": "help"},
    "mtof":        {"desc": "MIDI-Note → Frequenz in Hz", "in": ["MIDI-Note"], "out": ["Frequenz"], "src": "kuratiert"},
    "trans":       {"desc": "transponiert einen Wert oder eine Liste um N Halbtöne", "in": ["Wert/Liste", "Transposition in Halbtönen"], "out": ["transponierter Wert"], "src": "help"},

    # ---- Audio (Signal) ---------------------------------------------------
    "osc~":        {"desc": "Sinusoszillator", "in": ["Frequenz"], "out": ["Signal"], "src": "help"},
    "cos~":        {"desc": "Cosinus-Wavetable-Oszillator", "in": ["Phasenindex"], "out": ["Signal"], "src": "help"},
    "phasor~":     {"desc": "Sägezahn 0..1 als Phasenrampe", "in": ["Frequenz"], "out": ["Signal 0..1"], "src": "help"},
    "noise~":      {"desc": "weißes Rauschen", "in": ["Seed (Nachricht)"], "out": ["Signal"], "src": "help"},
    "lop~":        {"desc": "Tiefpass", "in": ["Signal", "Grenzfrequenz"], "out": ["gefiltertes Signal"], "src": "help"},
    "hip~":        {"desc": "Hochpass", "in": ["Signal", "Grenzfrequenz"], "out": ["gefiltertes Signal"], "src": "help"},
    "vcf~":        {"desc": "Bandpass mit Signalsteuerung", "in": ["Signal", "Frequenz", "Q"], "out": ["Bandpass-Signal"], "src": "help"},
    "line~":       {"desc": "Audio-Rampe auf einen Zielwert", "in": ["Zielwert", "Dauer in ms"], "out": ["Rampensignal"], "src": "help"},
    "vline~":      {"desc": "präzise Audio-Rampe mit Zeitplan", "in": ["Zielwert, Dauer, Verzögerung als Liste"], "out": ["Rampensignal"], "src": "help"},
    "*~":          {"desc": "Multiplikation von Signalen (z. B. Gain)", "in": ["Signal", "Faktor"], "out": ["Signal"], "src": "kuratiert"},
    "+~":          {"desc": "Addition von Signalen", "in": ["Signal", "Summand"], "out": ["Signal"], "src": "kuratiert"},
    "/~":          {"desc": "Division von Signalen", "in": ["Signal", "Divisor"], "out": ["Signal"], "src": "kuratiert"},
    "pow~":        {"desc": "Potenz auf Signale", "in": ["Signal", "Exponent"], "out": ["Signal"], "src": "kuratiert"},
    "clip~":       {"desc": "begrenzt ein Signal auf [min, max]", "in": ["Signal", "untere Grenze", "obere Grenze"], "out": ["Signal"], "src": "help"},
    "expr~":       {"desc": "Ausdruck auf Audiosignale", "in": ["Signal 1", "Signal 2"], "out": ["Signal"], "src": "kuratiert"},
    "snapshot~":   {"desc": "wandelt ein Signal auf Anforderung in eine Zahl", "in": ["Signal", "Bang"], "out": ["Wert"], "src": "help"},
    "tabread4~":   {"desc": "interpolierendes Auslesen einer Tabelle", "in": ["Index (Signal)", "Array-Name (Nachricht)"], "out": ["Signal"], "src": "help"},
    "tabwrite~":   {"desc": "schreibt ein Signal in eine Tabelle", "in": ["Start-Bang", "Signal", "Array-Name"], "out": [], "src": "help"},
    "delwrite~":   {"desc": "schreibt in eine Verzögerungsleitung", "in": ["Signal", "Verzögerungszeit (Nachricht)"], "out": [], "src": "kuratiert"},
    "vd~":         {"desc": "liest aus einer Verzögerungsleitung mit variablem Abstand", "in": ["Verzögerungszeit (Signal)"], "out": ["Signal"], "src": "kuratiert"},
    "out~":        {"desc": "Audioausgang des Toolkits (Argument = Volume, intern auf dac~)", "in": ["Audiosignal", "Volume"], "out": [], "src": "help"},
    "dac~":        {"desc": "Audioausgabe an die Soundkarte", "in": ["linkes Signal", "rechtes Signal"], "out": [], "src": "kuratiert"},
    "gain~":       {"desc": "Stereo-/Mono-Lautstärkeregler (UI)", "in": ["Signal", "Verstärkung 0..1"], "out": ["Signal"], "src": "help"},
    "rev3~":       {"desc": "Hall (Reverb)", "in": ["Signal", "Raumgröße", "Dämpfung"], "out": ["linkes Signal", "rechtes Signal"], "src": "kuratiert"},

    # ---- MIDI -------------------------------------------------------------
    "notein":      {"desc": "empfängt MIDI-Noten", "in": [], "out": ["Note", "Velocity", "Kanal"], "src": "kuratiert"},
    "noteout":     {"desc": "sendet MIDI-Noten", "in": ["Note", "Velocity", "Kanal"], "out": [], "src": "kuratiert"},
    "ctlin":       {"desc": "empfängt MIDI-Controller", "in": [], "out": ["Wert", "Controllernummer", "Kanal"], "src": "kuratiert"},
    "midi":        {"desc": "MIDI-Eingang des Toolkits (Pitch/Velocity)", "in": ["je nach Konfiguration"], "out": ["Note", "Velocity"], "src": "help"},
    "soundfiler":  {"desc": "lädt/speichert Audio-Dateien in ein Array", "in": ["Dateiname (read)", "Array-Name", "max. Länge", "…"], "out": ["Anzahl Samples"], "src": "help"},

    # ---- Toolkit-Klassen (extern) ----------------------------------------
    "tempo":       {"desc": "Taktgeber: gibt einen gleichmäßigen Bang-Strom aus (BPM, Taktart)", "in": ["Start/Stopp", "BPM (kalt)", "Taktart (kalt)"], "out": ["Bang (Beat)", "Beat-Zähler", "ms pro Beat", "Bang bei Start"], "src": "help"},
    "cycle":       {"desc": "Noten-Zyklus: spielt Pitch/Velocity als Schleife", "in": ["Pitch", "Velocity"], "out": ["Pitch", "Velocity"], "src": "help"},
    "quant":       {"desc": "quantisiert Pitches auf eine Tonklassenliste", "in": ["Pitch", "Tonklassenliste"], "out": ["quantisierter Pitch"], "src": "help"},
    "periodic":    {"desc": "periodische Wellenform um eine Mitte", "in": ["Bereich", "Mitte"], "out": ["Wert"], "src": "help"},
    "rand":        {"desc": "Zufallswert (linear oder normalverteilt)", "in": ["Bang", "Bereich"], "out": ["Zufallswert"], "src": "help"},
    "randseq":     {"desc": "erzeugt eine Zufallsfolge von Zahlen", "in": ["Bang"], "out": ["Liste"], "src": "help"},
    "randchord":   {"desc": "erzeugt einen Akkord mit zufälligen Pitches", "in": ["Bang"], "out": ["Akkord"], "src": "help"},
    "modrand":     {"desc": "gibt bei Modulo 0 einen Bang auf einen zufälligen Outlet", "in": ["Zählerwert"], "out": ["Bang (zufälliger Outlet)"], "src": "help"},
    "euclid":      {"desc": "Euclidean-Rhythmus-Generator", "in": ["Schritte", "Treffer", "Reset"], "out": ["Bang bei Treffer"], "src": "help"},
    "direct":      {"desc": "leitete Pulse nach Knotenregeln weiter (Transitionsnetz)", "in": ["Puls"], "out": ["weitergeleiteter Puls"], "src": "help"},
    "map":         {"desc": "bildet einen Eingangsbereich auf einen Ausgangsbereich ab", "in": ["Wert", "Eingang min", "Eingang max", "Ausgang min", "Ausgang max"], "out": ["abgebildeter Wert"], "src": "help"},
    "ramp":        {"desc": "Rampenregler: fährt in einer Dauer auf einen neuen Wert", "in": ["Zielwert", "Dauer in ms"], "out": ["Rampenwert"], "src": "help"},
    "synth~":      {"desc": "monophoner subtraktiver Synth (Cutoff, Attack, Release, Glide)", "in": ["Frequenz", "Trigger", "Velocity"], "out": ["Signal"], "src": "help"},
    "drums~":      {"desc": "synthetisches Schlagzeug", "in": ["Trigger", "Level"], "out": ["Signal"], "src": "help"},
    "fm~":         {"desc": "2-Operator-FM-Synth", "in": ["Frequenz", "Trigger", "Modulationstiefe", "Modulationsindex"], "out": ["Signal"], "src": "help"},
    "polysynth~":  {"desc": "4-stimmiger polyphoner Synth", "in": ["Pitch (Inlet 1)", "Velocity", "Trigger"], "out": ["Signal"], "src": "help"},
    "polyfm~":     {"desc": "4-stimmiger polyphoner FM-Synth", "in": ["Pitch (Inlet 1)", "Velocity", "Trigger"], "out": ["Signal"], "src": "help"},
    "polysample~": {"desc": "4-stimmige Sample-Wiedergabe", "in": ["Pitch/Note", "Trigger"], "out": ["Signal"], "src": "help"},
    "sample~":     {"desc": "lädt und spielt ein Mono-/Stereo-Sample (1 oder 60 = normale Geschwindigkeit)", "in": ["Start", "Geschwindigkeit"], "out": ["Signal"], "src": "help"},
    "panner~":     {"desc": "verteilt ein Signal auf links/rechts", "in": ["Signal", "Position 0..1"], "out": ["links", "rechts"], "src": "kuratiert"},
    "echo~":       {"desc": "Stereo-Echo mit Rückkopplung", "in": ["Signal", "Verzögerung", "Rückkopplung"], "out": ["linkes Signal", "rechtes Signal"], "src": "help"},
    "gate~":       {"desc": "lässt Audio zufällig mit Wahrscheinlichkeit p durch", "in": ["Signal", "Wahrscheinlichkeit"], "out": ["Signal"], "src": "help"},
}

# ---------------------------------------------------------------------------
# Ergänzungen für den doc-Baum (Pd-Referenz und Handbuch-Beispiele).
# Auswahl: die 60 häufigsten Klassen, die im doc-Korpus vorkommen und oben
# noch fehlten — sie decken rund drei Viertel der dort betroffenen Objekte.
# ---------------------------------------------------------------------------
KLASSEN.update({
    "cnv":          {"desc": "IEM-GUI-Fläche (Anzeige/Schalter)", "in": ["Wert"], "out": ["Wert"], "src": "kuratiert"},
    "output~":      {"desc": "Abstraktion: Audioausgang mit Lautstärkeregler und Pegelanzeige", "in": ["Signal", "Verstärkung"], "out": [], "src": "help"},
    "declare":      {"desc": "Pfad-/Bibliotheksangabe für den Patch — kein Datenfluss", "in": [], "out": [], "src": "kuratiert"},
    "-~":           {"desc": "Subtraktion von Signalen", "in": ["Signal", "Subtrahend"], "out": ["Differenz-Signal"], "src": "kuratiert"},
    "sig~":         {"desc": "wandelt eine Zahl in ein Audiosignal", "in": ["Zahl"], "out": ["Signal"], "src": "kuratiert"},
    "file":         {"desc": "Datei-Objekt (lesen/schreiben im Patch-Ordner)", "in": ["Dateiname", "Befehl"], "out": ["Daten"], "src": "kuratiert"},
    "pointer":      {"desc": "Zeiger auf ein Datenstruktur-Element", "in": ["Zeiger"], "out": ["Zeiger"], "src": "kuratiert"},
    "sqrt":         {"desc": "Quadratwurzel", "in": ["Wert (heiß)"], "out": ["Wurzel"], "src": "kuratiert"},
    "set-dsp-tgl":  {"desc": "Abstraktion: Schalter, der DSP ein- und ausschaltet", "in": ["0/1"], "out": ["0/1"], "src": "help"},
    "set":          {"desc": "Datenstruktur: Feld eines Elements setzen", "in": ["Zeiger", "Feldname", "Wert"], "out": ["Zeiger"], "src": "kuratiert"},
    "wrap~":        {"desc": "Wrap eines Signals auf 0..1", "in": ["Signal"], "out": ["Signal"], "src": "kuratiert"},
    "trigger":      {"desc": "verteilt die Eingabe auf mehrere Outlets (rechts zuerst)", "in": ["Wert"], "out": ["Kopie 1", "Kopie 2", "Kopie 3"], "src": "kuratiert"},
    "get":          {"desc": "Datenstruktur: Feld eines Elements lesen", "in": ["Zeiger", "Feldname"], "out": ["Wert"], "src": "kuratiert"},
    "send":         {"desc": "Sender an globalen Namen (Langform von s)", "in": ["Nachricht"], "out": [], "src": "kuratiert"},
    "samphold~":    {"desc": "Sample-and-Hold: hält den Signalwert bis zum nächsten Trigger", "in": ["Signal", "Trigger-Signal"], "out": ["gehaltenes Signal"], "src": "kuratiert"},
    "float":        {"desc": "speichert einen Wert (Langform von f)", "in": ["setzen und ausgeben (heiß)", "nur setzen (kalt)"], "out": ["Wert"], "src": "kuratiert"},
    "element":      {"desc": "Datenstruktur: Element einer Liste", "in": ["Zeiger", "Index"], "out": ["Element"], "src": "kuratiert"},
    "table":        {"desc": "legt ein Array (Tabelle) an", "in": ["Größe"], "out": [], "src": "kuratiert"},
    "bp~":          {"desc": "Bandpass-Filter", "in": ["Signal", "Mittenfrequenz", "Q"], "out": ["Signal"], "src": "kuratiert"},
    "rpole~":       {"desc": "einpoliger Resonator", "in": ["Signal", "Koeffizient"], "out": ["Signal"], "src": "kuratiert"},
    "cpole~":       {"desc": "komplexer einpoliger Resonator", "in": ["Signal (Realteil)", "Signal (Imaginärteil)", "Koeffizient"], "out": ["Signal (Realteil)", "Signal (Imaginärteil)"], "src": "kuratiert"},
    "receive":      {"desc": "Empfänger eines globalen Namens (Langform von r)", "in": [], "out": ["Nachricht"], "src": "kuratiert"},
    "symbol":       {"desc": "Symbol-Box", "in": ["Symbol"], "out": ["Symbol"], "src": "kuratiert"},
    "samplerate~":  {"desc": "gibt die Samplerate als Signal aus", "in": [], "out": ["Signal (Samplerate)"], "src": "kuratiert"},
    "setsize":      {"desc": "Datenstruktur: Anzahl der Elemente setzen", "in": ["Zeiger", "Anzahl"], "out": [], "src": "kuratiert"},
    "snake~":       {"desc": "Hilfsobjekt für Matrixoperationen (FFT-Beispiele)", "in": ["Signal"], "out": ["Signal"], "src": "kuratiert"},
    "getsize":      {"desc": "Datenstruktur: Anzahl der Elemente lesen", "in": ["Zeiger"], "out": ["Anzahl"], "src": "kuratiert"},
    "fexpr~":       {"desc": "Ausdruck auf Audiosignale mit Filterzuständen", "in": ["Signal 1", "Signal 2"], "out": ["Signal"], "src": "kuratiert"},
    "tabosc4~":     {"desc": "Tabellen-Oszillator mit 4-Punkt-Interpolation", "in": ["Frequenz", "Tabellenname"], "out": ["Signal"], "src": "kuratiert"},
    "bob~":         {"desc": "Oszillator/Bandpass nach biquad-Modell", "in": ["Frequenz", "Q"], "out": ["Signal"], "src": "kuratiert"},
    "vu":           {"desc": "VU-Meter (GUI-Anzeige)", "in": ["Pegel"], "out": [], "src": "kuratiert"},
    "rzero_rev~":   {"desc": "einpoliger Allpass (umgekehrt)", "in": ["Signal", "Koeffizient"], "out": ["Signal"], "src": "kuratiert"},
    "slop~":        {"desc": "Slew-Limiter / einpoliger Filter mit Begrenzung", "in": ["Signal"], "out": ["Signal"], "src": "kuratiert"},
    "openpanel":    {"desc": "Dateiauswahldialog", "in": ["Bang"], "out": ["Dateiname"], "src": "kuratiert"},
    "dbtorms":      {"desc": "rechnet dB in lineare Amplitude um", "in": ["dB"], "out": ["Amplitude"], "src": "kuratiert"},
    "adc~":         {"desc": "Audioeingang der Soundkarte", "in": [], "out": ["Signal (links)", "Signal (rechts)"], "src": "kuratiert"},
    "r~":           {"desc": "Signal-Empfänger über globalen Namen", "in": [], "out": ["Signal"], "src": "kuratiert"},
    "numset":       {"desc": "Abstraktion: Zahlenwert setzen (Synth-Hilfsobjekt)", "in": ["Wert"], "out": ["Wert"], "src": "help"},
    "czero~":       {"desc": "komplexer Nullstellen-Filter", "in": ["Signal (Realteil)", "Signal (Imaginärteil)", "Koeffizient"], "out": ["Signal (Realteil)", "Signal (Imaginärteil)"], "src": "kuratiert"},
    "makefilename": {"desc": "erzeugt aus Format und Zahl einen Dateinamen", "in": ["Zahl"], "out": ["Symbol"], "src": "kuratiert"},
    "block~":       {"desc": "setzt Blockgröße und Overlap des Unterpatches", "in": ["Blockgröße", "Overlap", "…"], "out": [], "src": "kuratiert"},
    "biquad~":      {"desc": "Biquad-Filter mit Rohkoeffizienten", "in": ["Signal", "a1", "a2", "b0", "b1", "b2"], "out": ["Signal"], "src": "kuratiert"},
    "print~":       {"desc": "gibt Signalwerte im Konsolenfenster aus (Debug)", "in": ["Signal", "Bang"], "out": [], "src": "kuratiert"},
    "env~":         {"desc": "Hüllkurvenfolger: Amplitude des Signals", "in": ["Signal"], "out": ["Amplitude in dB"], "src": "kuratiert"},
    "rzero~":       {"desc": "einpoliger Nullstellenfilter", "in": ["Signal", "Koeffizient"], "out": ["Signal"], "src": "kuratiert"},
    "value":        {"desc": "globaler Wertespeicher", "in": ["Wert"], "out": ["Wert"], "src": "kuratiert"},
    "tabsend~":     {"desc": "schreibt ein Signal fortlaufend in eine Tabelle", "in": ["Signal", "Tabellenname"], "out": [], "src": "kuratiert"},
    "tabplay~":     {"desc": "spielt eine Tabelle ab", "in": ["Tabellenname", "Start"], "out": ["Signal"], "src": "kuratiert"},
    "adsr":         {"desc": "Abstraktion: ADSR-Hüllkurve", "in": ["Gate", "Attack", "Decay", "Sustain", "Release"], "out": ["Steuerwert"], "src": "help"},
    "delread~":     {"desc": "liest aus einer Verzögerungsleitung (delwrite~)", "in": ["Verzögerungszeit"], "out": ["Signal"], "src": "kuratiert"},
    "v":            {"desc": "Objekt der Pd-Referenz (Kurzform, Rolle nicht näher bestimmt)", "in": ["Wert"], "out": ["Wert"], "src": "kuratiert"},
    "all_guis":     {"desc": "Abstraktion: Sammlung aller GUI-Objekte", "in": [], "out": [], "src": "help"},
    "tabread":      {"desc": "liest einen Wert aus einer Tabelle (Steuerfluss)", "in": ["Index"], "out": ["Wert"], "src": "kuratiert"},
    "tabwrite":     {"desc": "schreibt einen Wert in eine Tabelle (Steuerfluss)", "in": ["Index", "Wert"], "out": [], "src": "kuratiert"},
    "vradio":       {"desc": "vertikaler Radio-Button (GUI)", "in": ["Wert"], "out": ["Wert"], "src": "kuratiert"},
    "pdcontrol":    {"desc": "steuert Pd selbst (Pfade, Verzeichnisse)", "in": ["Befehl"], "out": ["Pfad/Antwort"], "src": "kuratiert"},
    ">":            {"desc": "Vergleich größer → 0/1", "in": ["Wert (heiß)", "Vergleichswert (kalt)"], "out": ["0 oder 1"], "src": "kuratiert"},
    "mtof~":        {"desc": "MIDI-Note → Frequenz als Signal", "in": ["MIDI-Note (Signal)"], "out": ["Signal (Hz)"], "src": "kuratiert"},
    "czero_rev~":   {"desc": "komplexer Allpass", "in": ["Signal (Realteil)", "Signal (Imaginärteil)", "Koeffizient"], "out": ["Signal (Realteil)", "Signal (Imaginärteil)"], "src": "kuratiert"},
})

# ---------------------------------------------------------------------------
# Restliche Klassen des doc-Korpus (selten, zusammen ~4,5 % der Objekte).
# Wo die Rolle aus dem Objekt allein nicht sicher hervorgeht, steht das offen
# im Text statt einer Vermutung.
# ---------------------------------------------------------------------------
KLASSEN.update({
    # --- Steuerfluss / Nachrichten -----------------------------------------
    "bang":        {"desc": "sendet einen Bang (Kurzform von b)", "in": ["beliebige Nachricht → Bang"], "out": ["Bang"], "src": "kuratiert"},
    "b":           {"desc": "sendet einen Bang", "in": ["beliebige Nachricht → Bang"], "out": ["Bang"], "src": "kuratiert"},
    "del":         {"desc": "gibt die Eingabe nach X ms einmal aus", "in": ["Wert", "Verzögerung in ms"], "out": ["Wert"], "src": "kuratiert"},
    "append":      {"desc": "hängt einen Wert an eine Liste", "in": ["Wert", "Liste"], "out": ["Liste"], "src": "kuratiert"},
    "savestate":   {"desc": "speichert und lädt einen Zustand (Liste) beim Laden/Speichern", "in": ["Bang (speichern)", "Liste (laden)"], "out": ["gespeicherte Liste"], "src": "kuratiert"},
    "choice":      {"desc": "wählt zufällig ein Element aus einer Liste", "in": ["Bang", "Liste"], "out": ["gewähltes Element"], "src": "kuratiert"},
    "bag":         {"desc": "Behälter für Zahlen (mehrfach enthaltene Werte)", "in": ["Wert", "Bang"], "out": ["Werte"], "src": "kuratiert"},
    "cputime":     {"desc": "misst die CPU-Zeit", "in": ["Bang"], "out": ["Millisekunden"], "src": "kuratiert"},
    "realtime":    {"desc": "gibt die reale Uhrzeit aus", "in": ["Bang"], "out": ["Zeit"], "src": "kuratiert"},
    "trace":       {"desc": "verfolgt Nachrichten und meldet sie im Konsolenfenster", "in": ["beliebige Nachricht"], "out": ["durchgereichte Nachricht"], "src": "kuratiert"},
    "stdout":      {"desc": "gibt Nachrichten auf der Standardausgabe aus", "in": ["beliebige Nachricht"], "out": [], "src": "kuratiert"},
    "qlist":       {"desc": "Ablaufsteuerung: spielt zeitgesteuerte Nachrichtenlisten ab", "in": ["Bang/Tempo", "Liste"], "out": ["Nachricht", "Bang"], "src": "kuratiert"},
    "textfile":    {"desc": "liest und schreibt Textdateien zeilenweise", "in": ["Dateiname", "Befehl"], "out": ["Zeile"], "src": "kuratiert"},
    "preset":      {"desc": "speichert und ruft Wertegruppen (Presets) ab", "in": ["Bang (speichern)", "Index"], "out": ["Werte"], "src": "kuratiert"},
    "sendnumber":  {"desc": "Abstraktion: sendet Zahlen an einen Empfänger", "in": ["Wert"], "out": [], "src": "help"},
    "dollarsign":  {"desc": "Beispielobjekt für Dollar-Argumente ($1 …)", "in": ["Wert"], "out": ["Wert mit $1"], "src": "help"},
    "dollarsign2": {"desc": "Beispielobjekt für geschachtelte Dollar-Argumente", "in": ["Wert"], "out": ["Wert mit $1"], "src": "help"},
    "i":           {"desc": "Kurzform/Abstraktion (Rolle nicht näher bestimmt)", "in": ["Wert"], "out": ["Wert"], "src": "kuratiert"},
    "swap":        {"desc": "tauscht die beiden Eingänge", "in": ["Wert A", "Wert B"], "out": ["B", "A"], "src": "kuratiert"},
    "div":         {"desc": "ganzzahlige Division", "in": ["Wert (heiß)", "Divisor (kalt)"], "out": ["Quotient"], "src": "kuratiert"},
    "wrap":        {"desc": "Wrap einer Zahl in einen Bereich", "in": ["Wert", "Bereich"], "out": ["Wert"], "src": "kuratiert"},
    "nbx":         {"desc": "Zahlenfeld (IEM-GUI)", "in": ["Wert"], "out": ["Wert"], "src": "kuratiert"},
    "hradio":      {"desc": "horizontaler Radio-Button (GUI)", "in": ["Wert"], "out": ["Wert"], "src": "kuratiert"},
    "vsl":         {"desc": "Abstraktion: vertikaler Schieberegler (GUI)", "in": ["Wert"], "out": ["Wert"], "src": "help"},
    "namecanvas":  {"desc": "gibt der Canvas einen Namen für Nachrichten", "in": ["Symbol"], "out": [], "src": "kuratiert"},
    "pd-messages": {"desc": "Beispiel: Nachrichten an Pd selbst", "in": ["Bang"], "out": ["Pd-Befehl"], "src": "help"},

    # --- Rechnen / Vergleiche ----------------------------------------------
    "sin":         {"desc": "Sinus (Bogenmaß)", "in": ["Wert (heiß)"], "out": ["Sinus"], "src": "kuratiert"},
    "cos":         {"desc": "Cosinus (Bogenmaß)", "in": ["Wert (heiß)"], "out": ["Cosinus"], "src": "kuratiert"},
    "tan":         {"desc": "Tangens (Bogenmaß)", "in": ["Wert (heiß)"], "out": ["Tangens"], "src": "kuratiert"},
    "atan":        {"desc": "Arkustangens", "in": ["Wert (heiß)"], "out": ["Winkel"], "src": "kuratiert"},
    "atan2":       {"desc": "Arkustangens aus zwei Argumenten", "in": ["y (heiß)", "x (kalt)"], "out": ["Winkel"], "src": "kuratiert"},
    "exp":         {"desc": "Exponentialfunktion", "in": ["Wert (heiß)"], "out": ["e^Wert"], "src": "kuratiert"},
    "log":         {"desc": "natürlicher Logarithmus", "in": ["Wert (heiß)"], "out": ["Logarithmus"], "src": "kuratiert"},
    "abs":         {"desc": "Betrag", "in": ["Wert (heiß)"], "out": ["Betrag"], "src": "kuratiert"},
    "ftom":        {"desc": "Frequenz → MIDI-Note", "in": ["Frequenz"], "out": ["MIDI-Note"], "src": "kuratiert"},
    "rmstodb":     {"desc": "Amplitude → dB", "in": ["Amplitude"], "out": ["dB"], "src": "kuratiert"},
    "dbtopow":     {"desc": "dB → Leistung", "in": ["dB"], "out": ["Leistung"], "src": "kuratiert"},
    "powtodb":     {"desc": "Leistung → dB", "in": ["Leistung"], "out": ["dB"], "src": "kuratiert"},
    "dbtorms~":    {"desc": "dB → Amplitude (Signal)", "in": ["Signal (dB)"], "out": ["Signal"], "src": "kuratiert"},
    "rmstodb~":    {"desc": "Amplitude → dB (Signal)", "in": ["Signal"], "out": ["Signal (dB)"], "src": "kuratiert"},
    "dbtopow~":    {"desc": "dB → Leistung (Signal)", "in": ["Signal (dB)"], "out": ["Signal"], "src": "kuratiert"},
    "powtodb~":    {"desc": "Leistung → dB (Signal)", "in": ["Signal"], "out": ["Signal (dB)"], "src": "kuratiert"},
    "ftom~":       {"desc": "Frequenz → MIDI-Note (Signal)", "in": ["Signal"], "out": ["Signal"], "src": "kuratiert"},
    ">=":          {"desc": "Vergleich größer/gleich → 0/1", "in": ["Wert (heiß)", "Vergleichswert (kalt)"], "out": ["0 oder 1"], "src": "kuratiert"},
    "<=":          {"desc": "Vergleich kleiner/gleich → 0/1", "in": ["Wert (heiß)", "Vergleichswert (kalt)"], "out": ["0 oder 1"], "src": "kuratiert"},
    "&&":          {"desc": "logisches UND → 0/1", "in": ["Wert A", "Wert B"], "out": ["0 oder 1"], "src": "kuratiert"},
    "||":          {"desc": "logisches ODER → 0/1", "in": ["Wert A", "Wert B"], "out": ["0 oder 1"], "src": "kuratiert"},
    "&":           {"desc": "bitweises UND", "in": ["Wert A", "Wert B"], "out": ["Ergebnis"], "src": "kuratiert"},
    "|":           {"desc": "bitweises ODER", "in": ["Wert A", "Wert B"], "out": ["Ergebnis"], "src": "kuratiert"},
    "<<":          {"desc": "Bitverschiebung nach links", "in": ["Wert", "Stellen"], "out": ["Ergebnis"], "src": "kuratiert"},
    ">>":          {"desc": "Bitverschiebung nach rechts", "in": ["Wert", "Stellen"], "out": ["Ergebnis"], "src": "kuratiert"},

    # --- Signalrechnung ----------------------------------------------------
    "min~":        {"desc": "kleinerer zweier Signalwerte", "in": ["Signal", "Signal"], "out": ["Signal"], "src": "kuratiert"},
    "max~":        {"desc": "größerer zweier Signalwerte", "in": ["Signal", "Signal"], "out": ["Signal"], "src": "kuratiert"},
    "abs~":        {"desc": "Betrag eines Signals", "in": ["Signal"], "out": ["Signal"], "src": "kuratiert"},
    ">~":          {"desc": "Vergleich größer als Signal → 0/1-Signal", "in": ["Signal", "Schwelle"], "out": ["Signal 0/1"], "src": "kuratiert"},
    "<~":          {"desc": "Vergleich kleiner als Signal → 0/1-Signal", "in": ["Signal", "Schwelle"], "out": ["Signal 0/1"], "src": "kuratiert"},
    ">=~":         {"desc": "Vergleich größer/gleich → 0/1-Signal", "in": ["Signal", "Schwelle"], "out": ["Signal 0/1"], "src": "kuratiert"},
    "<=~":         {"desc": "Vergleich kleiner/gleich → 0/1-Signal", "in": ["Signal", "Schwelle"], "out": ["Signal 0/1"], "src": "kuratiert"},
    "==~":         {"desc": "Vergleich gleich → 0/1-Signal", "in": ["Signal", "Schwelle"], "out": ["Signal 0/1"], "src": "kuratiert"},
    "!=~":         {"desc": "Vergleich ungleich → 0/1-Signal", "in": ["Signal", "Schwelle"], "out": ["Signal 0/1"], "src": "kuratiert"},
    "&&~":         {"desc": "logisches UND auf Signalen", "in": ["Signal A", "Signal B"], "out": ["Signal 0/1"], "src": "kuratiert"},
    "||~":         {"desc": "logisches ODER auf Signalen", "in": ["Signal A", "Signal B"], "out": ["Signal 0/1"], "src": "kuratiert"},
    "log~":        {"desc": "Logarithmus auf Signalen", "in": ["Signal"], "out": ["Signal"], "src": "kuratiert"},
    "exp~":        {"desc": "Exponentialfunktion auf Signalen", "in": ["Signal"], "out": ["Signal"], "src": "kuratiert"},
    "sqrt~":       {"desc": "Quadratwurzel auf Signalen", "in": ["Signal"], "out": ["Signal"], "src": "kuratiert"},
    "rsqrt~":      {"desc": "Kehrwert der Quadratwurzel auf Signalen", "in": ["Signal"], "out": ["Signal"], "src": "kuratiert"},
    "q8_sqrt~":    {"desc": "schnelle Festkomma-Näherung der Quadratwurzel", "in": ["Signal"], "out": ["Signal"], "src": "kuratiert"},
    "q8_rsqrt~":   {"desc": "schnelle Festkomma-Näherung des Kehrwerts der Wurzel", "in": ["Signal"], "out": ["Signal"], "src": "kuratiert"},
    "complex-mod~": {"desc": "Modulo auf komplexen Signalen (Real-/Imaginärteil)", "in": ["Signal (re)", "Signal (im)", "Modul"], "out": ["Signal (re)", "Signal (im)"], "src": "kuratiert"},
    "lrshift~":    {"desc": "Bitverschiebung auf Signalen", "in": ["Signal", "Stellen"], "out": ["Signal"], "src": "kuratiert"},

    # --- Signalbus / Dateien -----------------------------------------------
    "send~":       {"desc": "Signal-Sender über globalen Namen", "in": ["Signal"], "out": [], "src": "kuratiert"},
    "s~":          {"desc": "Signal-Sender (Kurzform von send~)", "in": ["Signal"], "out": [], "src": "kuratiert"},
    "receive~":    {"desc": "Signal-Empfänger über globalen Namen", "in": [], "out": ["Signal"], "src": "kuratiert"},
    "throw~":      {"desc": "addiert ein Signal auf einen lokalen Bus", "in": ["Signal"], "out": [], "src": "kuratiert"},
    "catch~":      {"desc": "summiert einen lokalen Bus zu einem Signal", "in": [], "out": ["Signal (Summe)"], "src": "kuratiert"},
    "tabreceive~": {"desc": "liest eine Tabelle blockweise als Signal", "in": [], "out": ["Signal"], "src": "kuratiert"},
    "tabread~":    {"desc": "liest eine Tabelle mit Signal-Index", "in": ["Index (Signal)", "Tabellenname"], "out": ["Signal"], "src": "kuratiert"},
    "tabread4":    {"desc": "liest einen Wert mit 4-Punkt-Interpolation (Steuerfluss)", "in": ["Index"], "out": ["Wert"], "src": "kuratiert"},
    "delread4~":   {"desc": "liest verzögert aus einer Leitung mit variablem Abstand", "in": ["Verzögerungszeit (Signal)"], "out": ["Signal"], "src": "kuratiert"},
    "readsf~":     {"desc": "streamt eine Audiodatei von der Festplatte", "in": ["open/start (Nachricht)"], "out": ["Signal (links)", "Signal (rechts)"], "src": "kuratiert"},
    "writesf~":    {"desc": "schreibt ein Signal in eine Audiodatei", "in": ["Signal (links)", "Signal (rechts)"], "out": [], "src": "kuratiert"},
    "siginfo~":    {"desc": "gibt Informationen über das Eingangssignal aus", "in": ["Signal"], "out": [], "src": "kuratiert"},
    "bang~":       {"desc": "sendet pro DSP-Block einen Bang", "in": [], "out": ["Bang"], "src": "kuratiert"},
    "threshold~":  {"desc": "meldet das Über-/Unterschreiten einer Schwelle", "in": ["Signal", "Schwelle", "Hysterese"], "out": ["Bang (über)", "Bang (unter)"], "src": "kuratiert"},
    "framp~":      {"desc": "Hüllkurvenfolger (Rampenverfolgung des Signals)", "in": ["Signal"], "out": ["Hüllkurve", "…"], "src": "kuratiert"},

    # --- Netzwerk / Dateiformate -------------------------------------------
    "netsend":     {"desc": "sendet Nachrichten über das Netzwerk", "in": ["Nachricht"], "out": [], "src": "kuratiert"},
    "netreceive":  {"desc": "empfängt Nachrichten aus dem Netzwerk", "in": [], "out": ["Nachricht"], "src": "kuratiert"},
    "oscformat":   {"desc": "wandelt Nachrichten in OSC-Pakete", "in": ["Nachricht"], "out": ["OSC-Bytes"], "src": "kuratiert"},
    "oscparse":    {"desc": "wandelt OSC-Pakete in Nachrichten", "in": ["OSC-Bytes"], "out": ["Nachricht"], "src": "kuratiert"},
    "fudiformat":  {"desc": "wandelt Nachrichten in das FUDI-Textformat", "in": ["Nachricht"], "out": ["Text"], "src": "kuratiert"},
    "fudiparse":   {"desc": "wandelt FUDI-Text in Nachrichten", "in": ["Text"], "out": ["Nachricht"], "src": "kuratiert"},
    "savepanel":   {"desc": "Dialog zum Speichern unter einem Dateinamen", "in": ["Bang"], "out": ["Dateiname"], "src": "kuratiert"},

    # --- FFT / Analyse -----------------------------------------------------
    "fft~":        {"desc": "schnelle Fourier-Transformation", "in": ["Signal (re)", "Signal (im)"], "out": ["Spektrum (re)", "Spektrum (im)"], "src": "kuratiert"},
    "ifft~":       {"desc": "inverse Fourier-Transformation", "in": ["Spektrum (re)", "Spektrum (im)"], "out": ["Signal (re)", "Signal (im)"], "src": "kuratiert"},
    "rfft~":       {"desc": "Fourier-Transformation eines reellen Signals", "in": ["Signal"], "out": ["Spektrum (re)", "Spektrum (im)"], "src": "kuratiert"},
    "rifft~":      {"desc": "inverse Transformation eines reellen Spektrums", "in": ["Spektrum (re)", "Spektrum (im)"], "out": ["Signal"], "src": "kuratiert"},
    "hilbert~":    {"desc": "Hilbert-Transformator (Phasenschieber)", "in": ["Signal"], "out": ["Signal (re)", "Signal (im)"], "src": "kuratiert"},
    "loop~":       {"desc": "phasenstarre Schleife zur Periodendauer-Erkennung", "in": ["Signal", "Frequenz"], "out": ["Phase", "Frequenz"], "src": "kuratiert"},

    # --- Filter / Effekte --------------------------------------------------
    "rev1~":       {"desc": "einfacher Hall", "in": ["Signal", "Raumgröße", "Dämpfung"], "out": ["Signal"], "src": "kuratiert"},
    "rev2~":       {"desc": "Hall mit zwei Rückkopplungen", "in": ["Signal", "Raumgröße", "Dämpfung"], "out": ["Signal"], "src": "kuratiert"},
    "butterworth3~": {"desc": "Butterworth-Filter dritter Ordnung", "in": ["Signal", "Frequenz", "…"], "out": ["Signal"], "src": "kuratiert"},
    "buttercoef3": {"desc": "berechnet Butterworth-Koeffizienten dritter Ordnung", "in": ["Frequenz"], "out": ["Koeffizienten"], "src": "kuratiert"},
    "filter-graph1": {"desc": "Abstraktion: Filter mit graphischer Frequenzanzeige", "in": ["Signal", "Frequenz"], "out": ["Signal"], "src": "help"},
    "filter-graph2": {"desc": "Abstraktion: Filter mit graphischer Frequenzanzeige (Variante)", "in": ["Signal", "Frequenz"], "out": ["Signal"], "src": "help"},

    # --- MIDI / Ein-/Ausgabe ----------------------------------------------
    "midiin":      {"desc": "empfängt rohe MIDI-Bytes", "in": [], "out": ["Byte"], "src": "kuratiert"},
    "midiout":     {"desc": "sendet rohe MIDI-Bytes", "in": ["Byte"], "out": [], "src": "kuratiert"},
    "sysexin":     {"desc": "empfängt MIDI-System-Exclusive-Daten", "in": [], "out": ["Byte"], "src": "kuratiert"},
    "ctlout":      {"desc": "sendet MIDI-Controller-Werte", "in": ["Wert", "Controller", "Kanal"], "out": [], "src": "kuratiert"},
    "bendin":      {"desc": "empfängt MIDI-Pitchbend", "in": [], "out": ["Wert", "Kanal"], "src": "kuratiert"},
    "bendout":     {"desc": "sendet MIDI-Pitchbend", "in": ["Wert", "Kanal"], "out": [], "src": "kuratiert"},
    "pgmin":       {"desc": "empfängt MIDI-Programmwechsel", "in": [], "out": ["Programm", "Kanal"], "src": "kuratiert"},
    "pgmout":      {"desc": "sendet MIDI-Programmwechsel", "in": ["Programm", "Kanal"], "out": [], "src": "kuratiert"},
    "touchin":     {"desc": "empfängt MIDI-Aftertouch", "in": [], "out": ["Wert", "Kanal"], "src": "kuratiert"},
    "touchout":    {"desc": "sendet MIDI-Aftertouch", "in": ["Wert", "Kanal"], "out": [], "src": "kuratiert"},
    "polytouchin": {"desc": "empfängt polyphonen Aftertouch", "in": [], "out": ["Note", "Wert", "Kanal"], "src": "kuratiert"},
    "polytouchout": {"desc": "sendet polyphonen Aftertouch", "in": ["Note", "Wert", "Kanal"], "out": [], "src": "kuratiert"},
    "midirealtimein": {"desc": "empfängt MIDI-Realtime-Meldungen", "in": [], "out": ["Byte"], "src": "kuratiert"},

    # --- Tastatur / GUI-Steuerung -----------------------------------------
    "key":         {"desc": "gibt Tastendrücke als Nummer aus", "in": [], "out": ["Tastennummer"], "src": "kuratiert"},
    "keyup":       {"desc": "gibt das Loslassen einer Taste aus", "in": [], "out": ["Tastennummer"], "src": "kuratiert"},
    "keyname":     {"desc": "gibt Tastendrücke als Namen aus", "in": [], "out": ["Tastenname"], "src": "kuratiert"},

    # --- Datenstrukturen ---------------------------------------------------
    "struct":      {"desc": "definiert eine Datenstruktur-Vorlage", "in": [], "out": [], "src": "kuratiert"},
    "template":    {"desc": "Vorlage für Datenstruktur-Elemente", "in": [], "out": [], "src": "kuratiert"},
    "scalar":      {"desc": "erzeugt ein Element einer Datenstruktur", "in": ["Struktur-Name", "Werte"], "out": ["Zeiger"], "src": "kuratiert"},
    "plot":        {"desc": "Datenstruktur: Feld als Kurve zeichnen", "in": [], "out": [], "src": "kuratiert"},
    "drawpolygon": {"desc": "Datenstruktur: Vieleck zeichnen", "in": [], "out": [], "src": "kuratiert"},
    "drawcurve":   {"desc": "Datenstruktur: Kurve zeichnen", "in": [], "out": [], "src": "kuratiert"},
    "drawtext":    {"desc": "Datenstruktur: Text zeichnen", "in": [], "out": [], "src": "kuratiert"},
    "drawnumber":  {"desc": "Datenstruktur: Zahl zeichnen", "in": [], "out": [], "src": "kuratiert"},
    "drawsymbol":  {"desc": "Datenstruktur: Symbol zeichnen", "in": [], "out": [], "src": "kuratiert"},
    "filledpolygon": {"desc": "Datenstruktur: gefülltes Vieleck zeichnen", "in": [], "out": [], "src": "kuratiert"},
    "filledcurve": {"desc": "Datenstruktur: gefüllte Kurve zeichnen", "in": [], "out": [], "src": "kuratiert"},
    "vpointer":    {"desc": "GUI: Zeiger auf ein Datenstruktur-Element", "in": ["Zeiger"], "out": ["Zeiger"], "src": "kuratiert"},
    "data-array":  {"desc": "Abstraktion: Array in einer Datenstruktur", "in": [], "out": [], "src": "help"},

    # --- Analyse / Erkennung ----------------------------------------------
    "bonk~":       {"desc": "Schlagzeug-/Onset-Erkennung", "in": ["Signal"], "out": ["Bang", "Merkmale"], "src": "kuratiert"},
    "fiddle~":     {"desc": "Tonhöhen- und Amplitudenerkennung", "in": ["Signal"], "out": ["Pitch", "Amplitude"], "src": "kuratiert"},
    "sigmund~":    {"desc": "spektrale Analyse: Tonhöhe und Teiltöne", "in": ["Signal"], "out": ["Pitch", "Teiltöne"], "src": "kuratiert"},
    "pique":       {"desc": "spektrale Spitzenanalyse (Peak-Erkennung)", "in": ["Spektrum"], "out": ["Peaks"], "src": "kuratiert"},
    "pd~":         {"desc": "startet einen Pd-Subprozess (getrennte DSP-Kette)", "in": ["Signal", "Nachricht"], "out": ["Signal"], "src": "kuratiert"},

    # --- doc-spezifische Test-/Hilfsobjekte ---------------------------------
    "gadsr":       {"desc": "Abstraktion: grafische ADSR-Hüllkurve", "in": ["Gate"], "out": ["Steuerwert"], "src": "help"},
    "gop-abs":     {"desc": "Beispiel: Abstraktion mit graph-on-parent", "in": ["Wert"], "out": ["Wert"], "src": "help"},
    "savestate-ex1": {"desc": "Beispiel: Zustand speichern und laden (1)", "in": ["Bang"], "out": ["Werte"], "src": "help"},
    "savestate-ex2": {"desc": "Beispiel: Zustand speichern und laden (2)", "in": ["Bang"], "out": ["Werte"], "src": "help"},
    "savestate-ex3": {"desc": "Beispiel: Zustand speichern und laden (3)", "in": ["Bang"], "out": ["Werte"], "src": "help"},
    "vsnapshot~":  {"desc": "Abstraktion: Momentaufnahme eines Signals als Zahl", "in": ["Signal", "Bang"], "out": ["Wert"], "src": "help"},
    "dspobj~":     {"desc": "Testobjekt aus dem Extern-Beispiel", "in": ["Signal"], "out": ["Signal"], "src": "help"},
    "obj1":        {"desc": "Testobjekt aus dem Extern-Beispiel (1)", "in": ["Wert"], "out": ["Wert"], "src": "help"},
    "obj2":        {"desc": "Testobjekt aus dem Extern-Beispiel (2)", "in": ["Wert"], "out": ["Wert"], "src": "help"},
    "obj3":        {"desc": "Testobjekt aus dem Extern-Beispiel (3)", "in": ["Wert"], "out": ["Wert"], "src": "help"},
    "obj4":        {"desc": "Testobjekt aus dem Extern-Beispiel (4)", "in": ["Wert"], "out": ["Wert"], "src": "help"},
    "obj5":        {"desc": "Testobjekt aus dem Extern-Beispiel (5)", "in": ["Wert"], "out": ["Wert"], "src": "help"},
})


def info(klasse):
    """Semantik einer Klasse; unbekannte Klassen werden nicht verschwiegen."""
    eintrag = KLASSEN.get(klasse)
    if eintrag:
        return eintrag
    if "/" in klasse:
        # Abstraktion, die per Pfad eingebunden wird (z. B. "../5.reference/set-dsp-tgl")
        return {"desc": f"Abstraktion per Pfad eingebunden ({klasse.split('/')[-1]})",
                "in": ["je nach Inhalt"], "out": ["je nach Inhalt"], "src": "kuratiert"}
    return {"desc": "keine Rollenannotation hinterlegt", "in": [], "out": [], "src": "fehlt"}


def inlet_text(klasse, index):
    i = info(klasse)["in"]
    return i[index] if 0 <= index < len(i) else ""


def abdeckung(klassen):
    """Welche Klassen einer Liste sind abgedeckt?"""
    fehlend = sorted(k for k in klassen if k not in KLASSEN)
    return len(klassen) - len(fehlend), fehlend
