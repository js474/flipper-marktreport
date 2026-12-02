"""Fehler-Waechter. Nur harte Fakten aus der GitHub-API, keine Annahmen.
Aufruf: python pipeline/wachter/wachter.py [woche]
Env: GH_READ_TOKEN (optional, noetig fuer private Repos), GITHUB_TOKEN
Keine Nachricht an Johannes. Befunde landen als Zeilen "BEFUND {json}" im Log und als Warnung im Lauf.
Die Claude-Aufgabe "Fehler-Waechter Automationen" liest sie und behebt sie. Exit 0, damit GitHub keine Fehlermail schickt."""
import base64, json, os, sys, urllib.request, urllib.error
from datetime import datetime, timedelta, timezone

REPOS = ["js474/flipper-marktreport", "js474/flipper-linkedin-kommentare", "js474/flipper-reel-remix"]
TOKEN = os.environ.get("GH_READ_TOKEN") or os.environ.get("GITHUB_TOKEN") or ""
NOW = datetime.now(timezone.utc)

def get(path):
    req = urllib.request.Request("https://api.github.com/" + path,
        headers={"Accept": "application/vnd.github+json", **({"Authorization": "Bearer " + TOKEN} if TOKEN else {})})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return r.status, json.load(r)
    except urllib.error.HTTPError as e:
        return e.code, None
    except Exception as e:
        return 0, str(e)

def finding(was, warum, versucht, aktion):
    return {"was": was, "warum": warum, "versucht": versucht, "johannes": aktion}

def status_zeilen(repo):
    """Letzter Lauf je Workflow als Zeile 'STATUS ...'. Beleg dafuer, dass ein frueherer Fehler wieder gruen ist."""
    s, d = get(f"repos/{repo}/actions/runs?per_page=50")
    if s != 200:
        print(f"STATUS {repo} | Läufe nicht lesbar: HTTP {s}")
        return
    neu = {}
    for r in d.get("workflow_runs", []):
        if r.get("path", "").endswith("/wachter.yml") or r["name"] in neu:
            continue
        neu[r["name"]] = r
    for n, r in neu.items():
        print(f"STATUS {repo} | {n} | {r.get('conclusion') or r.get('status')} | {r['created_at']} | {r['event']}")

def pruefe_repo(repo, f):
    s, d = get(f"repos/{repo}")
    if s != 200:
        wo = "GH_READ_TOKEN fehlt" if not os.environ.get("GH_READ_TOKEN") else "GH_READ_TOKEN ohne Zugriff"
        f.append(finding(f"{repo} nicht prüfbar",
            f"GitHub-API antwortet HTTP {s} auf repos/{repo} ({wo}). Bei 404 ist das Repo privat oder der Name falsch.",
            "Abruf mit vorhandenem Token, ohne Ergebnis.",
            "Secret GH_READ_TOKEN in js474/flipper-marktreport anlegen (Fine-grained Token, Expiration: No expiration, Repository access: All repositories, Rechte Actions, Contents, Metadata jeweils Read-only)."))
        return
    # Montags 72 Stunden, damit Fehler von Freitagabend bis Sonntag nicht durchrutschen (Lauf nur Mo bis Fr)
    stunden = 72 if NOW.weekday() == 0 else 24
    since = (NOW - timedelta(hours=stunden)).strftime("%Y-%m-%dT%H:%M:%SZ")
    status_zeilen(repo)
    s, d = get(f"repos/{repo}/actions/runs?status=failure&created=%3E%3D{since}&per_page=20")
    if s != 200:
        f.append(finding(f"{repo}: Workflow-Läufe nicht lesbar", f"HTTP {s} auf actions/runs.", "Abruf, kein Ergebnis.", "Token-Rechte Actions: Read prüfen."))
        return
    for r in d.get("workflow_runs", []):
        if r.get("path", "").endswith("/wachter.yml"):
            continue  # eigener Lauf: den prüft die Claude-Aufgabe über den Laufstatus
        s2, j = get(f"repos/{repo}/actions/runs/{r['id']}/jobs")
        schritte = []
        if s2 == 200:
            for job in j.get("jobs", []):
                for st in job.get("steps", []):
                    if st.get("conclusion") == "failure":
                        schritte.append(f"{job['name']} / {st['name']}")
        f.append(finding(f"{repo}: Workflow '{r['name']}' fehlgeschlagen ({r['event']}, {r['created_at']})",
            "Fehlgeschlagener Schritt: " + ("; ".join(schritte) or "nicht lesbar"),
            "Job-Liste über API gelesen.",
            f"Log öffnen: {r['html_url']}"))

def pruefe_remix(f):
    """Trial-Reels Tagesplanung (seit 13.11.): posted muss Eintraege ab heute enthalten, last_attempt hoechstens 4 Tage alt."""
    s, d = get("repos/js474/flipper-reel-remix/contents/state.json")
    if s != 200:
        return  # Nicht lesbar ist oben schon als Befund gemeldet
    state = json.loads(base64.b64decode(d["content"]))
    heute = NOW.strftime("%Y-%m-%d")
    zukunft = [p for p in state.get("posted", []) if str(p.get("date", "")) >= heute]
    la = str(state.get("last_attempt", ""))
    try:
        alt = (NOW.date() - datetime.fromisoformat(la).date()).days
    except Exception:
        alt = 99
    if not zukunft or alt > 4:
        f.append(finding(f"Trial-Reels ab {heute} nicht eingeplant",
            f"state.json: last_attempt={la}, Einträge ab heute in posted: {len(zukunft)}.",
            "state.json gelesen.",
            "Aufgabe Trial-Reels Tagesplanung (trig_01WsDP9kKf7CzSt5KpvyAFk9) einmal nachstarten."))

def selbstpruefung(f):
    """Woechentlich: prueft, ob der Waechter selbst alles erreicht, was er braucht."""
    for name in ["GH_READ_TOKEN"]:
        if not os.environ.get(name):
            f.append(finding(f"Wächter unvollständig: Secret {name} fehlt",
                f"Umgebungsvariable {name} ist im Lauf leer.",
                "Prüfung im wöchentlichen Selbsttest.",
                f"In js474/flipper-marktreport unter Settings, Secrets and variables, Actions das Secret {name} anlegen."))
    s, d = get("repos/js474/flipper-marktreport/actions/workflows/wachter.yml/runs?per_page=7")
    if s == 200:
        rot = [r for r in d.get("workflow_runs", []) if r.get("conclusion") == "failure"]
        print(f"Selbsttest: {len(d.get('workflow_runs', []))} Läufe, davon {len(rot)} mit Befund.")

def alle_repos():
    """Mit GH_READ_TOKEN: alle eigenen Repos von js474 (auch neue). Ohne: feste Liste."""
    if not os.environ.get("GH_READ_TOKEN"):
        return REPOS
    repos, seite = [], 1
    while True:
        s, d = get(f"user/repos?affiliation=owner&per_page=100&page={seite}")
        if s != 200 or not d:
            break
        repos += [r["full_name"] for r in d if not r.get("archived")]
        if len(d) < 100:
            break
        seite += 1
    return repos or REPOS

def main():
    f = []
    repos = alle_repos()
    print(f"Geprüft: {len(repos)} Repos: " + ", ".join(repos))
    for r in repos:
        pruefe_repo(r, f)
    pruefe_remix(f)
    if "woche" in sys.argv:
        selbstpruefung(f)
    if not f:
        print("Keine Befunde.")
        return 0
    for x in f:
        print("BEFUND " + json.dumps(x, ensure_ascii=False))
        print("::warning::" + x["was"])
    return 0

if __name__ == "__main__":
    sys.exit(main())
