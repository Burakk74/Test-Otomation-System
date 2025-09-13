from otomasyon.create_database import owlex_login
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time



def open_folder(driver):
    # "Folder" menüsüne tıklamak
    folder_menu_item = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, '//li[contains(@class, "pro-menu-item") and .//span[text()="Folder"]]'))
    )
    folder_menu_item.click()
    print("✅'Folder' menüsüne başarıyla tıklandı")
    time.sleep(1)

    # "My Owlex" menüsüne tıklamak
    my_owlex_menu_item = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, '//li[contains(@class, "MuiTreeItem-root") and .//span[text()="My Owlex"]]'))
    )
    my_owlex_menu_item.click()
    print("✅'My Owlex' menüsüne başarıyla tıklandı")
    time.sleep(1)

    # "yeni_task" menüsüne tıklamak
    yeni_task_menu_item = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, '//li[contains(@class, "MuiTreeItem-root") and .//span[text()="yeni_task"]]'))
    )
    yeni_task_menu_item.click()
    print("✅'yeni_task' menüsüne başarıyla tıklandı")
    time.sleep(1)




def folder_publish(driver):
    open_folder(driver)

        # "favorite-unselected" simgesine tıklamak
    favorite_icon = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, '//a[@class="fave-unfave-icon css-1rhmei1"]'))
    )
    # 'yeni_task' metni içeren öğeyi tıklıyoruz
    task_button = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//span[normalize-space(text())='yeni_task']"))
    )
    task_button.click()
    print("✅ 'Yeni Task' öğesine başarıyla tıklandı.")
    time.sleep(3)
    
    target_element = *WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, '//*[@id="uncontrolled-tab-example"]/div/div/div/div/div[2]/div/div[2]/div[2]/div[1]/div[2]/div/table/tbody/tr[2]/td[9]/span/span/div/span[6]/span'))
    )
    target_element.click()
    print("✅ Belirtilen öğeye başarıyla tıklandı.")
    time.sleep(3)
    
    # Dropdown menüsünü açmak için en yakın Select__control div'ine tıkla
    dropdown = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, '//input[@id="react-select-3-input"]/ancestor::div[contains(@class, "Select__control")]'))
    )
    dropdown.click()
    print("✅ Doğru dropdown menüsü açıldı.")

    # Açılan seçeneklerden 'publish_test_2' seçeneğini seç
    publish_test_2_option = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, '//div[contains(@class, "Select__option") and text()="publish_test_2"]'))
    )
    publish_test_2_option.click()
    print(" ✅ 'publish_test_2' seçeneği başarıyla seçildi.")
    time.sleep(2)   

    # "Save" butonuna tıklamak
    save_button = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, '//button[contains(@class, "ant-btn") and .//span[text()="Save"]]'))
    )
    save_button.click()
    print("✅ 'Save' butonuna başarıyla tıklandı.")
    time.sleep(3)

# "Public" menüsüne tıklamak
    public_btn= WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, '//li[contains(@class, "MuiTreeItem-root") and .//span[text()="Public"]]'))
    )
    public_btn.click()
    print("✅'Public' menüsüne başarıyla tıklandı")
    time.sleep(1)

    # Push edilen menüye tıklamak
 
    yeni_task_menu_item = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, '//span[text()="publish_test_2"]'))
    )

    # Tıklama işlemi
    yeni_task_menu_item.click()
    print("✅ publish_test_2 öğesine tıklandı.")
    time.sleep(15)
 

if __name__ == "__main__":
    driver = owlex_login()
    folder_publish(driver)
    