"""Selenium yaşam döngüsü çatısı; henüz test metodu yoktur.

İlk tarayıcı testinizi bu sınıfa test_ ile başlayan bir metot olarak ekleyiniz.
Metot yalnızca self alır; pytest fixture parametresi eklemeyiniz.
Sunucuyu ayrı terminalde başlatınız. pytest sunucuyu kendiliğinden açmaz.
"""
import os
import unittest

import pytest
from selenium import webdriver
from selenium.common.exceptions import NoSuchElementException
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


@pytest.mark.browser
class StudentSearchFunctionalTests(unittest.TestCase):
    def setUp(self):
        options = webdriver.ChromeOptions()
        if os.environ.get("HEADLESS", "1") == "1":
            options.add_argument("--headless=new")
        options.add_argument("--window-size=1280,900")
        options.add_argument("--disable-dev-shm-usage")
        if os.environ.get("CHROME_NO_SANDBOX") == "1":
            options.add_argument("--no-sandbox")
        if os.environ.get("CHROME_BINARY"):
            options.binary_location = os.environ["CHROME_BINARY"]
        service = (
            Service(executable_path=os.environ["CHROMEDRIVER"])
            if os.environ.get("CHROMEDRIVER")
            else Service()
        )
        self.browser = webdriver.Chrome(service=service, options=options)
        self.browser.set_page_load_timeout(10)
        self.wait = WebDriverWait(self.browser, 5)
        self.base_url = os.environ.get("BASE_URL", "http://127.0.0.1:8000")

    def tearDown(self):
        if hasattr(self, "browser"):
            self.browser.quit()

    def test_s1_initial_page_shows_form_and_prompt(self):
        self.browser.get(self.base_url + "/")

        self.assertIn("Öğrenci Sorgulama", self.browser.find_element(By.TAG_NAME, "h1").text)
        self.assertTrue(self.browser.find_element(By.ID, "student-no").is_displayed())
        self.assertTrue(self.browser.find_element(By.ID, "search-button").is_displayed())
        self.assertEqual(
            self.browser.find_element(By.ID, "search-message").text,
            "Öğrenci numarası giriniz.",
        )
        with self.assertRaises(NoSuchElementException):
            self.browser.find_element(By.ID, "student-result")

    def search(self, student_no):
        box = self.browser.find_element(By.ID, "student-no")
        box.clear()
        box.send_keys(student_no)
        old_message = self.browser.find_element(By.ID, "search-message")
        self.browser.find_element(By.ID, "search-button").click()
        # Sayfa yenilenene kadar bekle; eski sayfadaki öğelerle yarış oluşmasın.
        self.wait.until(EC.staleness_of(old_message))

    def test_s2_search_known_number_shows_student(self):
        self.browser.get(self.base_url + "/")

        self.search("20260001")

        card = self.wait.until(lambda b: b.find_element(By.ID, "student-result"))
        self.assertTrue(card.is_displayed())
        self.assertEqual(self.browser.find_element(By.ID, "result-full-name").text, "Ada Deniz")
        self.assertEqual(self.browser.find_element(By.ID, "result-student-no").text, "20260001")
        self.assertEqual(self.browser.find_element(By.ID, "search-message").text, "Öğrenci bulundu.")

    def test_s4_search_unknown_number_shows_not_found(self):
        self.browser.get(self.base_url + "/")

        self.search("99999999")

        self.wait.until(
            lambda b: b.find_element(By.ID, "search-message").text == "Öğrenci bulunamadı."
        )
        with self.assertRaises(NoSuchElementException):
            self.browser.find_element(By.ID, "student-result")

    def test_flow_initial_page_to_successful_search(self):
        self.browser.get(self.base_url + "/")
        self.assertEqual(
            self.browser.find_element(By.ID, "search-message").text,
            "Öğrenci numarası giriniz.",
        )
        with self.assertRaises(NoSuchElementException):
            self.browser.find_element(By.ID, "student-result")

        self.search("20260001")

        self.wait.until(lambda b: b.find_element(By.ID, "student-result"))
        self.assertEqual(self.browser.find_element(By.ID, "result-full-name").text, "Ada Deniz")
        self.assertEqual(self.browser.find_element(By.ID, "search-message").text, "Öğrenci bulundu.")

    def test_s7_consecutive_searches_refresh_result(self):
        self.browser.get(self.base_url + "/")

        self.search("20260001")
        self.wait.until(
            lambda b: b.find_element(By.ID, "result-full-name").text == "Ada Deniz"
        )

        self.search("20260002")
        self.wait.until(
            lambda b: b.find_element(By.ID, "result-full-name").text == "Ege Kaya"
        )
        self.assertEqual(self.browser.find_element(By.ID, "result-student-no").text, "20260002")

        self.search("99999999")
        self.wait.until(
            lambda b: b.find_element(By.ID, "search-message").text == "Öğrenci bulunamadı."
        )
        with self.assertRaises(NoSuchElementException):
            self.browser.find_element(By.ID, "student-result")

    def test_e1_search_with_surrounding_spaces_finds_student(self):
        self.browser.get(self.base_url + "/")

        self.search("  20260001  ")

        self.wait.until(
            lambda b: b.find_element(By.ID, "result-full-name").text == "Ada Deniz"
        )
        self.assertEqual(self.browser.find_element(By.ID, "search-message").text, "Öğrenci bulundu.")
