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
