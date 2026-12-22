from pathlib import Path
from datetime import datetime
import shutil
import json
import re

BASE = "https://ravc1717.github.io/RodrigoValdezWeb/"
html_file = Path("index.html")

if not html_file.exists():
    raise SystemExit("ERROR: No se encontro index.html")

html = html_file.read_text(encoding="utf-8")

if not re.search(r"<head\b[^>]*>", html, re.I):
    raise SystemExit("ERROR: No se encontro HEAD")

if not re.search(r"</head\s*>", html, re.I):
    raise SystemExit("ERROR: No se encontro cierre HEAD")

# Copia de seguridad
fecha = datetime.now().strftime("%Y%m%d_%H%M%S")
shutil.copy2(html_file, f"index.html.bak_{fecha}")

# Eliminar metadatos SEO anteriores para evitar duplicados
html = re.sub(
    r'<meta\s+name=["\']description["\'][^>]*>',
    "",
    html,
    flags=re.I
)

html = re.sub(
    r'<link\s+rel=["\']canonical["\'][^>]*>',
    "",
    html,
    flags=re.I
)

html = re.sub(
    r'<title>.*?</title>',
    "",
    html,
    count=1,
    flags=re.I | re.S
)

# Datos estructurados
persona = {
    "@context": "https://schema.org",
    "@type": "Person",
    "name": "Rodrigo Augusto Valdez Campos",
    "alternateName": "Rodrigo Valdez",
    "url": BASE,
    "image": BASE + "images/Rodrigo_Valdez1.jpeg",
    "description": (
        "Estudiante de Ingeniería en Ciencias de la Computación "
        "y desarrollador de software en El Salvador."
    ),
    "knowsAbout": [
        "Java",
        "Spring Boot",
        "PHP",
        "Laravel",
        "Python",
        "MySQL",
        "MariaDB",
        "Docker",
        "Desarrollo de software"
    ],
    "sameAs": [
        "https://github.com/ravc1717"
    ]
}

seo = """
<title>Rodrigo Augusto Valdez Campos | Desarrollador de Software</title>

<meta name="description"
content="Portafolio profesional de Rodrigo Augusto Valdez Campos, desarrollador de software en San Salvador, El Salvador. Proyectos con Java, Spring Boot, Laravel, Python y MySQL.">

<meta name="robots" content="index, follow">

<link rel="canonical"
href="https://ravc1717.github.io/RodrigoValdezWeb/">

<meta property="og:type" content="website">
<meta property="og:locale" content="es_SV">
<meta property="og:title"
content="Rodrigo Valdez | Desarrollo de Software">
<meta property="og:description"
content="Conoce los proyectos, tecnologías y perfil profesional de Rodrigo Augusto Valdez Campos.">
<meta property="og:url"
content="https://ravc1717.github.io/RodrigoValdezWeb/">
<meta property="og:image"
content="https://ravc1717.github.io/RodrigoValdezWeb/images/Rodrigo_Valdez2.jpeg">

<meta name="twitter:card" content="summary_large_image">
"""

seo += '\n<script type="application/ld+json">\n'
seo += json.dumps(persona, ensure_ascii=False, indent=2)
seo += '\n</script>\n'

html = re.sub(
    r"</head\s*>",
    lambda _: seo + "\n</head>",
    html,
    count=1,
    flags=re.I
)

html_file.write_text(html, encoding="utf-8")

# Sitemap
Path("sitemap.xml").write_text(
    '<?xml version="1.0" encoding="UTF-8"?>\n'
    '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    '  <url>\n'
    f'    <loc>{BASE}</loc>\n'
    '  </url>\n'
    '</urlset>\n',
    encoding="utf-8"
)

# Robots
Path("robots.txt").write_text(
    "User-agent: *\n"
    "Allow: /\n\n"
    f"Sitemap: {BASE}sitemap.xml\n",
    encoding="utf-8"
)

print("====================================")
print("SEO CONFIGURADO CORRECTAMENTE")
print("====================================")
print("Nombre: Rodrigo Augusto Valdez Campos")
print("Titulo profesional: configurado")
print("Descripcion SEO: configurada")
print("Datos estructurados: configurados")
print("Sitemap: creado")
print("Robots.txt: creado")
print("Copia de seguridad: creada")
