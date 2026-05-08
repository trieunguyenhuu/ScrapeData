import time, random
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def human_delay(a=1.5, b=3.5):
    time.sleep(random.uniform(a, b))


def human_scroll(driver, times=10):
    for _ in range(times):
        driver.execute_script(f"window.scrollBy(0, {random.randint(300,700)});")
        time.sleep(random.uniform(0.5, 1.2))


def get_star_count(review_el):
    try:
        el = review_el.find_element(
            By.XPATH, ".//*[contains(@aria-label,'sao') or contains(@aria-label,'star')]"
        )
        label = el.get_attribute("aria-label") or ""
        for w in label.split():
            if w.isdigit():
                return int(w)
    except:
        pass
    try:
        row = review_el.find_element(
            By.XPATH, ".//*[contains(@class,'rating') or contains(@class,'star')]"
        )
        return len(row.find_elements(By.XPATH, ".//svg | .//img"))
    except:
        return 0


def get_comment_text(review_el):
    for sel in [
        "[data-testid='pdp-review-item-content']",
        "div[class*='content']",
        "div[class*='comment']",
        "div.YNedDV",
    ]:
        try:
            text = review_el.find_element(By.CSS_SELECTOR, sel).text.strip()
            if text:
                return text
        except:
            continue
    lines = [l.strip() for l in review_el.text.splitlines() if len(l.strip()) > 15]
    return " ".join(lines)


def find_reviews(driver):
    for sel in [
        ".shopee-product-comment-list > div",
        "[data-testid='pdp-review-item']",
        "div[class*='review-item']",
        ".q2b7Oq",
    ]:
        items = driver.find_elements(By.CSS_SELECTOR, sel)
        if items:
            print(f"  → {len(items)} review | selector: {sel}")
            return items
    return []


def click_next_page(driver):
    for sel in [
        "button.shopee-icon-button--right",
        "[data-testid='pdp-review-next-page']",
        ".shopee-page-controller button:last-child",
    ]:
        try:
            btn = driver.find_element(By.CSS_SELECTOR, sel)
            if btn.get_attribute("disabled") is not None:
                return False
            driver.execute_script("arguments[0].click();", btn)
            return True
        except:
            continue
    return False


def click_star_filter(driver, star: int):
    xpaths = [
        f"//div[contains(@class,'product-rating-overview__filter')]//span[contains(text(),'{star} Sao')]/..",
        f"//div[contains(@class,'product-rating-overview__filter') and .//span[contains(text(),'{star} Sao')]]",
        f"//span[contains(text(),'{star} Sao')]/parent::div[contains(@class,'product-rating-overview__filter')]",
    ]
    for xp in xpaths:
        try:
            btn = WebDriverWait(driver, 8).until(
                EC.element_to_be_clickable((By.XPATH, xp))
            )
            driver.execute_script("arguments[0].scrollIntoView({block:'center'});", btn)
            time.sleep(0.5)
            driver.execute_script("arguments[0].click();", btn)

            time.sleep(1.5)
            active_check = driver.find_elements(
                By.XPATH,
                f"//div[contains(@class,'product-rating-overview__filter--active')]//span[contains(text(),'{star} Sao')]"
            )
            if active_check:
                print(f"✅ Đã bấm & xác nhận lọc {star} sao thành công.")
            else:
                print(f"⚠️ Đã click nhưng chưa thấy active class. Thử lại...")
                driver.execute_script("arguments[0].click();", btn)

            human_delay(2, 4)
            return True
        except Exception as e:
            print(f"  XPath thử: {xp[:60]}... → {e}")
            continue

    print(f"⚠️ Không tìm thấy nút lọc {star} sao.")
    return False


def click_co_binh_luan(driver):
    for xp in ["//*[normalize-space()='Có Bình Luận']", "//div[contains(text(),'Có Bình Luận')]"]:
        try:
            btn = WebDriverWait(driver, 5).until(EC.element_to_be_clickable((By.XPATH, xp)))
            driver.execute_script("arguments[0].click();", btn)
            print("✅ Đã bấm 'Có Bình Luận'.")
            human_delay(2, 3)
            return True
        except:
            continue
    return False