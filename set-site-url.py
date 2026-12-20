#!/usr/bin/env python3
"""Підставляє справжню адресу сайту у index.html, sitemap.xml та robots.txt.
Використання:  python3 set-site-url.py https://username.github.io/repo
"""
import sys, pathlib
if len(sys.argv) != 2 or not sys.argv[1].startswith("http"):
    sys.exit("Вкажіть адресу сайту, наприклад: python3 set-site-url.py https://username.github.io/repo")
url = sys.argv[1].rstrip("/")
for name in ("index.html", "sitemap.xml", "robots.txt"):
    p = pathlib.Path(__file__).with_name(name)
    p.write_text(p.read_text(encoding="utf-8").replace("https://YOUR-SITE-URL", url), encoding="utf-8")
    print("Оновлено", name)
