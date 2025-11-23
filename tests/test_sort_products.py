import pytest
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from conftest import login_user

# Chọn sắp xếp theo "Tên (A-Z)".
def test_sort_products_by_name_az(driver):
    login_user(driver)
    
    sort_dropdown = Select(driver.find_element(By.CLASS_NAME, "product_sort_container"))
    sort_dropdown.select_by_value("az")     # sắp xếp theo tên A-Z
    time.sleep(2)
    
    # lấy danh sách tên sản phẩm để so sánh với danh sách đã sắp xếp
    product_names = driver.find_elements(By.CLASS_NAME, "inventory_item_name")
    actual_names = [name.text for name in product_names]
    assert actual_names == sorted(actual_names)

# Chọn sắp xếp theo "Giá (Thấp-Cao)".
def test_sort_products_by_price_low_high(driver):
    login_user(driver)
    
    sort_dropdown = Select(driver.find_element(By.CLASS_NAME, "product_sort_container"))
    sort_dropdown.select_by_value("lohi")   # sắp xếp theo giá thấp-cao
    time.sleep(2)
    
    price_elements = driver.find_elements(By.CLASS_NAME, "inventory_item_price")
    actual_prices = []
    
    # chuyển đổi giá từ text thành float và bỏ dấu $
    for price in price_elements:
        price_text = price.text.replace("$", "")
        actual_prices.append(float(price_text))
    
    # so sánh danh sách giá được lấy với danh sách đã sắp xếp
    assert actual_prices == sorted(actual_prices)