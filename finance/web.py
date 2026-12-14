from html import escape
from urllib.parse import parse_qs

MAX_BODY_BYTES = 10_000
KIND_LABELS = {"income": "Дохід", "expense": "Витрата"}
HTML_HEADERS = [("Content-Type", "text/html; charset=utf-8")]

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


def read_form(environ, length):
    body = environ["wsgi.input"].read(length).decode("utf-8")
    return {name: values[0] for name, values in parse_qs(body).items()}


def render_message(css_class, text):
    return f"<p class='{css_class}'>{escape(text)}</p>"


def render_row(t):
    cells = (t.date, KIND_LABELS[t.kind], t.category, f"{t.amount:.2f}", t.note)
    return "<tr>" + "".join(f"<td>{escape(cell)}</td>" for cell in cells) + "</tr>"


def render_page(transactions, errors=(), warning=None):
    messages = "".join(render_message("error", e) for e in errors)
    if warning:
        messages += render_message("warning", warning)
    rows = "".join(render_row(t) for t in transactions)
    return PAGE.format(messages=messages, rows=rows).encode("utf-8")


def create_app(service):
    def app(environ, start_response):
        errors, warning = [], None
        if environ["REQUEST_METHOD"] == "POST":
            length = int(environ.get("CONTENT_LENGTH") or 0)
            if length > MAX_BODY_BYTES:
                start_response("413 Content Too Large", [("Content-Type", "text/plain")])
                return [b"Request too large"]
            _, errors, warning = service.add_transaction(read_form(environ, length))
        page = render_page(service.history(), errors, warning)
        start_response("200 OK", HTML_HEADERS)
        return [page]

    return app
