# Korrekturen für geplante Claude-Aufgaben

Der Fehler-Wächter kann Prompts geplanter Aufgaben in seinen eigenen Läufen nicht ändern (update_trigger wird dort abgelehnt). Deshalb liest jede Aufgabe zu Beginn ihre Korrekturdatei:

    https://raw.githubusercontent.com/js474/flipper-marktreport/main/pipeline/wachter/korrekturen/<trigger_id>.md

Lesezeile für den Prompt (einmalig von Johannes in einem Chat einzubauen):

    KORREKTUREN: Lies vor allem anderen https://raw.githubusercontent.com/js474/flipper-marktreport/main/pipeline/wachter/korrekturen/<trigger_id>.md (gh api repos/js474/flipper-marktreport/contents/pipeline/wachter/korrekturen/<trigger_id>.md, Header Accept: application/vnd.github.raw). Gibt es die Datei, gehen ihre Regeln diesem Prompt vor. 404 heißt: keine Korrekturen.

Format jeder Datei: je Korrektur ein Abschnitt mit Datum, Beleg (Fehlertext, Lauf, Sheet-Zeile), Regel. Erledigte Korrekturen bleiben stehen, bis Johannes sie in den Prompt übernommen hat.

## Aufgaben mit Lesezeile
Stand 18.12.2026, geprüft per list_triggers:
- Mit Lesezeile: trig_01VjTYqxffsrVUd1N5fcw4qQ, trig_013Z48QFg6m2awZL7JuySh7B, trig_01PwhD9AQePwzPKKng96mc82
- Ohne Lesezeile: trig_01QwFz2GtDts1ZEW8UkMqND6 (Fehler-Wächter Automationen, liest SELBSTHEILUNG.md deshalb nicht), trig_01WsDP9kKf7CzSt5KpvyAFk9 (Trial-Reels Planung)
