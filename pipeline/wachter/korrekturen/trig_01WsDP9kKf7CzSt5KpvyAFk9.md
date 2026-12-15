# Korrekturen: Flipper · Instagram: Trial-Reels Planung

## 15.12.2026: Höchstens 4 Trial Reels pro Tag
Beleg: Metricool 13.12.2026: 4 Trial Reels PUBLISHED (11:00, 12:00, 15:00, 17:00), 18:00, 19:00, 20:00 ERROR "You reached maximum number of trial reels that is allowed to be published by Content Publishing API." 14.12.2026: 18:00 und 19:00 ERROR mit gleichem Text. Sheet Fehler, Zeile 13.12.2026 "Trial-Reels Planung".
Regel:
1. Schritt 0: In state.json slots.max_trials auf 4 setzen (plan.py liest den Wert, Zeile 71), in docs/TAGESPLANUNG.md "höchstens 8 Trial Reels pro Tag" auf 4 ändern, committen, pushen.
2. Ziel je Tag: höchstens 4 TRIAL_REEL inklusive Feed-Trial (3 Remix-Slots). Alle Angaben "7" oder "8 Trials" im Prompt gelten nicht mehr.
3. Schritt 1: Liegen an HEUTE bis TAG3 mehr als 4 TRIAL_REEL mit draft false und Status PENDING, die überzähligen Remix-Trials mit den spätesten Slots per updateScheduledPost auf draft true setzen (vollen Inhalt mitschicken) und aus state.json posted entfernen. Feed-Trial nie anfassen.
4. Schritt 4a: Trials mit Status ERROR zählen als nicht gelaufen.
5. Schritt 5: HEUTE und die zwei Vortage auf TRIAL_REEL mit Status ERROR prüfen. Limit-Text gefunden: Zeile ins Sheet, Quelle "Trial-Reels Planung", Meldung "Instagram-Limit trotz max_trials 4".
