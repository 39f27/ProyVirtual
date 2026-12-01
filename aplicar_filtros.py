from pathlib import Path
import jinja2

src_path = Path.home() / "Proyectos/Proyecto/respaldos_proyvirtual/bloque_filtros_index.html"

raw = src_path.read_bytes()
for enc in ("utf-8", "cp1252", "latin-1"):
    try:
        src = raw.decode(enc)
        print(f"Leido bloque_filtros_index.html usando {enc}")
        break
    except UnicodeDecodeError:
        continue
else:
    src = raw.decode("utf-8", errors="replace")
    print("leido bloque_filtros_index.html con remplazo de caracteres") 

css_block = src.split("<style_bloque_filtros>")[1].split("</style_bloque_filtros>")[0].strip()
html_block = src.split("</style_bloque_filtros>")[1].strip()

idx_path = Path("templates/index.html")
html = idx_path.read_text(encoding="utf-8")

css_anchor = ".btn-add:active {"
assert css_anchor in html, "No se encontro .btn-add:active en templates/index.html"
pos_end_brace = html.find("}", html.find(css_anchor)) + 1
html = html[:pos_end_brace] + "\n\n      " + css_block + html[pos_end_brace:]

html_anchor = "<!-- Tabla de Contenido -->"
assert html_anchor in html, "No se encontro <!-- Tablas de contenido --> en templates/index.html"
html = html.replace(html_anchor, html_block + "\n\n     " + html_anchor, 1)

idx_path.write_text(html, encoding="utf-8")

env = jinja2.Environment(loader=jinja2.FileSystemLoader("templates"))
env.get_template("index.html")
print("OK: bloque aplicado y templates/index.html compila sin errores en jinja2")
