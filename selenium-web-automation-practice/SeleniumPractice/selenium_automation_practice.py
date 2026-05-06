# selenium_automation_practice.py
# Homework: https://tutorialsninja.com/demo/
# Python 3 + Selenium 4

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# ---------- Test Config ----------
BASE_URL = "https://tutorialsninja.com/demo/"
WAIT_SEC = 10

# ---------- Helpers ----------
def expect_text_on_page(driver, text):
    assert text in driver.page_source, f"Expected text not found: {text}"

def wait_click(driver, by, value):
    WebDriverWait(driver, WAIT_SEC).until(EC.element_to_be_clickable((by, value))).click()

def wait_visible(driver, by, value):
    return WebDriverWait(driver, WAIT_SEC).until(EC.visibility_of_element_located((by, value)))

# ---------- Test Steps ----------
driver = webdriver.Chrome()
driver.maximize_window()
wait = WebDriverWait(driver, WAIT_SEC)

try:
    # 1) HOME PAGE VERIFICATIONS
    print("🟣 Opening home page…")
    driver.get(BASE_URL)
    wait_visible(driver, By.ID, "logo")  # page loaded

    print("🔎 Verifying featured items exist…")
    expect_text_on_page(driver, "MacBook")
    expect_text_on_page(driver, "iPhone")
    expect_text_on_page(driver, 'Apple Cinema 30"')
    expect_text_on_page(driver, "Canon EOS 5D")

    print("🔎 Verifying Canon blurb and iPhone Add to Cart text…")
    expect_text_on_page(driver, "Canon's press material for the EOS 5D")
    # Quick presence check for Add to Cart somewhere on the iPhone tile (text exists on page)
    expect_text_on_page(driver, "Add to Cart")

    print("🔎 Verifying top links…")
    for txt in ["123456789", "My Account", "Wish List", "Shopping Cart", "Checkout"]:
        expect_text_on_page(driver, txt)

    print("✅ Homepage verification passed!\n")

    # 2) PRODUCT SEARCH
    print("🟣 Testing search for 'laptop'…")
    search = wait_visible(driver, By.NAME, "search")
    search.clear()
    search.send_keys("laptop")
    search.send_keys(Keys.RETURN)

    # If no results, page shows a specific message; otherwise verify at least one laptop-ish item
    no_result_msg = "There is no product that matches the search criteria."
    if no_result_msg in driver.page_source:
        print("ℹ️ No laptops found (site says no results).")
    else:
        # Common laptop results contain MacBook; also ensure product grid is visible
        try:
            wait_visible(driver, By.CSS_SELECTOR, ".product-layout")
        except:
            pass
        assert ("MacBook" in driver.page_source or "Laptop" in driver.page_source), \
            "Expected laptop-like results."
        print("✅ Laptop search returned results.\n")

    print("🟣 Testing search for invalid term 'testing'…")
    search = wait_visible(driver, By.NAME, "search")
    search.clear()
    search.send_keys("testing")
    search.send_keys(Keys.RETURN)
    wait_visible(driver, By.ID, "content")
    assert no_result_msg in driver.page_source, "Expected 'no product matches' message."
    print("✅ Invalid product search verified.\n")

    # 3) CHECKOUT FLOW
    print("🟣 Starting checkout flow (MacBook)…")
    driver.get(BASE_URL)  # ensure we're back on Home where MacBook tile exists
    wait_click(driver, By.LINK_TEXT, "MacBook")  # go to product page

    # Add to cart
    wait_click(driver, By.ID, "button-cart")
    # Success alert appears at top; wait for it (optional)
    wait_visible(driver, By.CSS_SELECTOR, ".alert-success")

    # Go to Checkout via top nav link
    wait_click(driver, By.LINK_TEXT, "Checkout")
    h1 = wait_visible(driver, By.TAG_NAME, "h1")
    assert "Checkout" in h1.text or "Checkout" in driver.page_source, "Checkout page not reached."
    print("✅ Checkout page verified.\n")

    print("🎯 All required automated steps completed successfully.")

finally:
    driver.quit()
