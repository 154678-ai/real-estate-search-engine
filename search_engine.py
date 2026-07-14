import re

# ---------- قواميس التعرف ----------

cities = ["الرياض", "جدة", "الدمام", "الخبر", "مكة", "المدينة", "الطائف", "أبها"]

neighborhoods = [
    "الملقا", "النرجس", "الياسمين", "حطين", "العليا", "قرطبة", "الربوة",
    "الروضة", "الشاطئ", "السلامة", "النعيم", "الصفا",
    "الشاطئ الغربي", "الفيصلية",
    "الثقبة", "العقربية", "الراكة",
    "العزيزية", "الشوقية",
    "العوالي", "قباء",
]

property_types = ["شقة", "فيلا", "دور", "عمارة", "أرض"]

features_list = ["حوش", "مصعد", "موقف", "مسبح", "غرفة خادمة", "مجلس", "دخول خاص", "إطلالة بحرية"]

word_numbers = {
    "واحد": 1, "اثنين": 2, "اثنتين": 2,
    "ثلاث": 3, "ثلاثة": 3,
    "اربع": 4, "أربع": 4, "اربعة": 4, "أربعة": 4,
    "خمس": 5, "خمسة": 5,
    "ست": 6, "ستة": 6,
}


def extract_filters(text: str) -> dict:
    """
    تاخذ نص عربي حر وتطلع منه فلاتر بحث منظمة.
    مثال: "شقة في الرياض حي الملقا 200 متر ثلاث غرف مع حوش"
    ترجع: {"city": "الرياض", "neighborhood": "الملقا", "type": "شقة",
            "area": 200, "rooms": 3, "features": ["حوش"]}
    """
    filters = {}
    t = text.strip()

    # المدينة
    for city in cities:
        if city in t:
            filters["city"] = city
            break

    # الحي
    for neigh in neighborhoods:
        if neigh in t:
            filters["neighborhood"] = neigh
            break

    # نوع العقار
    for ptype in property_types:
        if ptype in t:
            filters["type"] = ptype
            break

    # الغرض: بيع أو إيجار
    if "إيجار" in t or "ايجار" in t or "تأجير" in t:
        filters["purpose"] = "إيجار"
    elif "بيع" in t or "تمليك" in t:
        filters["purpose"] = "بيع"

    # المساحة (رقم متبوع بـ "م" أو "متر")
    area_match = re.search(r"(\d+)\s*(م(?:تر)?)", t)
    if area_match:
        filters["area"] = int(area_match.group(1))

    # عدد الغرف (رقم أو كلمة عربية)
    rooms_match = re.search(r"(\d+)\s*(غرف|غرفة)", t)
    if rooms_match:
        filters["rooms"] = int(rooms_match.group(1))
    else:
        for word, num in word_numbers.items():
            if f"{word} غرف" in t or f"{word} غرفة" in t:
                filters["rooms"] = num
                break

    # السعر (بالألف أو المليون)
    price_thousand = re.search(r"(\d+)\s*(الف|ألف)", t)
    price_million = re.search(r"(\d+(\.\d+)?)\s*مليون", t)
    if price_thousand:
        filters["price"] = int(price_thousand.group(1)) * 1000
    elif price_million:
        filters["price"] = float(price_million.group(1)) * 1_000_000

    # المميزات (يمكن أكثر من وحدة)
    found_features = [f for f in features_list if f in t]
    if found_features:
        filters["features"] = found_features

    return filters


# ---------- اختبار سريع عند تشغيل الملف مباشرة ----------
if __name__ == "__main__":
    test_queries = [
        "شقة في الرياض حي الملقا 200 متر ثلاث غرف مع حوش",
        "فيلا في جدة حي الروضة اربع غرف مسبح",
        "شقة للإيجار في الدمام قريب من 400 الف",
        "دور في الرياض حي النرجس مع دخول خاص وموقف",
    ]

    for q in test_queries:
        print("النص:", q)
        print("الفلاتر:", extract_filters(q))
        print("-" * 40)