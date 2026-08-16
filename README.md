# 📚 Book Archive REST API

FastAPI, SQLAlchemy ORM ve SQLite kullanılarak geliştirilmiş modüler bir Kitap Arşivi REST API servisi.

## 🚀 Özellikler
- **CRUD İşlemleri:** Kitap ekleme, listeleme, filtreleme ve silme.
- **Dinamik Filtreleme & Sayfalama:** `skip`, `limit`, `author` ve `genre` parametreleri ile SQL sorguları.
- **Tip Doğrulama:** Pydantic şemaları ile veri doğrulaması.
- **İnteraktif Dokümantasyon:** Swagger UI (`/docs`) ve ReDoc (`/redoc`) desteği.

## 🛠️ Teknolojiler
- Python 3
- FastAPI
- SQLAlchemy (ORM)
- SQLite
- Uvicorn

## 📂 Proje Yapısı
```text
py_kitap/
├── database.py   # Veritabanı motoru ve oturum yönetimi
├── models.py     # SQLAlchemy ORM modelleri
├── schemas.py    # Pydantic veri şemaları
├── crud.py       # Veritabanı sorgu fonksiyonları
├── main.py       # API Endpoint yönlendirmeleri
├── requirements.txt
└── README.md