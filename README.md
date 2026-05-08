# 🛍️ Shopee Review Scraper

> Tool tự động scrape dữ liệu đánh giá sản phẩm từ Shopee — phục vụ phân tích cảm xúc (Sentiment Analysis).

---

## 📁 Cấu trúc project

```
CRAWL/
├── config.py               # Cấu hình URL, số sao, output
├── cookies.py              # Lưu & load cookies đăng nhập
├── driver_setup.py         # Khởi động Chrome (undetected)
├── helpers.py              # Các hàm hỗ trợ scraping
├── main.py                 # Chạy scraper chính
├── requirements.txt
└── .gitignore
```

---

## ⚙️ Cài đặt

**Yêu cầu:** Python 3.10+, Google Chrome

```bash
# 1. Clone repo
git clone https://github.com/trieunguyenhuu/ScrapeData.git
cd ScrapeData

# 2. Tạo môi trường ảo
python -m venv venv
venv\Scripts\activate       # Windows
# source venv/bin/activate  # macOS/Linux

# 3. Cài dependencies
pip install -r requirements.txt
```

---

## 🚀 Sử dụng

### 1. Scrape đánh giá theo số sao

```bash
python main.py <1|2|3|4|5>
```

Ví dụ — scrape tất cả đánh giá 1 sao:

```bash
python main.py 1
```

> Lần đầu chạy sẽ mở Chrome để đăng nhập thủ công. Sau đó cookies được lưu lại tự động.

Output: `shopee_1sao.csv`

---

## 📦 Dependencies

| Package | Mục đích |
|---|---|
| `selenium` | Điều khiển trình duyệt |
| `undetected-chromedriver` | Bypass anti-bot của Shopee |
| `chardet` | Tự động detect encoding file |

---

## 📌 Lưu ý

- Chỉnh `PRODUCT_URL` trong `config.py` để scrape sản phẩm khác
- File `shopee_cookies.json` được tạo tự động sau lần đăng nhập đầu tiên
- Nếu bị CAPTCHA, script sẽ dừng và chờ giải thủ công

---

## 👤 Tác giả

**Nguyen Huu Trieu** — [@trieunguyenhuu](https://github.com/trieunguyenhuu)
```