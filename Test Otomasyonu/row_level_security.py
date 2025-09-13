from otomasyon.create_database import owlex_login
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

# Sayfa yüklenmesi için bekleyin
time.sleep(1)  # 2 saniye bekleyin

#bobip


def row_level_security(driver):
    # "Administration" kısmını bul ve tıkla
    admin_button = driver.find_element(By.XPATH, '//*[@class="pro-item-content" and text()="Administration"]')
    admin_button.click()
    print("✅Administration başarıyla seçildi")
    row_level_security_button = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, '//*[@class="pro-item-content" and text()="Row level Security"]'))
    )

    row_level_security_button.click()
    print("✅Row Level Security başarıyla seçildi")
    # Sayfanın değişikliklerini görmek için bekle (gerekirse)
    time.sleep(1)
    
    new_row_level_security_button = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, '//button[contains(@class, "css-sbz5dv") and .//i[contains(@class, "fa-plus")]]'))
    )
    new_row_level_security_button.click()
    print("✅New Row Level Butonuna başarıyla tıklandı")
 
    # "Select a table name" kutusuna tıklamak için daha spesifik XPath kullan
    select_box = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, '//div[@class="Select__control css-1ctfozf-control"]'))
    )
    select_box.click()
    print("✅'Select a table name' kutusuna başarıyla tıklandı")
    time.sleep(1)

    # Açılan menünün yüklenmesini bekle
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.CLASS_NAME, "Select__menu"))
    )

    # "Base" seçeneğini bul ve tıkla
    base_option = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, '//div[contains(@class, "Select__option") and text()="Base"]'))
    )
    base_option.click()    
    print("✅Base seçeneği başarıyla seçildi")
    time.sleep(1)

    # "Select a table name" kutusuna tıklamak yerine, ikinci kutuya tıklayalım
    select_box_2 = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, '//div[@class="Select__control css-1ctfozf-control"]'))
    )
    select_box_2.click()
    print("✅'Select a table name' kutusuna başarıyla tıklandı")
    time.sleep(1)

    # Açılan menünün yüklenmesini bekle
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.CLASS_NAME, "Select__menu"))
    )

    # "new_ship_burak" seçeneğini bul ve tıkla
    table_option = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, '//div[contains(@class, "Select__option") and text()="deneme3"]'))
    )
    table_option.click()
    print("✅new_ship_burak seçeneği başarıyla seçildi")
    time.sleep(1)

    # "Select a role" kutusuna tıklamak için XPath'yi belirgin hale getirelim
    select_role_box = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, '//div[@class="Select__control css-1ctfozf-control"]//div[@class="Select__placeholder css-miy1le-placeholder" and text()="Select a role"]'))
    )
    select_role_box.click()
    print("✅'Select a role' kutusuna başarıyla tıklandı")
    time.sleep(1)

    # Açılan menünün yüklenmesini bekle
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.CLASS_NAME, "Select__menu"))
    )

    # "Public" seçeneğini bul ve tıkla
    public_option = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, '//div[contains(@class, "Select__option") and text()="Public"]'))
    )
    public_option.click()
    print("✅'Public' seçeneği başarıyla seçildi")
    time.sleep(1)


    textarea = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, '(//textarea[@class="form-control"])[2]'))
    )
    textarea.send_keys("client_id=9")
    print("✅client_id=9 ikinci textarea'ya başarıyla yazıldı")
    time.sleep(1)
    
    # "Save" butonuna tıklamak
    save_button = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, '//button[@type="button" and contains(@class, "ant-btn") and contains(@class, "primary") and contains(@class, "superset-button")]'))
    )
    save_button.click()
    print("✅Save butonuna başarıyla tıklandı")
    time.sleep(1)

    # "Edit" linkine tıklamak
    edit_link = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//path[@fill-rule='evenodd' and @clip-rule='evenodd']"))
    )
    edit_link.click()
    print("✅Edit linkine başarıyla tıklandı")
    time.sleep(1)

    # "Filter Type" kutusuna tıklamak
    filter_type_box = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, '//div[@class="select2-container my_select2 form-control" and @id="s2id_filter_type"]//a[@class="select2-choice"]'))
    )
    filter_type_box.click()
    print("✅'Filter Type' kutusuna başarıyla tıklandı")
    time.sleep(1)

    # "Base" seçeneğini bul ve tıkla
    base_option = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, '//ul[@class="select2-results"]//li[text()="Base"]'))
    )
    base_option.click()
    print("✅Base seçeneği başarıyla seçildi")
    time.sleep(1)


    # "Save" butonuna tıklamak
    save_button = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, '//button[@type="submit" and contains(@class, "btn-primary")]'))
    )
    save_button.click()
    print("✅Save butonuna başarıyla tıklandı")
    time.sleep(1)






if __name__ == "__main__":
    driver = owlex_login()  # Giriş yap
    if driver:
        row_level_security(driver)