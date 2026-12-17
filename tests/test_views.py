"""Web (görünüm) testleri: tarayıcı açmadan Django yanıtlarını denetler."""


import re


def get_html(client, query=None):
    response = client.get("/", query or {})
    assert response.status_code == 200
    return response.content.decode("utf-8")


def element_text(html, element_id):
    """id değerine sahip öğenin iç metnini döndürür (yoksa None)."""
    match = re.search(r'id="%s"[^>]*>\s*(.*?)\s*</' % element_id, html, re.S)
    return match.group(1) if match else None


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


def test_s2_known_number_shows_result_card(client):
    html = get_html(client, {"student_no": "20260001"})

    assert 'id="student-result"' in html
    assert element_text(html, "result-student-no") == "20260001"
    assert element_text(html, "result-full-name") == "Ada Deniz"
    assert element_text(html, "search-message") == "Öğrenci bulundu."


def test_s3_second_student_is_not_pinned_to_first_record(client):
    html = get_html(client, {"student_no": "20260002"})

    assert element_text(html, "result-student-no") == "20260002"
    assert element_text(html, "result-full-name") == "Ege Kaya"
    assert "Ada Deniz" not in html


def test_s4_unknown_number_shows_not_found_without_card(client):
    html = get_html(client, {"student_no": "99999999"})

    assert element_text(html, "search-message") == "Öğrenci bulunamadı."
    assert 'id="student-result"' not in html


def test_s6_empty_query_shows_prompt_without_card(client):
    html = get_html(client, {"student_no": ""})

    assert element_text(html, "search-message") == "Öğrenci numarası giriniz."
    assert 'id="student-result"' not in html


def test_e1_surrounding_spaces_are_ignored(client):
    html = get_html(client, {"student_no": "  20260001  "})

    assert element_text(html, "result-full-name") == "Ada Deniz"
    assert element_text(html, "search-message") == "Öğrenci bulundu."


def test_e1_only_spaces_is_treated_as_empty_query(client):
    html = get_html(client, {"student_no": "   "})

    assert element_text(html, "search-message") == "Öğrenci numarası giriniz."
    assert 'id="student-result"' not in html


def test_e1_inner_spaces_still_do_not_match(client):
    html = get_html(client, {"student_no": "2026 0001"})

    assert element_text(html, "search-message") == "Öğrenci bulunamadı."
    assert 'id="student-result"' not in html
