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
    # Rastgele database display name üretir
    return ''.join(random.choices(string.ascii_lowercase, k=length))
 

def go_to_recently_used(driver):
    # Recently Used sayfasına git
    try:
        # "Data" sekmesine tıklamayı bekleyelim
        data_tab = WebDriverWait(driver, 15).until(
            EC.presence_of_element_located((By.XPATH, "//span[text()='Data']"))
        )
        data_tab.click()
        print("Data sekmesine tıklanıyor...")

        # Data sekmesi tıklandıktan sonra bir süre bekleyelim (10 saniye gibi)
        time.sleep(2)  # Bu bekleme süresi isteğinize göre değiştirilebilir

        # Recently Used sekmesine tıklamak için "Recently Used" öğesini bekleyelim
        recently_used_tab = WebDriverWait(driver, 15).until(
            EC.presence_of_element_located((By.XPATH, "//span[text()='Recently Used']"))
        )
        recently_used_tab.click()
        print("Recently Used sekmesine tıklanıyor...")

        # Sayfanın tamamen yüklenmesini sağlamak için küçük bir gecikme
        time.sleep(10)  # Bu süreyi ihtiyaca göre değiştirebilirsiniz
        print("Recently Used sayfasına başarıyla gidildi!")

    except Exception as e:
        print(f"Recently Used sekmesine gidilirken bir hata oluştu: {e}")
        

# Ana fonksiyon
if __name__ == "__main__":
    driver = owlex_login()
    if driver:
        go_to_recently_used(driver)
#5