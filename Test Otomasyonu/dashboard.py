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
from selenium.webdriver.common.action_chains import ActionChains


def generate_random_title(length):
        return ''.join(random.choices(string.ascii_letters + string.digits, k=length))
#dashboard sekmesine gitme

def create_dashboard(driver):
    try:
        # "Create a new item" menüsüne tıklamak
        create_new_item = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, '//li[contains(@class, "pro-menu-item") and .//span[text()="Create a new item"]]'))
        )
        create_new_item.click()
        print("✅'Create a new item' menüsüne başarıyla tıklandı")
        time.sleep(2)  # Sayfanın yüklenmesi için kısa bir bekleme süresi ekle
    except Exception as e:
        print
        (f"Create a new item menüsüne tıklanırken hata oluştu: {e}")
    try:    
        # "Dashboard" öğesini bul ve tıkla
        dashboard_button = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, "//li[contains(@class, 'pro-menu-item') and .//span[text()= 'Dashboard']]"))
        )
        dashboard_button.click()
        print("Dashboard öğesine başarıyla tıklandı!")
        time.sleep(2)  # Sayfanın yüklenmesi için kısa bir bekleme süresi ekle
    except Exception as e:
        print(f"Bir hata oluştu: {e}")


    
    
    #dashboard başlığını değiştirme

    try:
        # Dashboard başlığı input elemanını bulma
        dashboard_title = WebDriverWait(driver, 15).until(
            EC.presence_of_element_located((By.XPATH, "//span[contains(@class, 'editable-title')]//input"))
        )
        
        # Başlık kısmına tıklama (çünkü button tipinde bir input olduğu için clear() kullanılamaz)
        dashboard_title.click()  
        time.sleep(1)

        dashboard_title.send_keys(Keys.CONTROL + "a")  # Tüm yazıyı seç
        dashboard_title.send_keys(Keys.BACKSPACE)  # Seçilen metni sil
        
        # Başlığı temizleme ve rastgele başlık ekleme
        
        random_title = generate_random_title(12)  # 12 karakter uzunluğunda rastgele başlık
        dashboard_title.send_keys(random_title)
        
        print(f"Dashboard başlığı '{random_title}' olarak değiştirildi...")
        time.sleep(5)
    except Exception as e:
        print(f"Bir hata oluştu: {e}")

    try:
        # Kaynak (Row bileşeni)
        source_element = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.XPATH, "//div[contains(@class, 'new-component') and contains(text(), 'Row')]"))
        )

        # Hedef (Boş bırakılacak alan)
        target_element = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.XPATH, "//div[contains(@class, 'dragdroppable-column') and contains(@class, 'empty-droptarget')]"))
        )

        # Sürükle ve bırak işlemi
        actions = ActionChains(driver)
        actions.click_and_hold(source_element).move_to_element(target_element).release().perform()

        print("Row bileşeni başarıyla eklendi!")
        time.sleep(2)  # İşlemin tamamlanması için kısa bir bekleme
    except Exception as e:
        print(f"Row eklenirken hata oluştu: {e}")

        #chart ekleme
    try:
        # Charts sekmesini bul ve tıkla
        charts_tab = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, "//div[@role='tab' and contains(text(), 'Charts')]"))
        )
        charts_tab.click()
        print("Charts sekmesine başarıyla tıklandı!")
        time.sleep(2)  # Sayfanın yüklenmesi için kısa bir bekleme süresi ekle
    except Exception as e:
        print(f"Charts sekmesine tıklanırken hata oluştu: {e}")

    try:
        wait = WebDriverWait(driver, 10)
        actions = ActionChains(driver)

        # İlk Chart'ı bul ve sürükle
        chart1 = wait.until(EC.presence_of_element_located(
            (By.XPATH, "//div[@class='chart-card']//div[contains(text(), 'terspiramit')]"))
        )
        
        # İkinci Chart'ı bul ve sürükle
        chart2 = wait.until(EC.presence_of_element_located(
            (By.XPATH, "//div[@class='chart-card']//div[contains(text(), 'semih_son5')]"))
        )

        # Hedef drop alanını bul (Row içine bırakılacak)
        drop_target = wait.until(EC.presence_of_element_located(
            (By.XPATH, "//div[@class='dragdroppable dragdroppable-row']"))
        )

        # İlk Chart'ı sürükleyip bırak
        actions.click_and_hold(chart1).move_to_element(drop_target).release().perform()
        print("İlk grafik başarıyla sürüklendi!")
        time.sleep(2)  # İşlemin tamamlanması için kısa bir bekleme süresi ekle

        # İkinci Chart'ı sürükleyip bırak
        actions.click_and_hold(chart2).move_to_element(drop_target).release().perform()
        print("İkinci grafik başarıyla sürüklendi!")
        time.sleep(2)  # İşlemin tamamlanması için kısa bir bekleme süresi ekle
        
    except Exception as e:
        print(f"Hata oluştu: {e}")

    # Kaydet butonuna tıklama
    try:
        save_button = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, "//button[contains(@class, 'ant-btn superset-button css-16t17ht')]"))
        )
        save_button.click()
        print("Dashboard başarıyla kaydedildi!")
        time.sleep(2)  # İşlemin tamamlanması için kısa bir bekleme süresi ekle
    except Exception as e:
        print(f"Dashboard kaydedilirken hata oluştu: {e}")

    try:
       

        # Verdiğiniz XPath ile 'Save' butonunu bulup tıklayalım
        save_button2 = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, "/html/body/div[3]/div/div[2]/div/div[2]/div[3]/div/button[2]"))
        )
        save_button2.click()
        print("Dashboard başarıyla kaydedildi!")
        time.sleep(2)  # İşlemin tamamlanması için kısa bir bekleme süresi ekle

    except Exception as e:
        print(f"Dashboard kaydedilirken hata oluştu: {e}")

    driver.get("https://****************/main/lists?activeTab=Inbox&activeFolder=8&inboxTitle=Inbox") #URL güvenlik açısından sansürlenmiştir
    time.sleep(2)

    #folderi tıklama
    try:
        wait = WebDriverWait(driver, 10)

        # 1️⃣ "My Owlex" düğmesine tıkla
        my_owlex_button = wait.until(EC.element_to_be_clickable(
            (By.XPATH, "//span[contains(text(), 'My Owlex')]"))
        )
        my_owlex_button.click()
        print("✅ 'My Owlex' düğmesine başarıyla tıklandı!")

        # ⏳ Biraz bekle (isteğe bağlı)
        time.sleep(2)

        # 2️⃣ "My Owlex | All Dashboards" düğmesine tıkla
        dashboards_button = wait.until(EC.element_to_be_clickable(
            (By.XPATH, "//span[contains(text(), 'My Owlex | All Dashboards')]"))
        )
        dashboards_button.click()
        print("✅ 'My Owlex | All Dashboards' düğmesine başarıyla tıklandı!")
        time.sleep(5)

    except Exception as e:
        print(f"⚠️ Hata oluştu: {e}")

    












if __name__ == "__main__":
    driver = owlex_login()
    if driver:
        create_dashboard(driver)

