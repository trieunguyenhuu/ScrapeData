import json, os, time

COOKIE_FILE = "shopee_cookies.json"

def save_cookies(driver):
    with open(COOKIE_FILE, "w") as f:
        json.dump(driver.get_cookies(), f)
    print("💾 Đã lưu cookies.")

def load_cookies(driver):
    if not os.path.exists(COOKIE_FILE):
        return False
    driver.get("https://shopee.vn")
    time.sleep(3)
    with open(COOKIE_FILE) as f:
        for cookie in json.load(f):
            try:
                driver.add_cookie(cookie)
            except:
                continue
    driver.refresh()
    time.sleep(4)
    print("🍪 Đã load cookies.")
    return True