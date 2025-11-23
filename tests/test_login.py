import pytest
from selenium.webdriver.common.by import By
from conftest import login_user

@pytest.mark.parametrize("username,password,expected", [
    ("standard_user", "secret_sauce", True),
    ("standard_user", "wrong_password", False),
    ("wrong_user", "secret_sauce", False),  
    ("wrong_user", "wrong_password", False),
    ("", "", False)
])
def test_login(driver, username, password, expected):
    login_user(driver, username, password)
    
    if expected:
        assert "inventory.html" in driver.current_url
    else:
        error_message = driver.find_element(By.CSS_SELECTOR, "[data-test='error']")
        assert error_message.is_displayed()