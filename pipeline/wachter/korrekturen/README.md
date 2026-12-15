# Korrekturen für geplante Claude-Aufgaben

Der Fehler-Wächter kann Prompts geplanter Aufgaben in seinen eigenen Läufen nicht ändern (update_trigger wird dort abgelehnt). Deshalb liest jede Aufgabe zu Beginn ihre Korrekturdatei:

    https://raw.githubusercontent.com/js474/flipper-marktreport/main/pipeline/wachter/korrekturen/<trigger_id>.md

Lesezeile für den Prompt (einmalig von Johannes in einem Chat einzubauen):

    KORREKTUREN: Lies vor allem anderen https://raw.githubusercontent.com/js474/flipper-marktreport/main/pipeline/wachter/korrekturen/<trigger_id>.md (gh api repos/js474/flipper-marktreport/contents/pipeline/wachter/korrekturen/<trigger_id>.md, Header Accept: application/vnd.github.raw). Gibt es die Datei, gehen ihre Regeln diesem Prompt vor. 404 heißt: keine Korrekturen.

Format jeder Datei: je Korrektur ein Abschnitt mit Datum, Beleg (Fehlertext, Lauf, Sheet-Zeile), Regel. Erledigte Korrekturen bleiben stehen, bis Johannes sie in den Prompt übernommen hat.

## Aufgaben mit Lesezeile
(noch keine, Stand 15.12.2026)
