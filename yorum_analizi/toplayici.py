"""Selenium ile sayfaları gezer, Beautiful Soup ile yorumları ayıklar."""
import time

from bs4 import BeautifulSoup


def sayfayi_ayikla(kaynak):
    """HTML metninden ham yorum sözlükleri çıkarır."""
    corba = BeautifulSoup(kaynak, "html.parser")
    return [{"id": k["data-id"],
             "otel": k.select_one(".otel").get_text(),
             "puan": k.select_one(".puan").get_text(),
             "tarih": k.select_one("time").get_text(),
             "metin": k.select_one(".metin").get_text()} for k in corba.select("article.yorum")]


def tarayici_ac():
    from selenium import webdriver
    secenekler = webdriver.ChromeOptions()
    secenekler.add_argument("--headless=new")
    return webdriver.Chrome(options=secenekler)


def topla(surucu, ilk_adres, bekleme=0.0, en_fazla_sayfa=100):
    """"Sonraki" bağlantısını izleyerek bütün sayfalardaki yorumları toplar."""
    from selenium.webdriver.common.by import By
    yorumlar, adres = [], ilk_adres
    for _ in range(en_fazla_sayfa):
        surucu.get(adres)
        yorumlar += sayfayi_ayikla(surucu.page_source)
        sonraki = surucu.find_elements(By.CSS_SELECTOR, "a.sonraki")
        if not sonraki:
            break
        adres = sonraki[0].get_attribute("href")
        time.sleep(bekleme)
    return yorumlar
