from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from search_engine import extract_filters
from db_search import search_properties

app = FastAPI()

# نسمح للواجهة (HTML) بالتواصل مع هذا الـ API من أي مصدر
# ملاحظة: هذا مناسب فقط لمرحلة التطوير، وليس للاستخدام في بيئة إنتاج حقيقية
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/search")
def search(q: str):
    """
    مثال على الاستخدام:
    http://127.0.0.1:8000/search?q=شقة في الرياض حي الملقا 200 متر
    """
    filters = extract_filters(q)
    results = search_properties(filters)
    return {
        "query": q,
        "filters": filters,
        "count": len(results),
        "results": results,
    }