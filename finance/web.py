from urllib.parse import parse_qs

PAGE = """<!doctype html><html lang="uk"><meta charset="utf-8"><title>Finance Tracker</title>
<style>body{{font-family:sans-serif;max-width:720px;margin:2em auto}}td,th{{border:1px solid #ccc;padding:4px 10px}}
table{{border-collapse:collapse}}.error{{color:#b00}}.warning{{color:#a60}}</style>
<h1>Облік фінансів</h1>{messages}
<form method="post" action="/">
<select name="kind"><option value="expense">Витрата</option><option value="income">Дохід</option></select>
<input name="amount" placeholder="Сума, грн">
<input name="category" placeholder="Категорія">
<input name="date" type="date">
<input name="note" placeholder="Примітка">
<button>Додати</button></form>
<table><tr><th>Дата</th><th>Тип</th><th>Категорія</th><th>Сума</th><th>Примітка</th></tr>{rows}</table></html>"""


def create_app(service):
    def app(environ, start_response):
        messages = ""
        if environ["REQUEST_METHOD"] == "POST":
            length = int(environ.get("CONTENT_LENGTH") or 0)
            body = environ["wsgi.input"].read(length).decode("utf-8")
            data = {k: v[0] for k, v in parse_qs(body).items()}
            t, errors, warning = service.add_transaction(data)
            for e in errors:
                messages += "<p class='error'>" + e + "</p>"
            if warning:
                messages += "<p class='warning'>" + warning + "</p>"
        rows = ""
        for t in service.repository.all():
            kind = "Дохід" if t.kind == "income" else "Витрата"
            rows += f"<tr><td>{t.date}</td><td>{kind}</td><td>{t.category}</td><td>{t.amount:.2f}</td><td>{t.note}</td></tr>"
        page = PAGE.format(messages=messages, rows=rows).encode("utf-8")
        start_response("200 OK", [("Content-Type", "text/html; charset=utf-8")])
        return [page]

    return app
