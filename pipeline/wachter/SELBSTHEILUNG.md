# Selbstheilung (Fehler-Wächter)

Auftrag von Johannes (15.12.2026): Fehler in #kunden_automationen und in allen anderen Quellen nicht nur notieren, sondern beim Verursacher beheben. Der Wächter liest diese Datei zu Beginn jedes Laufs. Sie hat Vorrang vor älteren Regeln im Prompt, nicht vor den Grenzen unten.

## Ablauf pro Fehler
1. Verursacher bestimmen: Tabelle unten. Unbekannte Meldung: Make-Szenarien des Teams 296468 mit Slack-Modul an C0CETG1NMV0 per scenarios_get durchsuchen (Textanfang der Meldung im Blueprint) und list_triggers-Prompts nach Stichworten der Meldung durchsuchen. Fund in die Tabelle unten eintragen (Commit [skip ci]).
2. Datenfehler (ein Kunde, ein Beleg): wie bisher beheben (Prompt Schritt 7 und 9).
3. Ursache im Verursacher (Logik, Limit, Filter, Prompt): selbst beheben.
   - Claude-Aufgabe: Korrektur in `korrekturen/<trigger_id>.md` schreiben (Format siehe korrekturen/README.md), committen, pushen [skip ci]. Zusätzlich update_trigger versuchen. Wird update_trigger abgelehnt, reicht die Korrekturdatei, sofern der Prompt der Aufgabe die Lesezeile hat (Liste in korrekturen/README.md). Fehlt die Lesezeile: Status Johannes, Aktion "Lesezeile einbauen".
   - Make-Szenario: scenarios_get, Blueprint als `make-backup/<id>-<JJJJ-MM-TT>.json` committen [skip ci], kleinste nötige Änderung, validate_blueprint_schema, scenarios_update. Danach nächsten Lauf prüfen (executions_list). Schlägt er fehl: Backup zurückspielen, Status Johannes.
   - Repo-Code (flipper-marktreport): wie Prompt Schritt 3.
4. Prüfen, ob der Fehler beim nächsten Lauf des Verursachers weg ist. Erst dann Status erledigt. Bis dahin Status offen mit Notiz "Fix <Commit>, Prüfung am <Datum>".
5. Gleicher Fehler nach Fix erneut: zweiter, anderer Weg. Nach drei belegten Fehlversuchen Status Johannes.

## Grenzen (nie selbst ändern)
Preise, Coupons, Stripe-Objekte, Abonnentendaten, Kundenmail-Texte, Zahlungs- und Sperrlogik für 1:1 (Abbuchung, Rücklastschrift, Sperre), Löschen von Szenarien, Aufgaben oder Daten. Kein Fix, der Mails an Kunden auslöst. Kein scenarios_run bei Szenarien, die Kunden anschreiben oder Stripe ändern.

## Verursacher #kunden_automationen (C0CETG1NMV0)
| Meldung beginnt mit | Verursacher |
|---|---|
| :x: *Bezahlte Verlängerung ... nicht durchgeführt*, Angebot verschickt/gestoppt, Kein Angebot verschickt, Beendigung/Kündigung prüfen, Nicht gekündigt, Nicht beendet, Nichts gestoppt | Make 10097789 PF: 1:1 & bezahlte Verlängerung, Slack-Aktionen |
| :warning: *Endrechnung Option B nicht an Buchhaltung gesendet* | Make 10101477 PF: 1:1 Option B, Endrechnung an Buchhaltung |
| :telephone_receiver: *Kein Kauf nach Angebot*, :bar_chart: *Statusmail Option B* | Make 10097807 PF: 1:1-Verlängerung, Lauf alle 2 Tage |
| :rotating_light: *1:1-Buchung ... nicht freigeschaltet*, :warning: *1:1-Folgezahlung ohne eindeutigen Close-Lead*, :x: *Digitale Verlängerung nicht eingetragen*, :warning: *Partner-ID fehlt in Close*, :lock: *1:1 gesperrt*, :warning: *... Abbuchung ... fehlgeschlagen* | Make 10097799 PF: 1:1-Verlängerung, Stripe-Ereignisse |
| :x: *Kunden-Akte nicht erstellt* | Make 10061556 PF: Kunden-Akte per Slack |
| :x: *Pause/Verlängerung <ID> nicht durchgeführt*, Pause/Verlängerung mit :x: Asana oder Close | Make 9949901 PF: Verlängerung per Slack |
| :x: *LearningSuite-Zugang nicht verlängert* | Make 10338888 PF: Digital-Abo, LearningSuite-Abgleich (Blueprint hat seit 13.12. kein Slack-Modul mehr) und Claude-Aufgabe trig_01VjTYqxffsrVUd1N5fcw4qQ (repariert dabo_offen am 1. und 10.) |

Claude-Aufgaben, die in Kunden-Systeme schreiben: trig_01VjTYqxffsrVUd1N5fcw4qQ (LS-Abgleich), trig_012RkSsjrdw3yV4MQeNsAuKL (Stripe Zahlungserinnerung, Mails an Kunden: nur Prompt-Korrekturen, nie Mailtexte).
