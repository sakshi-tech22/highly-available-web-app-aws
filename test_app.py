from unittest.mock import patch

from app import app


def test_homepage():
    client = app.test_client()
    response = client.get("/")
    assert response.status_code == 200


def test_health():
    client = app.test_client()
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json["status"] == "healthy"


@patch("app.pymysql.connect")
def test_db_health_success(mock_connect):
    mock_connection = mock_connect.return_value
    mock_cursor = mock_connection.cursor.return_value.__enter__.return_value

    client = app.test_client()

    with patch.dict("os.environ", {
        "DB_HOST": "localhost",
        "DB_USER": "testuser",
        "DB_PASSWORD": "testpassword",
        "DB_NAME": "testdb"
    }):
        response = client.get("/db-health")

    assert response.status_code == 200
    assert response.json["database"] == "connected"
    mock_cursor.execute.assert_called_once_with("SELECT 1")
    mock_connection.close.assert_called_once()


def test_db_health_unavailable():
    client = app.test_client()

    response = client.get("/db-health")

    assert response.status_code == 503
    assert response.json["database"] == "unavailable"


def test_homepage_shows_hostname():
    client = app.test_client()

    with patch("app.socket.gethostname", return_value="test-server"):
        response = client.get("/")

    assert b"test-server" in response.data
