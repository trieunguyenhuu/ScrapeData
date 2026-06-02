import csv
import re
import os

INPUT_FILE    = "dataset1.csv"
TEENCODE_FILE = "teencode.csv"
OUTPUT_FILE   = "dataset_cleaned.csv"
MIN_LENGTH    = 10

# ── ĐỌC TỪ ĐIỂN TEENCODE ──────────────────────────────────────────────────────
def load_teencode(filepath):
    teencode_dict = {}
    with open(filepath, encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        for row in reader:
            teencode_col = row.get("Teencode", "").strip()
            chuan_hoa    = row.get("Chuẩn hóa", "").strip()
            if not teencode_col or not chuan_hoa:
                continue
            for word in teencode_col.split(","):
                word = word.strip().lower()
                if word:
                    teencode_dict[word] = chuan_hoa.lower()
    print(f"📖 Đã load {len(teencode_dict)} teencode.")
    return teencode_dict

# ── TIÊU CHÍ XÓA CẢ DÒNG ─────────────────────────────────────────────────────

def is_too_short(text):
    return len(text.strip()) < MIN_LENGTH

def has_url(text):
    return bool(re.search(r'https?://\S+|www\.\S+', text))

def is_only_numbers(text):
    return bool(re.match(r'^\d+$', text.strip()))

def has_datetime(text):
    return bool(re.search(r'\d{4}-\d{2}-\d{2}', text))

def has_blacklist_word(text):
    blacklist = ["JBAGY", "jbagy", "tiktok", "facebook"]
    return any(word in text for word in blacklist)

def has_quote_chars(text):
    return '"' in text or "'" in text

def is_meaningless(text):
    letters = re.findall(r'[a-zA-ZÀ-ỹ]', text)
    if not letters:
        return True
    ratio = len(letters) / len(text.strip())
    if ratio < 0.4:
        return True
    vowels = re.findall(r'[aeiouăâêôơưáàảãạéèẻẽẹíìỉĩịóòỏõọúùủũụýỳỷỹỵ]', text.lower())
    if len(vowels) < 2:
        return True
    return False

def should_remove(text):
    if not text or is_too_short(text):
        return True, "quá ngắn"
    if has_url(text):
        return True, "chứa URL"
    if is_only_numbers(text):
        return True, "toàn số"
    if has_datetime(text):
        return True, "chứa ngày tháng"
    if has_blacklist_word(text):
        return True, "chứa từ cấm (JBAGY)"
    if has_quote_chars(text):
        return True, "chứa ký tự \" hoặc '"
    if is_meaningless(text):
        return True, "vô nghĩa"
    return False, ""

# ── XỬ LÝ NỘI DUNG ───────────────────────────────────────────────────────────

def remove_special_chars(text):
    text = re.sub(r'[#@\-_\*\^\%\$\!\?\(\)\[\]\{\}\\\/\|<>=\+~`]', ' ', text)
    text = re.sub(r'\s+', ' ', text).strip()
    return text

def apply_teencode(text, teencode_dict):
    words = text.split()
    result = []
    for word in words:
        clean_word = word.lower().strip(".,!?;:")
        if clean_word in teencode_dict:
            result.append(teencode_dict[clean_word])
        else:
            result.append(word)
    return ' '.join(result)

def normalize(text, teencode_dict):
    text = text.lower()
    text = re.sub(r'https?://\S+|www\.\S+', '', text)
    text = remove_special_chars(text)
    text = apply_teencode(text, teencode_dict)
    text = re.sub(r'\s+', ' ', text).strip()
    return text

# ── MAIN ──────────────────────────────────────────────────────────────────────
def main():
    if not os.path.exists(INPUT_FILE):
        print(f"❌ Không tìm thấy: {INPUT_FILE}")
        return
    if not os.path.exists(TEENCODE_FILE):
        print(f"❌ Không tìm thấy: {TEENCODE_FILE}")
        return

    teencode_dict = load_teencode(TEENCODE_FILE)

    kept    = 0
    removed = 0
    reasons = {}
    seen    = set()

    with open(INPUT_FILE, encoding="utf-8-sig") as infile, \
         open(OUTPUT_FILE, "w", encoding="utf-8-sig", newline="") as outfile:

        reader = csv.DictReader(infile)
        writer = csv.DictWriter(outfile, fieldnames=["comment", "rating"])
        writer.writeheader()

        for row in reader:
            comment = row.get("comment", "").strip()
            rating  = row.get("rating", "")

            # Kiểm tra xóa trước
            remove, reason = should_remove(comment)
            if remove:
                removed += 1
                reasons[reason] = reasons.get(reason, 0) + 1
                continue

            # Normalize
            comment = normalize(comment, teencode_dict)

            # Kiểm tra lại sau normalize
            if is_too_short(comment):
                removed += 1
                reasons["quá ngắn sau normalize"] = reasons.get("quá ngắn sau normalize", 0) + 1
                continue

            # Xóa trùng lặp
            if comment in seen:
                removed += 1
                reasons["trùng lặp"] = reasons.get("trùng lặp", 0) + 1
                continue
            seen.add(comment)

            writer.writerow({"comment": comment, "rating": rating})
            kept += 1

    print(f"\n✅ Xong!")
    print(f"   Giữ lại : {kept} dòng")
    print(f"   Đã xóa  : {removed} dòng")
    print(f"   Chi tiết:")
    for reason, count in reasons.items():
        print(f"     - {reason}: {count} dòng")
    print(f"\n📁 Output: {OUTPUT_FILE}")

if __name__ == "__main__":
    main()