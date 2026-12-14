from wsgiref.simple_server import make_server

from finance.repository import Repository
from finance.service import TransactionService
from finance.web import create_app

if __name__ == "__main__":
    app = create_app(TransactionService(Repository("finance.db")))
    print("http://127.0.0.1:8000")
    make_server("127.0.0.1", 8000, app).serve_forever()
