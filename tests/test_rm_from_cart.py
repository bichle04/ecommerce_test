import pytest
import time
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException
from conftest import login_user

# thêm 1 sản phẩm vào giỏ hàng rồi xóa từ trang giỏ hàng
def test_add_then_remove_product_from_cart_page(driver):
    login_user(driver)
    
    driver.find_element(By.ID, "add-to-cart-sauce-labs-backpack").click()
    time.sleep(1)
    
    driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()
    time.sleep(2)
    
    driver.find_element(By.ID, "remove-sauce-labs-backpack").click()
    time.sleep(2)
    
    # kiểm tra giỏ hàng trống (không có badge số lượng)
    try:
        cart_badge = driver.find_element(By.CSS_SELECTOR, ".shopping_cart_badge")
        assert False, "Giỏ hàng vẫn còn sản phẩm"
    except NoSuchElementException:
        assert True

# thêm 1 sản phẩm vào giỏ hàng rồi xóa từ trang danh mục
def test_remove_product_from_inventory_page(driver):
    login_user(driver)
    
    driver.find_element(By.ID, "add-to-cart-sauce-labs-backpack").click()
    time.sleep(1)
    
    # kiểm tra có badge số lượng ứng với số sản phẩm đã thêm (=1)
    cart_badge = driver.find_element(By.CSS_SELECTOR, ".shopping_cart_badge")
    assert cart_badge.text == "1"
    
    # xóa sản phẩm từ trang danh mục (nút Remove)
    driver.find_element(By.ID, "remove-sauce-labs-backpack").click()
    time.sleep(2)
    
    try:
        cart_badge = driver.find_element(By.CSS_SELECTOR, ".shopping_cart_badge")
        assert False, "Giỏ hàng vẫn còn sản phẩm"
    except NoSuchElementException:
        assert True