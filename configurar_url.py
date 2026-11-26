#!/usr/bin/env python3
"""Configura SEO do site. Uso: python configurar_url.py https://vantuir.site/"""
from pathlib import Path
from urllib.parse import urlsplit, quote
from html import escape
from datetime import date
import sys,re,json
base=Path(__file__).resolve().parent
if len(sys.argv)!=2:
    print('Uso: python configurar_url.py https://dominio-final/')
    sys.exit(1)
url=sys.argv[1].strip()
p=urlsplit(url)
if p.scheme!='https' or not p.netloc or p.query or p.fragment or not p.path.endswith('/'):
    print('Informe uma URL HTTPS pública completa, terminada em /.')
    sys.exit(1)
# Escapa conteúdo para XML e HTML. O usuário deve fornecer a URL pública da raiz real deste site.
url=url.rstrip('/')+'/'
canon=escape(url,quote=True)
mod=date.today().isoformat()
(base/'sitemap.xml').write_text(
    '<?xml version="1.0" encoding="UTF-8"?>\n'
    '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    f'  <url><loc>{escape(url)}</loc><lastmod>{mod}</lastmod></url>\n'
    f'  <url><loc>{escape(url+"faq/")}</loc><lastmod>{mod}</lastmod></url>\n'
    '</urlset>\n',encoding='utf-8')
(base/'robots.txt').write_text(f'User-agent: *\nAllow: /\n\nSitemap: {url}sitemap.xml\n',encoding='utf-8')
for name,loc in (('index.html',url),('faq/index.html',url+'faq/')):
    f=base/name
    data=f.read_text(encoding='utf-8')
    # Remove previously configured tags, independent of attribute order. This makes reruns safe.
    data=re.sub(r'<link\b(?=[^>]*\brel=["\']canonical["\'])[^>]*>\s*','',data,flags=re.I)
    data=re.sub(r'<meta\b(?=[^>]*\bproperty=["\'](?:og:url|og:image)["\'])[^>]*>\s*','',data,flags=re.I)
    extra=(f'<link rel="canonical" href="{escape(loc,quote=True)}">\n'
           f'<meta property="og:url" content="{escape(loc,quote=True)}">\n'
           f'<meta property="og:image" content="{escape(url+"assets/vantuir-logo-oficial.webp",quote=True)}">\n')
    data=data.replace('</title>','</title>\n'+extra,1)
    f.write_text(data,encoding='utf-8')
print('SEO atualizado com sucesso:',url)
