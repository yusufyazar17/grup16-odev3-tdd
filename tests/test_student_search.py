"""find_student için birim testleri (senaryo sırasıyla)."""
from student_data import STUDENTS
from student_search import find_student


def test_s2_finds_ada_deniz_by_exact_number():
    result = find_student(STUDENTS, "20260001")

    assert result == {"student_no": "20260001", "full_name": "Ada Deniz"}


def test_s3_finds_ege_kaya_by_exact_number():
    result = find_student(STUDENTS, "20260002")

    assert result == {"student_no": "20260002", "full_name": "Ege Kaya"}


def test_s3_result_does_not_depend_on_record_position():
    reordered = list(reversed(STUDENTS))

    assert find_student(reordered, "20260002")["full_name"] == "Ege Kaya"
    assert find_student(reordered, "20260001")["full_name"] == "Ada Deniz"


def test_s3_leading_zero_number_is_kept():
    result = find_student(STUDENTS, "02026004")

    assert result == {"student_no": "02026004", "full_name": "Oğuz Eren"}


def test_s4_unknown_number_returns_none():
    assert find_student(STUDENTS, "99999999") is None


def test_s5_partial_number_does_not_match():
    assert find_student(STUDENTS, "2026") is None


def test_s5_prefix_suffix_and_substring_do_not_match():
    for partial in ("202600", "0001", "026000", "2026000"):
        assert find_student(STUDENTS, partial) is None


def test_s5_leading_zero_is_significant():
    assert find_student(STUDENTS, "2026004") is None


def test_s6_empty_query_returns_none():
    assert find_student(STUDENTS, "") is None


def test_s8_query_does_not_change_source_records_or_order():
    source = [dict(student) for student in STUDENTS]
    snapshot = [dict(student) for student in source]

    find_student(source, "20260002")
    find_student(source, "99999999")
    find_student(source, "")

    assert source == snapshot


def test_s8_repeated_query_gives_same_result():
    first = find_student(STUDENTS, "20260003")
    second = find_student(STUDENTS, "20260003")

    assert first == second == {"student_no": "20260003", "full_name": "İpek Şen"}
    assert find_student(STUDENTS, "99999999") is None
    assert find_student(STUDENTS, "99999999") is None


def test_s8_module_level_students_are_unchanged_after_queries():
    before = [dict(student) for student in STUDENTS]

    for number in ("20260001", "2026", "", "99999999", "02026004"):
        find_student(STUDENTS, number)

    assert STUDENTS == before
    assert [s["student_no"] for s in STUDENTS] == ["20260001", "20260002", "20260003", "02026004"]
