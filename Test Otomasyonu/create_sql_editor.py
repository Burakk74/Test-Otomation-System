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
from otomasyon.create_database import owlex_login

def generate_random_name(length=8):
    return ''.join(random.choices(string.ascii_lowercase, k=length))



def go_to_saved_queries(driver):
    try:
        data_tab = WebDriverWait(driver, 15).until(
            EC.presence_of_element_located((By.XPATH, "//span[text()='Data']"))
        )
        data_tab.click()
        time.sleep(2)
        
        saved_queries_tab = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.XPATH, "//span[text()='Saved Queries']"))
        )
        saved_queries_tab.click()
        time.sleep(5)
        
        plus_query_button = WebDriverWait(driver, 15).until(
            EC.element_to_be_clickable((By.XPATH, "//button[@class='ant-btn half-nav-right superset-button css-12uq5q1']"))
        )
        plus_query_button.click()
    except Exception as e:
        print(f"Saved Queries sekmesine gidilirken bir hata oluştu: {e}")

def run_sql_query(driver):
    WebDriverWait(driver, 10).until(EC.number_of_windows_to_be(2))
    windows = driver.window_handles
    driver.switch_to.window(windows[1])
    
    try:
        expected_url = "https://************/main/sqllab/" #URL güvenlik açısından sansürlenmiştir
        WebDriverWait(driver, 10).until(lambda driver: driver.current_url == expected_url)
    except Exception as e:
        print(f"SQL editör sayfasına yönlendirilirken hata: {e}")
    
    try:
        WebDriverWait(driver, 20).until(
            EC.presence_of_element_located((By.XPATH, "//div[contains(text(),'SQL Editor')]"))
        )
        print("SQL editör sayfası yüklendi.")
    except Exception as e:
        print(f"SQL editör yüklenirken hata oluştu: {e}")
    
    input("SQL sorgunuzu manuel olarak yazın ve devam etmek için ENTER'a basın...")
    
    try:
        run_button = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, "//button[contains(@class, 'ant-btn superset-button cta css-c0vvsd')]"))
        )
        run_button.click()
        print("Run butonuna basıldı.")
    except Exception as e:
        print(f"Run butonuna basılırken hata: {e}")

def save_query(driver):
    try:
        save_query_button = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, "//button[contains(text(), 'Save Query')]"))
        )
        save_query_button.click()
        print("Save Query butonuna basıldı.")

        save_button = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, "//button[contains(text(), 'Save')]"))
        )
        save_button.click()
        print("Save butonuna basıldı.")
    except Exception as e:
        print(f"Query kaydedilirken hata oluştu: {e}")

def close_sql_editor_and_return(driver):
    try:
        driver.close()  # SQL Editor sekmesini kapat
        windows = driver.window_handles
        driver.switch_to.window(windows[0])  # İlk pencereye geri dön
        print("SQL Editor sekmesi kapatıldı, Saved Queries sekmesine geri dönüldü.")
    except Exception as e:
        print(f"SQL Editor sekmesi kapatılırken hata oluştu: {e}")

if __name__ == "__main__":
    driver = owlex_login()
    if driver:
        go_to_saved_queries(driver)
        run_sql_query(driver)
        save_query(driver)
        close_sql_editor_and_return(driver)
