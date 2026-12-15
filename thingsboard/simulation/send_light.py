#!/usr/bin/env python3
"""Envoie des mesures de lumière vers ThingsBoard (HTTP, port 8080 par défaut).
Exemples :
  python send_light.py MON_TOKEN                         # signal simulé, 1 mesure/s
  python send_light.py MON_TOKEN --min 2050 --max 2070   # plage étroite (défi régression)
  python send_light.py MON_TOKEN --file a_light.txt      # rejoue un fichier (1 valeur par ligne)
"""
import argparse, json, math, random, time, urllib.request, urllib.error
def post(url, payload):
    req = urllib.request.Request(
        url, data=json.dumps(payload).encode(),
        headers={"Content-Type": "application/json"}, method="POST")
    with urllib.request.urlopen(req, timeout=5) as r:
        return r.status
def values(args):
    if args.file:                                   # rejeu d'un fichier
        with open(args.file) as f:
            data = [float(l.split()[args.column]) for l in f if l.strip()]
        while True:
            yield from data
    mid, amp = (args.max + args.min) / 2, (args.max - args.min) / 2
    t = 0.0
    while True:                                     # sinusoïde + bruit
        yield mid + amp * math.sin(2 * math.pi * t / args.period) + random.gauss(0, args.noise)
        t += args.interval
def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawTextHelpFormatter)
    ap.add_argument("token", help="Access token du device (Copy access token)")
    ap.add_argument("--host", default="http://localhost:8080")
    ap.add_argument("--key", default="light", help="nom de la clé de télémétrie")
    ap.add_argument("--min", type=float, default=200)
    ap.add_argument("--max", type=float, default=2000)
    ap.add_argument("--period", type=float, default=120, help="période de la sinusoïde (s)")
    ap.add_argument("--noise", type=float, default=30)
    ap.add_argument("--interval", type=float, default=1.0, help="pause entre deux envois (s)")
    ap.add_argument("--count", type=int, default=0, help="nombre d'envois (0 = infini)")
    ap.add_argument("--file", help="fichier à rejouer (1 ligne = 1 mesure)")
    ap.add_argument("--column", type=int, default=0, help="colonne à lire dans --file (0 = première)")
    a = ap.parse_args()
    url = f"{a.host}/api/v1/{a.token}/telemetry"
    n = 0
    for v in values(a):
        try:
            status = post(url, {a.key: round(v, 1)})
            print(f"#{n + 1}  {a.key}={v:7.1f}  -> HTTP {status}")
        except urllib.error.HTTPError as e:
            print(f"Erreur HTTP {e.code} : vérifiez le token et l'URL"); break
        except OSError as e:
            print(f"Connexion impossible : {e}"); break
        n += 1
        if a.count and n >= a.count:
            break
        time.sleep(a.interval)
if __name__ == "__main__":
    main()