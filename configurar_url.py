#!/usr/bin/env python3
"""Uso: python configurar_url.py https://seuusuario.github.io/seurepo/"""
from pathlib import Path
from urllib.parse import urlsplit
import sys,re
base=Path(__file__).resolve().parent
placeholder='https://SEU-USUARIO.github.io/SEU-REPOSITORIO/'
if len(sys.argv)!=2:
 print('Uso: python configurar_url.py https://SEU-USUARIO.github.io/SEU-REPOSITORIO/')
 sys.exit(1)
url=sys.argv[1].strip()
p=urlsplit(url)
if p.scheme!='https' or not p.netloc or p.query or p.fragment or not p.path.endswith('/'):
 print('Informe uma URL HTTPS completa, terminada em /. Exemplo: https://usuario.github.io/repositorio/')
 sys.exit(1)
(base/'sitemap.xml').write_text(
 f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n  <url><loc>{url}</loc><lastmod>2026-11-26</lastmod></url>\n  <url><loc>{url}faq/</loc><lastmod>2026-11-26</lastmod></url>\n</urlset>\n', encoding='utf-8')
(base/'robots.txt').write_text(f'User-agent: *\nAllow: /\n\nSitemap: {url}sitemap.xml\n', encoding='utf-8')
for name,target in (('index.html',url),('faq/index.html',url+'faq/')):
 file=base/name
 data=file.read_text(encoding='utf-8')
 data=re.sub(r'<link rel="canonical" href="[^"]*">\s*','',data)
 data=re.sub(r'<meta property="og:url" content="[^"]*">\s*','',data)
 data=re.sub(r'<meta property="og:image" content="[^"]*">\s*','',data)
 addition=f'<link rel="canonical" href="{target}">\n<meta property="og:url" content="{target}">\n<meta property="og:image" content="{url}assets/vantuir-logo-oficial.webp">\n'
 data=data.replace('</title>','</title>\n'+addition,1)
 file.write_text(data,encoding='utf-8')
print('SEO configurado para',url)
print('Páginas:',url,'e',url+'faq/')
