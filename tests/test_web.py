import io
from urllib.parse import urlencode

import pytest

from finance.repository import Repository
from finance.service import TransactionService
from finance.web import MAX_BODY_BYTES, create_app


@pytest.fixture
def app():
    return create_app(TransactionService(Repository(":memory:")))


def post(app, form, length=None):
    body = urlencode(form).encode()
    environ = {
        "REQUEST_METHOD": "POST",
        "CONTENT_LENGTH": str(length or len(body)),
        "wsgi.input": io.BytesIO(body),
    }
    status = []
    page = b"".join(app(environ, lambda s, headers: status.append(s))).decode()
    return status[0], page


def test_should_escape_html_when_note_contains_script(app):
    # Arrange
    form = {"kind": "expense", "amount": "5", "category": "Інше", "note": "<script>x</script>"}
    # Act
    _, page = post(app, form)
    # Assert
    assert "<script>" not in page and "&lt;script&gt;" in page


def test_should_return_413_when_body_is_too_large(app):
    # Act
    status, _ = post(app, {}, length=MAX_BODY_BYTES + 1)
    # Assert
    assert status.startswith("413")
