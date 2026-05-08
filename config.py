import sys

if len(sys.argv) < 2 or sys.argv[1] not in ["1","2","3","4","5"]:
    print("❌ Dùng: python main.py <1|2|3|4|5>")
    sys.exit(1)

TARGET_STAR = int(sys.argv[1])
OUTPUT_FILE = f"shopee_{TARGET_STAR}sao.csv"
MAX_PAGES   = 50
PRODUCT_URL = "https://shopee.vn/Qu%E1%BA%A7n-t%C3%A2y-nam-h%C3%A0n-qu%E1%BB%91c-JBAGY-d%C3%A1ng-baggy-v%E1%BA%A3i-co-gi%C3%A3n-d%C3%A0y-d%E1%BA%B7n-d%C3%A1ng-su%C3%B4ng-%E1%BB%91ng-r%E1%BB%99ng-m%C3%A0u-%C4%91en-kem-JA0101-i.259681663.4649188271"
COOKIE_FILE = "shopee_cookies.json"

print(f"⭐ Chế độ: Lọc {TARGET_STAR} sao | File output: {OUTPUT_FILE}")