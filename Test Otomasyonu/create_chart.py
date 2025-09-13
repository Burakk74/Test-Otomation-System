from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from webdriver_manager.chrome import ChromeDriverManager
import time
from otomasyon.create_database import owlex_login  # Giriş fonksiyonunu import ediyoruz

dataset_name = "public.semifurkan" #Bu program public.semifurkan dataset'ine göre yazılmıştır. Diğer dataset'ler için program düzgün çalışmayabilir.
chart_type = "Pie Chart" #Bu program Pie Chart'a göre yazılmıştır. Diğer chart türleri için program düzgün çalışmayabilir.



def open_viz_page(driver):
    # Visualization sayfasına git
    driver.get("https://*********/chart/add") #URL güvenlik açısından sansürlenmiştir
    print("✅ Visualization sayfasına gidildi.")

def choose_dataset(driver, dataset_name):
    # Dataset seçimi
    choose_dataset_btn = WebDriverWait(driver, 15).until(
        EC.element_to_be_clickable((By.XPATH, '//*[@id="rc_select_0"]'))
    )
    choose_dataset_btn.click()
    print("✅ Dataset butonuna tıklandı.")

    dropdown = WebDriverWait(driver, 15).until(
        EC.presence_of_element_located((By.XPATH, '//*[@id="rc_select_0"]'))
    )
    dropdown.send_keys(dataset_name)
    time.sleep(1)
    dropdown.send_keys(Keys.RETURN)
    print(f"✅ '{dataset_name}' dataset'i seçildi.")

def choose_chart_type(driver, chart_type):

 # Pie Chart Seçimi
    pie_chart = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//div[contains(text(), 'Pie Chart')]"))
    )
    pie_chart.click()
    print("✅ Pie Chart başarıyla seçildi.")

def click_create_new_visualization_button(driver):
    # "Create new visualization" butonu
    create_button = WebDriverWait(driver, 15).until(
        EC.element_to_be_clickable((By.XPATH, "//button[contains(., 'Create new visualization')]"))
    )
    ActionChains(driver).move_to_element(create_button).click().perform()
    print("✅ 'Create new visualization' butonuna tıklandı.")

def drag_group_by(driver):
    # Group by sütununu sürükle & bırak
    group_by = "Country"
    drag_element = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.XPATH, f"//span[contains(@class, 'column-option-label') and text()='{group_by}']"))
    )
    group_by_drop = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.XPATH, "//div[contains(@class, 'css-sham4e') and contains(text(), 'Drop columns here')]"))
    )
    ActionChains(driver).drag_and_drop(drag_element, group_by_drop).perform()
    print(f"✅ '{group_by}' sütunu Group By alanına sürüklendi.")

def drag_metric(driver):
    # Metric sütununu sürükle & bırak
    metric = "Torque"
    drag_element = WebDriverWait(driver, 10).until(
    EC.presence_of_element_located((By.XPATH, f"//span[contains(@class, 'column-option-label') and text()='{metric}']"))
    )
    metric_drop = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.XPATH, "//div[contains(@class, 'css-sham4e') and contains(text(), 'Drop column or metric here')]"))
    )
    ActionChains(driver).drag_and_drop(drag_element, metric_drop).perform()
    print(f"✅ '{metric}' sütunu Metrics alanına sürüklendi.")

    # COUNT seçeneği seçimi
    aggregate_dropdown = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//div[contains(@class, 'ant-select') and @name='select-aggregate']"))
    )
    aggregate_dropdown.click()
    count_option = WebDriverWait(driver, 5).until(
        EC.element_to_be_clickable((By.XPATH, "//div[contains(@class, 'ant-select-item-option') and @title='COUNT']"))
    )
    count_option.click()
    print("✅ COUNT seçeneği seçildi.")

    # Save butonu
    save_button = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//button[contains(@class, 'superset-button') and span[text()='Save']]"))
    )
    save_button.click()
    print("✅ Save butonuna tıklandı.")

def run_chart(driver):
    # Run The Chart butonu
    run_button = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//button[contains(@class, 'superset-button') and span[text()=' Run The Chart']]"))
    )
    run_button.click()
    print("✅ 'Run The Chart' butonuna tıklandı.")

def save_chart(driver):
    save_button = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//button[contains(@class, 'superset-button') and .//span[text()=' Save']]"))
    )
    save_button.click()
 
    # Modal Save butonuna tıkla
    modal_save_button = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//button[@id='btn_modal_save' and .//span[text()='Save']]"))
    )
    modal_save_button.click()
    print("✅ Save butonuna tıklandı.")
    print("✅ Grafik başarıyla kaydedildi.")


def click_create_new_visualization(driver):
    try:
        open_viz_page(driver)  # Visualization sayfasını aç
        choose_dataset(driver, dataset_name)  # Dataset'i seç
        choose_chart_type(driver, chart_type)  # Pie Chart'ı seç
        click_create_new_visualization_button(driver)  # "Create new visualization" butonuna tıkla
        drag_group_by(driver)  # Group by sütununu sürükle & bırak
        drag_metric(driver)  # Metric sütununu sürükle & bırak
        run_chart(driver)  # Run The Chart butonuna tıkla
        time.sleep(3)  # Grafiğin yüklenmesi için bekle
        save_chart(driver)  # Grafiği kaydet       
        time.sleep(4)  # Kaydetme işleminin tamamlanması için bekle
    except Exception as e:
        print(f"⚠️ Hata oluştu: {e}")


if __name__ == "__main__":
    driver = owlex_login()
    if driver:
        click_create_new_visualization(driver)
        driver.quit()  # Tarayıcıyı kapat
