import sqlite3
import sqlite3
from search_engine import extract_filters


def search_properties(filters: dict) -> list:
    """
    تاخذ dictionary من الفلاتر (ناتج extract_filters) وترجع
    قائمة بالعقارات المطابقة من قاعدة البيانات الحقيقية.
    """
    conn = sqlite3.connect("real_estate.db")
    cursor = conn.cursor()

    # نبدأ باستعلام أساسي، ونضيف شروط WHERE حسب الفلاتر الموجودة فعلياً
    query = "SELECT id, city, neighborhood, type, purpose, area, rooms, price FROM properties WHERE 1=1"
    params = []

    if "city" in filters:
        query += " AND city = ?"
        params.append(filters["city"])

    if "neighborhood" in filters:
        query += " AND neighborhood = ?"
        params.append(filters["neighborhood"])

    if "type" in filters:
        query += " AND type = ?"
        params.append(filters["type"])

    if "purpose" in filters:
        query += " AND purpose = ?"
        params.append(filters["purpose"])

    if "rooms" in filters:
        query += " AND rooms BETWEEN ? AND ?"
        params.append(filters["rooms"] - 1)
        params.append(filters["rooms"] + 1)
    # المساحة والسعر: نسمح بهامش تفاوت (مو تطابق تام)
    if "area" in filters:
        margin = filters["area"] * 0.25
        query += " AND area BETWEEN ? AND ?"
        params.append(filters["area"] - margin)
        params.append(filters["area"] + margin)

    if "price" in filters:
        margin = filters["price"] * 0.3
        query += " AND price BETWEEN ? AND ?"
        params.append(filters["price"] - margin)
        params.append(filters["price"] + margin)

    cursor.execute(query, params)
    rows = cursor.fetchall()

    # لو فيه فلتر مميزات، نفلتر النتائج يدوياً بعد ما نجيب مميزات كل عقار
    results = []
    for row in rows:
        property_id = row[0]
        cursor.execute("""
            SELECT features.name FROM features
            JOIN property_features ON features.id = property_features.feature_id
            WHERE property_features.property_id = ?
        """, (property_id,))
        prop_features = [f[0] for f in cursor.fetchall()]

        if "features" in filters:
            if not all(f in prop_features for f in filters["features"]):
                continue

        results.append({
            "id": row[0],
            "city": row[1],
            "neighborhood": row[2],
            "type": row[3],
            "purpose": row[4],
            "area": row[5],
            "rooms": row[6],
            "price": row[7],
            "features": prop_features,
        })

    conn.close()
    return results


if __name__ == "__main__":
    test_queries = [
        "شقة في الرياض حي الملقا 200 متر ثلاث غرف مع حوش",
        "فيلا في جدة حي الروضة اربع غرف مسبح",
        "شقة للإيجار في الدمام قريب من 400 الف",
    ]

    for q in test_queries:
        print("النص:", q)
        filters = extract_filters(q)
        print("الفلاتر:", filters)
        results = search_properties(filters)
        print("عدد النتائج:", len(results))
        for r in results[:3]:
            print("  ->", r)
        print("-" * 40)