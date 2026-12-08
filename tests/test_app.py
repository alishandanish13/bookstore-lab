from app import app


def test_home_page_loads():
    response = app.test_client().get("/")
    assert response.status_code == 200
    assert b"Campus Bookstore" in response.data


def test_health_endpoint():
    response = app.test_client().get("/health")
    assert response.get_json() == {"status": "ok"}


def test_unknown_book_returns_404():
    assert app.test_client().get("/book/999").status_code == 404
