import sqlite3
import random

conn = sqlite3.connect("real_estate.db")
cursor = conn.cursor()

# مسح البيانات القديمة لو موجودة (عشان نقدر نعيد التوليد بدون تكرار)
cursor.execute("DELETE FROM property_features")
cursor.execute("DELETE FROM properties")
conn.commit()

# الأحياء حسب كل مدينة
city_neighborhoods = {
    "الرياض": ["الملقا", "النرجس", "الياسمين", "حطين", "العليا", "قرطبة", "الربوة"],
    "جدة": ["الروضة", "الشاطئ", "السلامة", "النعيم", "الصفا"],
    "الدمام": ["الفيصلية", "الشاطئ الغربي", "الروضة"],
    "الخبر": ["الثقبة", "العقربية", "الراكة"],
    "مكة": ["العزيزية", "الشوقية"],
    "المدينة": ["العوالي", "قباء"],
}

types = ["شقة", "فيلا", "دور", "عمارة"]
purposes = ["بيع", "إيجار"]
all_features = ["حوش", "مصعد", "موقف", "مسبح", "غرفة خادمة", "مجلس", "دخول خاص", "إطلالة بحرية"]

# نطاقات منطقية لكل نوع عقار (مساحة، غرف، سعر تقريبي)
type_ranges = {
    "شقة":   {"area": (90, 220),  "rooms": (2, 4), "price_per_m": (2500, 5000)},
    "فيلا":  {"area": (300, 500), "rooms": (4, 7), "price_per_m": (5000, 8000)},
    "دور":   {"area": (180, 300), "rooms": (3, 5), "price_per_m": (3500, 6000)},
    "عمارة": {"area": (500, 900), "rooms": (0, 0), "price_per_m": (4000, 7000)},
}

def generate_property():
    city = random.choice(list(city_neighborhoods.keys()))
    neighborhood = random.choice(city_neighborhoods[city])
    ptype = random.choice(types)
    purpose = random.choice(purposes)

    ranges = type_ranges[ptype]
    area = random.randint(*ranges["area"])
    rooms = random.randint(*ranges["rooms"]) if ranges["rooms"][1] > 0 else None
    price_per_m = random.randint(*ranges["price_per_m"])
    price = area * price_per_m

    # الإيجار غالباً سعره السنوي أقل بكثير من سعر البيع
    if purpose == "إيجار":
        price = int(price * 0.06)

    # عدد عشوائي من المميزات (1 إلى 4)
    features = random.sample(all_features, k=random.randint(1, 4))

    return {
        "city": city,
        "neighborhood": neighborhood,
        "type": ptype,
        "purpose": purpose,
        "area": area,
        "rooms": rooms,
        "price": price,
        "features": features,
    }

# توليد 100 عقار
NUM_PROPERTIES = 800

for _ in range(NUM_PROPERTIES):
    p = generate_property()

    cursor.execute("""
        INSERT INTO properties (city, neighborhood, type, purpose, area, rooms, price)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (p["city"], p["neighborhood"], p["type"], p["purpose"], p["area"], p["rooms"], p["price"]))

    property_id = cursor.lastrowid

    for feature_name in p["features"]:
        cursor.execute("SELECT id FROM features WHERE name = ?", (feature_name,))
        feature_id = cursor.fetchone()[0]
        cursor.execute("""
            INSERT INTO property_features (property_id, feature_id)
            VALUES (?, ?)
        """, (property_id, feature_id))

conn.commit()

cursor.execute("SELECT COUNT(*) FROM properties")
count = cursor.fetchone()[0]
print("Properties inserted:", count)

conn.close()