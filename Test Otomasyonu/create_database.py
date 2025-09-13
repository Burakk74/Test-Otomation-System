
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

def generate_random_name(length=8):
    #Rastgele database display name üretir
    return ''.join(random.choices(string.ascii_lowercase, k=length))


def owlex_login():
    # Chrome Driver'ı başlat
    options = Options()
    service = Service("./otomasyon/chromedriver.exe")
    driver = webdriver.Chrome(service=service, options=options)

    # Owlex giriş sayfasına git
    driver.get("https://************.online/login/") #Giriş sayfası güvenlik açısından sansürlenmiştir

    # **Continue with Email butonuna tıklama**
    try:
        continue_with_email_button = WebDriverWait(driver, 15).until(
            EC.element_to_be_clickable((By.XPATH, "//button[contains(@class, 'auth-action-btn email-btn')]"))
        )
        continue_with_email_button.click()
        print("Continue with Email butonuna tıklanıyor...")
    except Exception as e:
        print(f"Bir hata oluştu: {e}")

    # **Kullanıcı adı ve şifreyi gir**
    try:
        username_field = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.NAME, "username")))
        password_field = driver.find_element(By.NAME, "password")

        username_field.send_keys("test.user@thefluent.org")  # E-posta adresinizi buraya yazın
        password_field.send_keys("*******")  # Şifrenizi buraya yazın(Şifre güvenlik açısından sansürlenmiştir)
        password_field.send_keys(Keys.RETURN)
        print("Kullanıcı adı ve şifre girildi, Google Authenticator kodu bekleniyor...")
    except Exception as e:
        print(f"Kullanıcı adı veya şifre girilirken bir hata oluştu: {e}")

    # **Google Authenticator kodunu girmeniz bekleniyor**
    print("📢 Google Authenticator kodunu girin ve ENTER'a basın...")
    
    # **Ana menü URL'sine yönlendirilmesini bekleyelim**
    try:
        WebDriverWait(driver, 60).until(  # 60 saniye bekleyebiliriz
            EC.url_to_be("https://************.online/main/welcome/") #Ana menü sayfası güvenlik açısından sansürlenmiştir
        )
        print("✅ Ana menüye başarıyla yönlendirildiniz, otomatik devam ediliyor...")
    except Exception as e:
        print(f"⚠️ Ana menüye yönlendirilirken bir hata oluştu: {e}")
        driver.quit()
        return None  # Eğer hata olursa işlemi iptal et

    return driver  # Giriş başarılıysa driver döndürülüyor

def create_database(driver):
    # **Data sekmesine tıklanıyor**
    try:
        data_tab = WebDriverWait(driver, 15).until(
            EC.presence_of_element_located((By.XPATH, "//span[text()='Administration']"))
        )
        data_tab.click()
        print("Administration sekmesine tıklanıyor...")
    except Exception as e:
        print(f"Administration sekmesine tıklanırken bir hata oluştu: {e}")

    # **Databases sekmesine tıklanıyor**
    try:
        databases_section = WebDriverWait(driver, 20).until(
            EC.element_to_be_clickable((By.XPATH, "//span[contains(text(), 'Databases')]"))
        )
        databases_section.click()
        print("Databases bölümüne tıklanıyor...")
        time.sleep(3)  # Yeterli süre için bekle
    except Exception as e:
        print(f"Databases sekmesine tıklanırken bir hata oluştu: {e}")
        
    
    # **+ Database butonuna tıklanıyor**
    try:
        add_database_button = WebDriverWait(driver, 20).until(
            EC.element_to_be_clickable((By.XPATH, "//button[@class='ant-btn half-nav-right superset-button css-12uq5q1']"))
        )
        add_database_button.click()
        print("+ Database butonuna tıklanıyor...")
        time.sleep(3)  # Yeterli süre için bekle
    except Exception as e:
        print(f"+ Database butonuna tıklanırken bir hata oluştu: {e}")

    # **PostgreSQL butonuna tıklama**
    try:
        postgresql_button = WebDriverWait(driver, 15).until(
            EC.element_to_be_clickable((By.XPATH, "//button[contains(@class, 'ant-btn preferred-item superset-button css-p617rf')]"))
        )
        postgresql_button.click()
        print("PostgreSQL butonuna tıklandı...")
        time.sleep(3)  # Yeterli süre için bekle
    except Exception as e:
        print(f"PostgreSQL butonuna tıklanırken bir hata oluştu: {e}")

    # **URI ile bağlan butonuna tıklama**
    try:
        uri_button = WebDriverWait(driver, 15).until(
            EC.element_to_be_clickable((By.XPATH, "//button[contains(@class, 'ant-btn superset-button css-5fu1o2')]"))
        )
        uri_button.click()
        print("URI ile bağlan butonuna tıklandı...")
        time.sleep(3)  # Yeterli süre için bekle
    except Exception as e:
        print(f"URI ile bağlan butonuna tıklanırken bir hata oluştu: {e}")

    # **Database Display Name girme**
    try:
        display_name_input = WebDriverWait(driver, 15).until(
            EC.presence_of_element_located((By.XPATH, "//input[@name='database_name']"))  
        )
        display_name = generate_random_name()
        display_name_input.send_keys(display_name)
        print(f"Database Display Name olarak '{display_name}' girildi...")
        time.sleep(1)  # Yeterli süre için bekle
    except Exception as e:
        print(f"Database Display Name girilirken hata oluştu: {e}")
    
    # **URI girme**
    try:
        uri_input = WebDriverWait(driver, 15).until(
            EC.presence_of_element_located((By.XPATH, "//input[@name='sqlalchemy_uri']"))  
        )
        uri = "postgresql://**************" #Bağlantı URI'si güvenlik açısından sansürlenmiştir
        uri_input.send_keys(uri)
        print(f"URI olarak '{uri}' girildi...")
        time.sleep(1)  # Yeterli süre için bekle
    except Exception as e:
        print(f"URI girilirken hata oluştu: {e}")

    # **Connect butonuna tıklama**
    try:
        connect_button = WebDriverWait(driver, 15).until(
            EC.presence_of_element_located((By.XPATH, "//button[contains(@class, 'ant-btn superset-button css-cj08lx')]"))
        )
        connect_button.click()
        print("Connect butonuna tıklanıyor...")
        time.sleep(1)  # Yeterli süre için bekle
    except Exception as e:
        print(f"Connect butonuna tıklanırken bir hata oluştu: {e}")

    # **Bağlantının tamamlanmasını bekleme**
    time.sleep(15)  # Yeterli süre için bekle

    print("✅ PostgreSQL veritabanına bağlanıldı.")

if __name__ == "__main__":
    driver = owlex_login()  # Giriş yap
    if driver:
        create_database(driver)  # Veritabanını oluştur ve bağlan




























