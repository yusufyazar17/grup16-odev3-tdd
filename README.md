# Ödev 3 — Test Sürüşlü Geliştirme: Öğrenci Sorgulama (Grup 16)

Django ile yazılmış küçük bir öğrenci sorgulama prototipi. `GET /?student_no=...` ile öğrenci numarası tam eşleşmeyle aranır. Senaryolar S1–S8 ve ek senaryo E1 (numaranın çevresindeki boşlukları yok sayma) RED–GREEN döngüsüyle geliştirilmiştir. Commit geçmişi ve test sonuçları `rapor.pdf` içindedir.

Depo: https://github.com/yusufyazar17/grup16-odev3-tdd

## Kurulum

Python 3.11 veya üstü ve Google Chrome gerekir.

    python3 -m venv .venv
    source .venv/bin/activate
    python -m pip install -r requirements.txt

## Testleri çalıştırma

Birim ve web testleri (tarayıcı gerekmez):

    python -m pytest -m "not browser" -v

Tüm testler (Selenium dahil). Önce ayrı bir terminalde sunucuyu başlatın:

    python manage.py runserver 127.0.0.1:8000

Sonra ikinci terminalde:

    python -m pytest -v

Selenium testleri Chrome ve eşleşen sürümde chromedriver kullanır. Sunucuyu pytest kendiliğinden açmaz.

## Dosyalar

- `student_search.py` — `find_student` (tam eşleşmeli arama)
- `students/views.py`, `students/templates/students/search.html` — sayfa
- `student_data.py` — örnek öğrenci verisi
- `tests/` — birim (`test_student_search.py`), web (`test_views.py`) ve Selenium (`test_functional.py`) testleri
- `rapor.pdf` — senaryo, RED–GREEN ve katkı tabloları
