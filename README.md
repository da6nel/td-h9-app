# TD-H9, DA6NEL Edition

Web-App, mit der du das Handfunkgerät **TIDRADIO TD-H9** per Bluetooth vom iPhone aus verwaltest: Kanäle, Einstellungen und APRS. Eine einzige HTML-Datei, ohne Konto, ohne Server im Hintergrund, ohne Kabel.

**App öffnen: <https://da6nel.github.io/td-h9-app/>** (auf dem iPhone im Browser Bluefy)

![Gerät, Kanäle, Paket und APRS-Karte](bilder/uebersicht.png)

*English: A German-language, single-file web app that manages the TIDRADIO TD-H9 handheld over Bluetooth (Web Bluetooth): channels, settings, channel packs, CSV import, backup and APRS. On iPhone it needs the Bluefy browser. MIT licensed.*

## Was die App kann

- **Auslesen und sichern:** liest den gesamten Speicher, legt beim ersten Mal eine Originalsicherung an und kann sie zurückschreiben
- **Kanäle:** suchen, bearbeiten, neu anlegen und mehrere auf einmal löschen
- **Auf einen Blick:** Unter jeder Frequenz steht, ob der Kanal im Suchlauf ist (SCAN), ob er schmal oder breit ist (N, W) und mit welcher Leistung er sendet (L, M, H; RX heißt nur Empfang)
- **Suchlauf:** für ein ganzes Paket oder für mehrere Kanäle auf einmal an- und ausschalten
- **Kanalspeicher leeren:** löscht alle Kanäle außer APRS (144,800 MHz) und dem auf Band A oder B eingestellten Kanal, mit Sicherung vorab
- **Kanalpakete:** Seefunk Rügen, PMR446, Freenet, Flugwetter, Raumstation und Satelliten, Anruf und Direktverkehr, Relais Rügen, Relais Mittelsachsen; nur bei ausreichend freien Plätzen und einzeln wieder entfernbar
- **CSV-Import:** eigene Liste nach Vorlage oder ein Export aus CHIRP
- **Einstellungen:** mit einer Erklärung zu jedem Punkt
- **APRS:** Stationen mithören, Karte mit Entfernung und Richtung, Nachrichten, eigene Position senden

| Kanalpakete | Kanal bearbeiten | Einstellungen |
|---|---|---|
| ![Liste der Kanalpakete](bilder/pakete.png) | ![Kanal bearbeiten](bilder/kanal.png) | ![Einstellungen mit Erklärung](bilder/einstellungen.png) |

Die Bilder zeigen Beispieldaten aus einem simulierten Funkgerät.

## Was du brauchst

| | |
|---|---|
| Funkgerät | TIDRADIO TD-H9 mit eingeschaltetem Bluetooth |
| Handy | iPhone |
| Browser | **Bluefy**, kostenlos im App Store. Safari und Chrome auf dem iPhone können kein Web Bluetooth. |
| Zum Senden | Amateurfunkzulassung und eigenes Rufzeichen |

Andere Browser mit Web Bluetooth, etwa Chrome auf Android oder am Computer, könnten ebenfalls gehen. Getestet ist das nicht.

## Installation

1. Installiere **Bluefy** aus dem App Store.
2. Öffne darin <https://da6nel.github.io/td-h9-app/> und erlaube Bluetooth.
3. Schalte am TD-H9 Bluetooth ein und bleib auf dem normalen Kanalbildschirm.
4. Tippe auf **Verbinden und auslesen** und wähle dein Gerät (`TD-H9-…`).
5. Tippe nach dem ersten Auslesen auf **Sichern** und bewahre die Originalsicherung gut auf.

Sicherung und installierte Pakete merkt sich der Browser je Adresse. Bleib deshalb bei einer Adresse.

### Auf eigenem Webspace

Lade [`td-h9.html`](td-h9.html) herunter und lege die Datei auf deinen Webspace, zum Beispiel per FTP. Mehr Dateien braucht die App nicht. Die Adresse muss mit `https://` beginnen. Zum Aktualisieren ersetzt du die Datei an derselben Stelle.

### So kommen Änderungen ins Gerät

Änderungen werden zuerst nur vorgemerkt. Erst unter **Schreiben** und nach deiner Bestätigung gehen sie ins Funkgerät. Kanalpakete schreibt die App direkt nach „Kanäle übernehmen“, und das Leeren des Kanalspeichers beginnt direkt nach dem Sichern. Geschrieben werden nur die geänderten Stellen, jede wird zurückgelesen, und danach prüft die App den gesamten Speicher.

### APRS einstellen

- Band B auf 144,800 MHz, FM breit
- Rauschsperre auf Stufe 0, sonst werden Pakete abgeschnitten
- Vor jedem Senden prüft die App Band B und schaltet darauf um. Das Gerät bleibt danach auf Band B.

## CSV-Datei

Trennzeichen ist das Semikolon. Die Vorlage bekommst du in der App über **CSV-Vorlage sichern**.

```
Name;Empfang;Senden;Ton Senden;Ton Empfang;Betriebsart
BEISPIEL;145,500;simplex;;;FM schmal
RELAIS;439,025;-7,6;88,5;;FM schmal
NUR RX;156,800;;;;FM breit
```

Namen haben höchstens 8 Zeichen. Bleibt „Senden“ leer, wird es ein reiner Empfangskanal.

## Bitte beachten

- **Senden:** Bei 144–146 und 430–440 MHz legst du Sendekanäle direkt an. Außerhalb davon warnt die App, und du musst jeden Kanal einzeln bestätigen. Im Flugfunk und Seefunk legt sie keine Sendekanäle an. Pakete und CSV-Import werden außerhalb der Amateurfunkbänder immer reine Empfangskanäle. Schon vorhandene Kanäle ändert die App nicht von selbst. Für das Senden bist du selbst verantwortlich.
- **Empfang:** Nicht alles, was sich empfangen lässt, darf man auch abhören. Es gelten die Regeln deines Landes.
- **Kanaldaten:** Relais und Frequenzen können veraltet sein, die sächsische Relaisliste hat den Stand Juli 2022.
- **Auf eigene Gefahr:** Die App schreibt in den Speicher des Funkgeräts. Mach vorher eine Sicherung. Eine Gewährleistung gibt es nicht.
- **Prüfstand:** Am echten Gerät erprobt sind Auslesen, Kanäle und Einstellungen schreiben, das Paket Seefunk sowie APRS-Empfang und -Senden. Das Wiederherstellen einer Sicherung und die neueren Funktionen (weitere Pakete, CSV-Import, Löschen in der Liste, Suchlauf für mehrere Kanäle, Kanalspeicher leeren) sind bisher nur am simulierten Gerät geprüft.

Dies ist ein privates Projekt und steht in keiner Verbindung zu TIDRADIO.

## Datenschutz

Die App selbst lädt nichts nach und schickt keine Daten an einen Server. Öffnest du sie über GitHub Pages, sieht GitHub wie bei jeder Webseite deinen Abruf. Sicherungen und Vormerkungen liegen im Browser auf deinem Handy. Was du per APRS sendest, ist öffentlich.

## Selbst bauen

Der Quelltext liegt in `src/app.html`, die Schrift in `src/schrift/`. Mit Python 3 entsteht daraus die fertige Datei:

```
python3 build.py
```

## Urheber und Lizenz

© 2026 **Daniel Gappel, DA6NEL**

Das Programm steht unter der [MIT-Lizenz](LICENSE): Du darfst es kostenlos nutzen, ändern und weitergeben, auch gewerblich. Bedingung ist, dass der Urheberhinweis und der Lizenztext erhalten bleiben.

Die eingebettete Schrift **DA6NEL Mono** ist davon ausgenommen. Sie darf als Teil der App weitergegeben werden, siehe [`src/schrift/LIZENZ.txt`](src/schrift/LIZENZ.txt).
