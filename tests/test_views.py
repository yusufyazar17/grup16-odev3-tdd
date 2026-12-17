"""Web (görünüm) testleri: tarayıcı açmadan Django yanıtlarını denetler."""


def get_html(client, query=None):
    response = client.get("/", query or {})
    assert response.status_code == 200
    return response.content.decode("utf-8")


def test_s1_page_heading(client):
    response = client.get("/")

    assert response.status_code == 200
    assert "Öğrenci Sorgulama" in response.content.decode("utf-8")


def test_s1_initial_page_has_search_form(client):
    html = get_html(client)

    assert '<form method="get"' in html
    assert 'id="student-no"' in html
    assert 'name="student_no"' in html
    assert 'type="text"' in html
    assert "required" not in html
    assert 'id="search-button"' in html


def test_s1_initial_page_shows_prompt_message(client):
    html = get_html(client)

    assert 'id="search-message"' in html
    assert "Öğrenci numarası giriniz." in html


def test_s1_initial_page_has_no_result_card(client):
    html = get_html(client)

    assert 'id="student-result"' not in html
