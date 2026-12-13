#!/usr/bin/env python3
"""Lit les annonces récentes de graphiste.com (flux Atom public) et extrait leurs détails.

Usage : python3 annonces.py [--jours N] [--max N]
Sortie : JSON sur la sortie standard (une entrée par annonce).
Lecture raisonnable : une requête pour le flux, puis une par annonce retenue, espacées d'une seconde.
"""
import argparse, html, json, re, sys, time, urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timedelta, timezone

BASE = "https://graphiste.com"
UA = "Mozilla/5.0 (portfolio-veille-annonces)"
NS = {"a": "http://www.w3.org/2005/Atom"}
CHAMPS = ["Style de création souhaité", "Destination prévue pour la création", "Délai demandé",
          "Profil client", "Budget approximatif"]


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=25) as r:
        return r.read().decode("utf-8", "replace")


def texte(h):
    h = re.sub(r"<script.*?</script>|<style.*?</style>", "", h, flags=re.S)
    t = html.unescape(re.sub(r"<[^>]+>", "\n", h))
    return [l.strip() for l in t.split("\n") if l.strip()]


def details(url):
    lignes = texte(get(url))
    d = {}
    for i, l in enumerate(lignes):
        for c in CHAMPS:
            if l.startswith(c):
                v = l.split(":", 1)[1].strip() if ":" in l else ""
                # la valeur peut continuer sur les lignes suivantes (liens coupés)
                j = i + 1
                while j < len(lignes) and not any(lignes[j].startswith(x) for x in CHAMPS) and len(v) < 400 \
                        and not re.match(r"(Designer|Graphiste|Illustrat|\d{5}|\d+ vues)", lignes[j]) and "freelance" not in lignes[j]:
                    v += " " + lignes[j]; j += 1
                d[c] = v.strip()
        m = re.match(r"(\d+) vues", l)
        if m: d["vues"] = int(m.group(1))
        m = re.match(r"(\d+) propositions?", l)
        if m: d["propositions"] = int(m.group(1))
        if l.startswith("Annonces ") and "categorie" not in d and l != "Annonces":
            d["categorie"] = l.replace("Annonces ", "", 1)
        if re.match(r"\d{5}, ", l): d["lieu"] = l
    return d


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--jours", type=float, default=3)
    ap.add_argument("--max", type=int, default=25)
    a = ap.parse_args()
    root = ET.fromstring(get(BASE + "/projects.atom"))
    limite = datetime.now(timezone.utc) - timedelta(days=a.jours)
    out = []
    for e in root.findall("a:entry", NS)[: a.max]:
        date = datetime.fromisoformat(e.find("a:updated", NS).text)
        if date < limite:
            continue
        lien = e.find("a:link", NS).get("href")
        c = e.find("a:content", NS)
        desc = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", html.unescape(c.text or ""))).strip() if c is not None else ""
        item = {"titre": e.find("a:title", NS).text.strip(), "lien": lien, "date": date.isoformat(), "description": desc}
        try:
            item.update(details(lien)); time.sleep(1)
        except Exception as ex:
            item["erreur_details"] = str(ex)
        out.append(item)
    json.dump(out, sys.stdout, ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
