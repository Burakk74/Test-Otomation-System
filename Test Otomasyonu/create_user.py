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
def generate_random_name():
    first_names = ["Ali", "Mehmet", "Zeynep", "Ayşe", "Fatma", "Yusuf", "Hasan", "Elif"]
    last_names = ["Yılmaz", "Kaya", "Demir", "Şahin", "Çelik", "Koç", "Aslan", "Aydın"]

    first_name = random.choice(first_names)
    last_name = random.choice(last_names)

    return first_name, last_name
def generate_random_username():
    return "user_" + ''.join(random.choices(string.ascii_lowercase + string.digits, k=6))
def generate_random_email(username):
    return f"{username}@gmail.com"

random_first_name, random_last_name = generate_random_name()
random_username = generate_random_username()
random_email = generate_random_email(random_username)

def create_user(driver):
    #sekmeye gitme
    try:
        driver.get("https://**************/main/lists?activeTab=userlists") #URL güvenlik açısından sansürlenmiştir
        print("User sayfasına gidiliyor...")
        time.sleep(2)
    except Exception as e:
        print(f"User sayfasına gidilirken bir hata oluştu: {e}")

    #+ new user butonuna tıklama
    try:
        new_user_button = WebDriverWait(driver, 15).until(
        EC.element_to_be_clickable((By.XPATH, "//button[contains(@class, 'css-sbz5dv') and contains(text(), 'New User')]"))
    )
        new_user_button.click()
        print("New User butonuna tıklandı...")
        time.sleep(2)
    except Exception as e:
        print(f"Bir hata oluştu: {e}")

    #user bilgilerini doldurma
    try:
        user_name = WebDriverWait(driver, 15).until(
        EC.presence_of_element_located((By.XPATH, "//input[@placeholder='Username']"))
    )
        user_name.send_keys(random_username)
        print("User name dolduruldu...")
        time.sleep(1)
    except Exception as e:
        print(f"User name doldurulurken bir hata oluştu: {e}")

    try:
        first_name = WebDriverWait(driver, 15).until(
        EC.presence_of_element_located((By.XPATH, "//input[@placeholder='Firstname']"))
    )
        first_name.send_keys(random_first_name)
        print("First name dolduruldu...")
        time.sleep(1)
    except Exception as e:
        print(f"First name doldurulurken bir hata oluştu: {e}")

    try:
        last_name = WebDriverWait(driver, 15).until(
        EC.presence_of_element_located((By.XPATH, "//input[@placeholder='Lastname']"))
    )
        last_name.send_keys(random_last_name)
        print("Last name dolduruldu...")
        time.sleep(1)
    except Exception as e:
        print(f"Last name doldurulurken bir hata oluştu: {e}")

    try:
        email = WebDriverWait(driver, 15).until(
        EC.presence_of_element_located((By.XPATH, "//input[@placeholder='E-mail']"))
    )
        email.send_keys(random_email)
        print("Email dolduruldu...")
        print("Şifre oluşturma bekleniyor...")
        time.sleep(1)
    except Exception as e:
        print(f"E-mail doldurulurken bir hata oluştu: {e}")
    #generate passworde butonuna tıklama
    try:
        generate_password_button = WebDriverWait(driver, 15).until(
        EC.element_to_be_clickable((By.ID, "generatePasswordButton"))
)
        generate_password_button.click()
        print("Şifre oluşturuldu...")
        time.sleep(2)
    except Exception as e:
        print(f"Şifre oluşturulurken bir hata oluştu: {e}")

    #alanların dolup dolmadığını kontrol etme
    try:
        WebDriverWait(driver, 15).until(
        lambda d: all(
            element.get_attribute("value").strip()  # Alanın içeriğini kontrol eder
            for element in d.find_elements(By.CLASS_NAME, "ant-input")
        )
    )
        print("Tüm gerekli alanlar dolduruldu, devam ediliyor...")
        time.sleep(2)  # Küçük bir bekleme ekleyelim
    except Exception as e:
        print(f"Alanların dolması beklenirken bir hata oluştu: {e}")
    try:
    # 1️⃣ Role dropdown'unu aç
        role_dropdown = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//div[contains(@class, 'Select__value-container')]"))
)
        role_dropdown.click()
        print("Dropdown açıldı...")
    except Exception as e:
        print(f"Dropdown açılırken bir hata oluştu: {e}")
    
    
    
    try:
# 2️⃣ "System Admin" rolünü seç
        system_admin_option = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//div[contains(text(), 'System Admin')]"))
)
        system_admin_option.click()
        print("System Admin rolü seçildi...")
    except Exception as e:
        print(f"System Admin rolü seçilirken bir hata oluştu: {e}")
        time.sleep(2)
    
    #save butonuna basma
    try:
        save_button = WebDriverWait(driver, 15).until(
        EC.element_to_be_clickable((By.XPATH, "//button[contains(@class, 'ant-btn superset-button cta css-cqsa5o')]"))
)
        save_button.click()
        print("Save butonuna tıklandı...")
        time.sleep(2)
    except Exception as e:
        print(f"Save butonuna tıklanırken bir hata oluştu: {e}")

    print("✅ User başarılı bir şekilde oluşturuldu.")
    time.sleep(4)  # Oluşturma işleminin tamamlanması için bekle






    









if __name__ == "__main__":
    driver = owlex_login()  # Giriş yap
    if driver:
        create_user(driver)  # useri oluştur