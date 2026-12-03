ruta = "templates/index.html"
html = open(ruta, "r", encoding="utf-8", errors="ignore").read()

barra = (
    '<form method="get" action="/">'
    '<input type="text" name="q" value="{{ request.args.get(\'q\', \'\') }}" placeholder="Buscar codigo o unidad">'
    '<select name="semestre">'
    '<option value="">Todos</option>'
    '<option value="1" {% if request.args.get(\'semestre\')==\'1\' %}selected{% endif %}>1</option>'
    '<option value="9" {% if request.args.get(\'semestre\')==\'9\' %}selected{% endif %}>9</option>'
    '</select>'
    '<select name="estado">'
    '<option value="">Todos</option>'
    '<option value="En Revisión" {% if request.args.get(\'estado\')==\'En Revisión\' %}selected{% endif %}>En Revisión</option>'
    '<option value="Reenviado" {% if request.args.get(\'estado\')==\'Reenviado\' %}selected{% endif %}>Reenviado</option>'
    '<option value="Aprobado" {% if request.args.get(\'estado\')==\'Aprobado\' %}selected{% endif %}>Aprobado</option>'
    '</select>'
    '<button type="submit">Filtrar</button>'
    '<a href="/">Limpiar</a>'
    '</form>\n'
)

if "<table" in html:
    html = html.replace("<table", barra + "<table", 1)
else:
    html = html + "\n" + barra

open(ruta, "w", encoding="utf-8").write(html)
print("OK: filtros agregados en templates/index.html")