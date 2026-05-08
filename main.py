import csv, time, random
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from config import TARGET_STAR, OUTPUT_FILE, MAX_PAGES, PRODUCT_URL
from driver_setup import create_driver
from cookies import save_cookies, load_cookies
from helpers import (
    human_delay, human_scroll,
    get_star_count, get_comment_text,
    find_reviews, click_next_page,
    click_star_filter, click_co_binh_luan,
)

# ── KHỞI ĐỘNG ─────────────────────────────────────────────────────────────────
driver = create_driver()

if not load_cookies(driver):
    driver.get("https://shopee.vn/buyer/login")
    print("👤 Đăng nhập thủ công. Bạn có 60 giây...")
    time.sleep(60)
    save_cookies(driver)

driver.get(PRODUCT_URL)
human_delay(3, 5)

if "captcha" in driver.current_url or "verify" in driver.current_url:
    print("🛑 Bị CAPTCHA! Giải tay rồi nhấn Enter...")
    input("Nhấn Enter sau khi xong: ")

# ── SCROLL & FILTER ───────────────────────────────────────────────────────────
print("📜 Cuộn xuống khu vực đánh giá...")
human_scroll(driver, times=10)

print("📜 Scroll đến khu vực filter đánh giá...")
try:
    rating_section = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.CSS_SELECTOR, ".product-rating-overview__filters"))
    )
    driver.execute_script("arguments[0].scrollIntoView({block:'center'});", rating_section)
    human_delay(1.5, 2.5)
except:
    pass

click_co_binh_luan(driver)
click_star_filter(driver, TARGET_STAR)

# ── SCRAPING ──────────────────────────────────────────────────────────────────
with open(OUTPUT_FILE, "w", encoding="utf-8-sig", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["comment", "rating"])
    total = 0

    for page in range(1, MAX_PAGES + 1):
        print(f"\n📄 [{TARGET_STAR}⭐] Trang {page}/{MAX_PAGES}...")

        try:
            WebDriverWait(driver, 15).until(
                EC.presence_of_element_located((By.CSS_SELECTOR,
                    ".shopee-product-comment-list, [data-testid='pdp-review-item']"
                ))
            )
        except:
            print("❌ Timeout. Dừng.")
            break

        driver.execute_script("window.scrollBy(0, 200);")
        human_delay(1, 2)

        reviews = find_reviews(driver)
        if not reviews:
            print("⚠️ Không có review. Dừng.")
            break

        page_count = 0
        for review in reviews:
            try:
                comment = get_comment_text(review)
                stars   = get_star_count(review)
                if comment:
                    writer.writerow([comment, stars])
                    page_count += 1
            except:
                continue

        total += page_count
        print(f"✅ Trang {page}: {page_count} dòng | Tổng: {total}")

        if page % 10 == 0:
            wait = random.uniform(8, 15)
            print(f"😴 Nghỉ {wait:.1f}s sau {page} trang...")
            time.sleep(wait)

        if not click_next_page(driver):
            print("🏁 Hết trang.")
            break

        human_delay(3, 6)

try:
    driver.quit()
except Exception:
    pass

print(f"\n🎉 [{TARGET_STAR}⭐] Xong! {total} reviews → {OUTPUT_FILE}")