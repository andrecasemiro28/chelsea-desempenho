"""Coleta dados do Chelsea na API do Fantasy Premier League e gera data.json.

Uso: python fetch_data.py  (sem dependências além da biblioteca padrão)
"""
import json
import os
import re
import unicodedata
import time
import urllib.request

BASE = "https://fantasy.premierleague.com/api"
TEAM_NAME = "Chelsea"
POS = {1: "GK", 2: "DEF", 3: "MID", 4: "FWD"}

# Campos por jogo que o app usa
MATCH_FIELDS = [
    "minutes", "goals_scored", "assists", "clean_sheets", "goals_conceded",
    "saves", "yellow_cards", "red_cards", "bonus", "bps", "total_points",
    "expected_goals", "expected_assists", "expected_goal_involvements",
    "expected_goals_conceded", "influence", "creativity", "threat", "ict_index",
    "tackles", "recoveries", "clearances_blocks_interceptions",
    "defensive_contribution", "starts", "penalties_saved",
]


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def slugify(name):
    """Nome do arquivo de foto: 'João Pedro' -> 'joao-pedro'."""
    n = unicodedata.normalize("NFKD", name).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", n.lower()).strip("-")


def num(v):
    try:
        return float(v)
    except (TypeError, ValueError):
        return 0.0


def main():
    boot = get(f"{BASE}/bootstrap-static/")
    teams = {t["id"]: t for t in boot["teams"]}
    team = next(t for t in boot["teams"] if t["name"] == TEAM_NAME)
    fixtures = {f["id"]: f for f in get(f"{BASE}/fixtures/")}

    players = []
    for el in boot["elements"]:
        if el["team"] != team["id"]:
            continue
        hist = get(f"{BASE}/element-summary/{el['id']}/")["history"]
        time.sleep(0.2)
        matches = []
        for h in hist:
            fx = fixtures.get(h["fixture"], {})
            # histórico inclui jogos por clubes anteriores: manter só jogos do Chelsea
            if team["id"] not in (fx.get("team_h"), fx.get("team_a")):
                continue
            hs, as_ = h.get("team_h_score"), h.get("team_a_score")
            gf, ga = (hs, as_) if h["was_home"] else (as_, hs)
            m = {k: num(h.get(k)) for k in MATCH_FIELDS}
            m.update({
                "gw": h["round"],
                "opp": teams[h["opponent_team"]]["short_name"],
                "home": h["was_home"],
                "gf": gf,
                "ga": ga,
                "date": h["kickoff_time"][:10],
            })
            matches.append(m)
        if not any(m["minutes"] > 0 for m in matches):
            continue
        players.append({
            "id": el["id"],
            "name": el["web_name"],
            "full": f"{el['first_name']} {el['second_name']}",
            "pos": POS[el["element_type"]],
            "number": el.get("squad_number"),
            "slug": slugify(el["web_name"]),
            "photo": el["photo"].replace(".jpg", ""),
            "matches": matches,
        })

    # Fotos opcionais: img/jogadores/<slug>.png|jpg|jpeg|webp
    photo_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "img", "jogadores")
    files = os.listdir(photo_dir) if os.path.isdir(photo_dir) else []
    for p in players:
        match = [f for f in files if os.path.splitext(f)[0].lower() == p["slug"]]
        p["photo"] = f"img/jogadores/{match[0]}" if match else None
    found = sum(1 for p in players if p["photo"])

    gws = [m["gw"] for p in players for m in p["matches"]]
    out = {
        "team": team["name"],
        "season": "2026/27",
        "last_gw": max(gws) if gws else 0,
        "updated": time.strftime("%Y-%m-%d"),
        "players": players,
    }
    # Se nada mudou desde a última coleta, mantém o arquivo como está
    if os.path.exists("data.json"):
        with open("data.json", encoding="utf-8") as f:
            old = json.load(f)
        if old.get("players") == players and old.get("last_gw") == out["last_gw"]:
            print("Sem dados novos.")
            return
    with open("data.json", "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False)
    print(f"{len(players)} jogadores, até a rodada {out['last_gw']} · {found} com foto")


if __name__ == "__main__":
    main()
