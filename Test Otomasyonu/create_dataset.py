
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
import random
import string
import time
import urllib.parse
from otomasyon.create_database import owlex_login


def generate_random_name(length=8):
    #Rastgele dataset display name üretir
    return ''.join(random.choices(string.ascii_lowercase, k=length))



def create_dataset(driver):
    try:
        # SQL Editor sayfasına git
        driver.get("https://**********/main/sqllab") #URL güvenlik açısından sansürlenmiştir
        time.sleep(5)  # Sayfanın tam yüklenmesini beklemek için

        # **SQL editörüne tıklama**
        sql_editor = WebDriverWait(driver, 15).until(
            EC.presence_of_element_located((By.CLASS_NAME, "ace_text-input"))
        )
        sql_editor.click()
        time.sleep(1)

        # **SQL sorgusunu yazma**
        sql_editor.send_keys("SELECT 1")
        print("SQL sorgusu editöre yazıldı.")
        time.sleep(3)

        # **Run Query butonuna tıklama**
        run_query_button = WebDriverWait(driver, 15).until(
            EC.element_to_be_clickable((By.CLASS_NAME, "ant-btn-default"))
        )
        run_query_button.click()
        print("Run Query butonuna tıklandı.")

        time.sleep(5)  # Sorgunun çalışmasını bekle

    except Exception as e:
        print(f"SQL editörde işlem yapılırken bir hata oluştu: {e}")

    # save dataset butonuna tıkla
    try:
        save_dataset_button = WebDriverWait(driver, 15).until(
            EC.element_to_be_clickable((By.XPATH, "//button[@class='ant-btn superset-button css-1l8wnxm']"))
        )
        save_dataset_button.click()
        print("Save Dataset butonuna tıklandı.")
    except Exception as e:
        print(f"Save Dataset butonuna tıklanırken bir hata oluştu: {e}")

    # **Dataset adını girme**
    try:
        dataset_name_field = WebDriverWait(driver, 15).until(
        EC.presence_of_element_located((By.XPATH, "//input[contains(@class, 'ant-input') and contains(@class, 'smd-input')]"))
        )
        dataset_name_field.send_keys(generate_random_name())
        print("Dataset adı girildi.")
        time.sleep(3)
    except Exception as e:
        print(f"Dataset adı girilirken bir hata oluştu: {e}")

    # **Save butonuna tıklama**
    try:
        save_button = WebDriverWait(driver, 15).until(
            EC.element_to_be_clickable((By.XPATH, "//button[@class='ant-btn superset-button css-gk7rie']"))
        )
        save_button.click()
        print("Save butonuna tıklandı.")
        time.sleep(3)
    except Exception as e:
        print(f"Save butonuna tıklanırken bir hata oluştu: {e}")

    # **Datasetin kaydedildiğini kontrol etme**
    driver.get("https://**************/tablemodelview/list/") #URL güvenlik açısından sansürlenmiştir
    time.sleep(5)  # Sayfanın tam yüklenmesini beklemek için

if __name__ == "__main__":
    driver = owlex_login()  # Giriş yap
    if driver:
        create_dataset(driver)  # Veritabanını oluştur ve bağlan  