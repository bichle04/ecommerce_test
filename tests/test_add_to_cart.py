import pytest
import time
from selenium.webdriver.common.by import By
from conftest import login_user

# thêm 1 sản phẩm vào giỏ hàng
def test_add_single_product_to_cart(driver):
    login_user(driver)
    
    driver.find_element(By.ID, "add-to-cart-sauce-labs-backpack").click()
    time.sleep(2)
    
    # kiểm tra số lượng trên icon cart
    cart_badge = driver.find_element(By.CSS_SELECTOR, ".shopping_cart_badge")
    assert cart_badge.text == "1"

# kiểm tra sản phẩm trong trang giỏ hàng
def test_verify_product_in_cart_page(driver):
    login_user(driver)
    
    driver.find_element(By.ID, "add-to-cart-sauce-labs-backpack").click()
    time.sleep(1)
    
    # vào trang giỏ hàng
    driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()
    time.sleep(2)
    
    # kiểm tra sản phẩm có trong giỏ
    product_name = driver.find_element(By.CLASS_NAME, "inventory_item_name")
    assert "Sauce Labs Backpack" in product_name.text

# thêm nhiều sản phẩm khác nhau
@pytest.mark.parametrize("product_count", [2, 3, 4])
def test_add_multiple_products(driver, product_count):
    login_user(driver)
    
    products = [
        "add-to-cart-sauce-labs-backpack",
        "add-to-cart-sauce-labs-bike-light", 
        "add-to-cart-sauce-labs-bolt-t-shirt",
        "add-to-cart-sauce-labs-fleece-jacket"
    ]
    
    for i in range(product_count):
        driver.find_element(By.ID, products[i]).click()
        time.sleep(1)
    
    time.sleep(2)
    
    # kiểm tra số lượng trên icon cart
    cart_badge = driver.find_element(By.CSS_SELECTOR, ".shopping_cart_badge")
    assert cart_badge.text == str(product_count)