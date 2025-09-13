from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
import time
import random
from otomasyon.create_database import owlex_login
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def owlex_add_schedule(driver):
    """ Zorunlu alanları doldurarak yeni bir schedule ekler """
    try:
        # Schedules sayfasına git
        driver.get("https://**********/main/lists?activeTab=schedules") #URL güvenlik açısından sansürlenmiştir
        print("Schedules sayfası açıldı...")
        # "New Schedule" butonuna tıkla
        new_schedule_button = WebDriverWait(driver, 20).until(
            EC.element_to_be_clickable((By.XPATH, "//button[contains(text(), 'New Schedule')]"))
        )
        new_schedule_button.click()

        # Schedule Name
        schedule_name = f"TestSchedule-{random.randint(1000, 9999)}"
        schedule_name_field = WebDriverWait(driver, 15).until(
            EC.presence_of_element_located((By.XPATH, "//input[@placeholder='Schedule name']"))
        )
        schedule_name_field.send_keys(schedule_name)
        print(f"✅ Schedule adı '{schedule_name}' olarak ayarlandı!")
        # Owners seçimi
        # 1️⃣ Input'a tıkla ve yaz
        input_element = WebDriverWait(driver, 15).until(
            EC.element_to_be_clickable((By.ID, "react-select-2-input"))
        )
        input_element.click()
        input_element.send_keys("Köle Manager")

        # 2️⃣ Seçenek çıkınca seç (body altında render edilirse diye geniş arıyoruz)
        option = WebDriverWait(driver, 15).until(
            EC.element_to_be_clickable((
                By.XPATH,
                "//div[contains(@class, 'Select__option') and (normalize-space(text())='Köle Manager')]"
            ))
        )

        # 3️⃣ Zorla tıklat
        driver.execute_script("arguments[0].scrollIntoView(true);", option)
        driver.execute_script("arguments[0].click();", option)

        print("✅ Owners başarıyla seçildi!")

        # Report Schedule - Hour ve Minute seçimi
        report_hour = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.XPATH, "//input[@type='number'][1]"))
        )
        report_minute = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.XPATH, "//input[@type='number'][2]"))
        )

        report_hour.clear()
        report_hour.send_keys(str(random.randint(0, 23)))
        report_minute.clear()
        report_minute.send_keys(str(random.randint(0, 59)))

        print("✅ Report Schedule zamanı girildi!")

        # Message Content seçimi
        dashboard_radio = driver.find_element(By.XPATH, "//input[@value='dashboard']")
        dashboard_radio.click()

        # Açılır menüden içerik seçme
        message_content_dropdown = WebDriverWait(driver, 15).until(
            EC.element_to_be_clickable((By.XPATH, "//div[contains(@class, 'message-content-select')]"))
        )
        message_content_dropdown.click()
        time.sleep(1)

        first_option = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, "//div[@role='option'][1]"))
        )
        first_option.click()

        # Grid / No Grid seçimi
        grid_option = driver.find_element(By.XPATH, "//input[@value='grid']")
        grid_option.click()

        # Notification Method - E-mail
        notification_email_field = WebDriverWait(driver, 15).until(
            EC.presence_of_element_located((By.XPATH, "//input[@type='text']"))
        )
        notification_email_field.send_keys("aleynayorulmaz91@gmail.com")

        # Add Schedule butonuna tıklama
        add_schedule_button = WebDriverWait(driver, 15).until(
            EC.element_to_be_clickable((By.XPATH, "//button[contains(text(), 'Add Schedule')]"))
        )
        add_schedule_button.click()

        print("✅ Schedule başarıyla eklendi!")

    except Exception as e:
        print(f"❌ Schedule ekleme hatası: {e}")
        driver.quit()

if __name__ == "__main__":
    driver = owlex_login()
    if driver:
        owlex_add_schedule(driver)
