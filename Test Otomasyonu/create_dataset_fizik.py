from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.action_chains import ActionChains
import random
import string
import time
import urllib.parse
from otomasyon.create_database import owlex_login


def generate_random_name(length=8):
    #Rastgele dataset display name üretir
    return ''.join(random.choices(string.ascii_lowercase, k=length))


def create_physical(driver):
    # create a new item a bas
    try:
        # "Create a new item" içeren div'e tıkla
        create_new_item_button = WebDriverWait(driver, 15).until(
            EC.element_to_be_clickable((By.XPATH, "//div[contains(@class, 'pro-inner-item') and contains(., 'Create a new item')]"))
        )
        create_new_item_button.click()
        print("Create a new item butonuna tıklandı...")
        time.sleep(2)
        
    except Exception as e:
        print(f"Bir hata oluştu: {e}")

    # import excel csv butonuna basma
    try:
        import_excel_button = WebDriverWait(driver, 15).until(
            EC.element_to_be_clickable((By.XPATH, "//div[contains(@class, 'pro-inner-item') and contains(., 'Import Excel/CSV')]"))
        )
        import_excel_button.click()
        print("Import Excel butonuna tıklandı...")
        time.sleep(1)
    except Exception as e:
        print(f"Bir hata oluştu: {e}")
    #dosya yükleme
    try:
    # Dosya yükleme alanına tıklayarak dosya seçim penceresini aç
        file_upload_area = WebDriverWait(driver, 15).until(
        EC.presence_of_element_located((By.ID, "drophide"))
    )
        driver.execute_script("arguments[0].click();", file_upload_area)
        print("Dosya yükleme penceresi açıldı. Lütfen dosyanızı seçin...")

    # Kullanıcının dosya seçmesi için bekle (Maksimum 15 saniye)
        WebDriverWait(driver, 15).until(
        lambda d: d.find_element(By.CLASS_NAME, "drop_drop-message").text.strip() != "Drag & Drop files here or click to upload"
    )

        print("Dosya başarıyla yüklendi, otomatik olarak devam ediliyor...")
        time.sleep(2)

    except Exception as e:
        print(f"Bir hata oluştu: {e}")

    # 1️⃣ Input'u bul ve tıkla
    input_element = WebDriverWait(driver, 5).until(
        EC.element_to_be_clickable((By.ID, "react-select-3-input"))
    )
    input_element.click()

    # 2️⃣ Aradığın şeyi yaz
    input_element.send_keys("PostgreSQLlnboemfv")

    # 3️⃣ Seçenek tıklanabilir hale gelince tıkla
    option_to_select = WebDriverWait(driver, 5).until(
        EC.element_to_be_clickable((By.XPATH, "//div[contains(text(),'PostgreSQLlnboemfv')]"))
    )
    option_to_select.click()


    

    try:
        # 1️⃣ Active-Database yazan placeholder'a tıkla
        active_db_placeholder = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, "//div[contains(@class, 'Select__placeholder') and text()='Active-Database']"))
        )
        driver.execute_script("arguments[0].scrollIntoView(true);", active_db_placeholder)
        time.sleep(0.3)
        driver.execute_script("arguments[0].click();", active_db_placeholder)
        print("✅ Active-Database dropdown'u açıldı.")

        # 2️⃣ Dropdown'dan PostgreSQLlnboemfv seçeneğini seç
        db_option = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, "//div[contains(@class, 'Select__option') and text()='PostgreSQLlnboemfv']"))
        )
        db_option.click()
        print("✅ PostgreSQLlnboemfv seçildi.")

    except Exception as e:
        print("🚨 Hata oluştu:", e)
        

    try:
    # 1️⃣ Dropdown menüsünü aç
        schema_dropdown = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.CLASS_NAME, "css-1ctfozf-control"))
    )
        schema_dropdown.click()
        print("✅ Active-Schema dropdown açıldı...")

    # 2️⃣ Açılan listeden "public" seçeneğini bul ve tıkla
        option = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//div[contains(text(), 'My Owlex')]"))
    )
        option.click()
        print("✅ 'public' seçildi!")
        time.sleep(2)

    except Exception as e:
        print(f"❌ Bir hata oluştu: {e}")

    

    try:
    # Table name input alanını bul
        table_name_input = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.ID, "tableName"))  # ID ile seçtik
    )

    # Rastgele bir isim yaz
        table_name_input.send_keys(generate_random_name())
        print("✅ Tablo adı girildi...")
        time.sleep(2)

    except Exception as e:
        print(f"❌ Bir hata oluştu: {e}")

    
    #upload butonuna bas
    try:
        upload_button = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, "//button[@class='ant-btn superset-button cta css-cqsa5o']"))
        )
        upload_button.click()
        print("Upload butonuna tıklandı...")
    except Exception as e:
        print(f"Bir hata oluştu: {e}")
    time.sleep(3)

    # **Datasetin kaydedildiğini kontrol etme**
    driver.get("https://***********/tablemodelview/list/") #URL güvenlik açısından sansürlenmiştir
    time.sleep(5)  # Sayfanın tam yüklenmesini beklemek için


if __name__ == "__main__":
    driver = owlex_login()  # Giriş yap
    if driver:
        create_physical(driver)  # dataseti oluştur ve bağlan

        