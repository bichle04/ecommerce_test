import pytest
import time
from selenium.webdriver.common.by import By
from conftest import login_user

# quy trình thanh toán thành công với một sản phẩm
def test_checkout_process_success(driver):
    login_user(driver)
    
    driver.find_element(By.ID, "add-to-cart-sauce-labs-backpack").click()
    time.sleep(1)
    
    # nhấn nút Checkout
    driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()
    time.sleep(1)
    driver.find_element(By.ID, "checkout").click()
    time.sleep(2)
    
    # điền info cá nhân
    driver.find_element(By.ID, "first-name").send_keys("Bich")
    time.sleep(1)
    driver.find_element(By.ID, "last-name").send_keys("Le")
    time.sleep(1)
    driver.find_element(By.ID, "postal-code").send_keys("12345")
    time.sleep(1)
    
    # nhấn nút Continue
    driver.find_element(By.ID, "continue").click()
    time.sleep(2)
    
    # kiểm tra trang Overview có hiển thị sản phẩm
    product_name = driver.find_element(By.CLASS_NAME, "inventory_item_name")
    assert "Sauce Labs Backpack" in product_name.text
    
    # kiểm tra có hiển thị tổng tiền
    total_price = driver.find_element(By.CLASS_NAME, "summary_total_label")
    assert "$" in total_price.text
    
    # nhấn nút Finish
    driver.find_element(By.ID, "finish").click()
    time.sleep(2)
    
    # xác minh thông báo đặt hàng thành công
    success_message = driver.find_element(By.CLASS_NAME, "complete-header")
    assert "Thank you for your order!" in success_message.text

# quy trình thanh toán thành công với nhiều sản phẩm
def test_checkout_multiple_products(driver):
    login_user(driver)
    
    driver.find_element(By.ID, "add-to-cart-sauce-labs-backpack").click()
    driver.find_element(By.ID, "add-to-cart-sauce-labs-bike-light").click()
    time.sleep(1)
    
    # nhấn nút Checkout
    driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()
    time.sleep(1)
    driver.find_element(By.ID, "checkout").click()
    time.sleep(2)
    
    # điền info cá nhân
    driver.find_element(By.ID, "first-name").send_keys("Bich")
    time.sleep(1)
    driver.find_element(By.ID, "last-name").send_keys("Le")
    time.sleep(1)
    driver.find_element(By.ID, "postal-code").send_keys("56789")
    time.sleep(1)
    
    # nhấn nút Continue
    driver.find_element(By.ID, "continue").click()
    time.sleep(2)
    
    # kiểm tra có 2 sản phẩm trong overview
    products = driver.find_elements(By.CLASS_NAME, "inventory_item_name")
    assert len(products) == 2
    
    # kiểm tra có hiển thị tổng tiền
    total_price = driver.find_element(By.CLASS_NAME, "summary_total_label")
    assert "$" in total_price.text
    
    # nhấn nút Finish
    driver.find_element(By.ID, "finish").click()
    time.sleep(2)

    # xác minh thông báo đặt hàng thành công
    success_message = driver.find_element(By.CLASS_NAME, "complete-header")
    assert "Thank you for your order!" in success_message.text

@pytest.mark.parametrize("first_name,last_name,postal_code", [
    ("", "Le", "12345"),
    ("Bich", "", "12345"), 
    ("Bich", "Le", ""),
    ("", "", "")
])
# kiểm thử với các trường hợp để trống/không hợp lệ
def test_checkout_invalid_info(driver, first_name, last_name, postal_code):
    login_user(driver)
    
    driver.find_element(By.ID, "add-to-cart-sauce-labs-backpack").click()
    time.sleep(1)
    
    # nhấn nút Checkout
    driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()
    time.sleep(1)
    driver.find_element(By.ID, "checkout").click()
    time.sleep(2)
    
    # điền info cá nhân
    driver.find_element(By.ID, "first-name").send_keys(first_name)
    time.sleep(1)
    driver.find_element(By.ID, "last-name").send_keys(last_name)
    time.sleep(1)
    driver.find_element(By.ID, "postal-code").send_keys(postal_code)
    time.sleep(1)
    
    # nhấn nút Continue
    driver.find_element(By.ID, "continue").click()
    time.sleep(2)
    
    # kiểm tra thông báo lỗi
    error_message = driver.find_element(By.CSS_SELECTOR, "[data-test='error']")
    assert error_message.is_displayed()
    assert "Error:" in error_message.text