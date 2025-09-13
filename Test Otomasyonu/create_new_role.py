from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from webdriver_manager.chrome import ChromeDriverManager
import random
import string
import time
from otomasyon.create_database import owlex_login  # Giriş fonksiyonunu import ediyoruz

def create_random_role_name():
    random_role_name = "Role_" + ''.join(random.choices(string.ascii_uppercase + string.digits, k=5))
    return random_role_name


def open_role_page(driver):
    driver.get("https://***********/main/lists?activeTab=userroles") #URL güvenlik açısından sansürlenmiştir
    print("Role sayfasına gidildi.")


def click_create_role(driver):
    # New Role butonu
    new_role_button = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//button[contains(text(), 'New Role')]"))
    )
    new_role_button.click()
    print("✅ New Role butonuna tıklandı.")

def fill_role_name(driver, role_name):
    random_role_name = create_random_role_name()
    # Name input alanına veri gir
    name_input = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.XPATH, "//input[@placeholder='Name *']"))
    )
    name_input.clear()
    name_input.send_keys(random_role_name)
    print(f"✅ Rol ismi girildi: {random_role_name}")
    time.sleep(2)  # Gecikme ekle

def click_add_role(driver):
    # Add Role butonuna tıkla
    add_role_button = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//button[normalize-space()='Add Role']"))
    )
    add_role_button.click()
    print("✅ Add Role butonuna tıklandı.")
    time.sleep(2)  # Gecikme ekle
    # Başarılı mesajını kontrol et

def main(driver):
    open_role_page(driver)
    click_create_role(driver)
    fill_role_name(driver, create_random_role_name())
    click_add_role(driver)
    print("✅ Rol oluşturma işlemi tamamlandı.")
    
   

if __name__ == "__main__":
    driver = owlex_login()
    if driver:
        main(driver)
        driver.quit()  # Tarayıcıyı kapat

