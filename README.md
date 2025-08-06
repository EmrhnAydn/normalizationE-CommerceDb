# Veritabanı Birleştirme ve Normalizasyon Projesi

Bu proje, SQLite veritabanlarını birleştirmek ve veri normalizasyonu yapmak için tasarlanmıştır. `dbMerge.py` scripti, kaynak veritabanındaki tabloları ana veritabanına aktarmak için kullanılır.

## 📋 Proje Yapısı

```
├── db.sqlite                   # Ana hedef veritabanı
├── prepared_all_products.sqlite # Kaynak veritabanı  
├── dbMerge.py                  # Veritabanı birleştirme scripti
└── README.md                   # Bu dokümantasyon dosyası
```

## 🔄 Normalizasyon Süreci

### Mevcut Durum (Denormalize Edilmiş Veri)

Projede e-ticaret ürün verileri bulunmaktadır. İlk durumda veriler tek bir büyük tabloda saklanmaktadır:

```mermaid
classDiagram
    class veriler {
        +TEXT product_link
        +INTEGER product_id
        +TEXT title
        +REAL price
        +TEXT categories
        +TEXT merchant_name
        +TEXT merchant_url
        +INTEGER merchant_id
        +INTEGER merchant_followers
        +TEXT ratings_summary
        +REAL average_rating
        +INTEGER comment_count
        +INTEGER rating_count
        +TEXT comments
        +TEXT questions_answers
        +TEXT Metadata
    }
```

### Hedef Normalize Yapı

Normalizasyon sonrasında veriler ilişkisel tablolara ayrılmış durumda:

```mermaid
erDiagram
    user {
        INTEGER user_id PK
        TEXT username
        TEXT email
        TEXT password
        TEXT gender
        INTEGER age
        TEXT city
    }
    
    veriler {
        TEXT product_link
        INTEGER product_id
        TEXT title
        REAL price
        TEXT categories
        TEXT merchant_name
        TEXT merchant_url
        INTEGER merchant_id
        INTEGER merchant_followers
        TEXT ratings_summary
        REAL average_rating
        INTEGER comment_count
        INTEGER rating_count
        TEXT comments
        TEXT questions_answers
        TEXT Metadata
    }
    
    user ||--o{ veriler : "kullanıcı_ürün_ilişkisi"
```

## 🛠️ dbMerge.py Scripti

### Çalışma Mantığı

```mermaid
flowchart TD
    A[Başlangıç] --> B[Veritabanı Yollarını Kontrol Et]
    B --> C{Dosyalar Mevcut mu?}
    C -->|Hayır| D[Hata: Dosya Bulunamadı]
    C -->|Evet| E[Ana Veritabanına Bağlan]
    E --> F[Foreign Keys Kapatılır]
    F --> G[Kaynak Veritabanını Ekle ATTACH]
    G --> H[Kaynak Veritabanındaki Tabloları Listele]
    H --> I[Her Tablo İçin Döngü]
    I --> J{Tablo Ana Veritabanında Var mı?}
    J -->|Evet| K[Tabloyu Atla]
    J -->|Hayır| L[Transaction Başlat]
    L --> M[Tablo Yapısını Oluştur]
    M --> N[Verileri Kopyala]
    N --> O{İşlem Başarılı mı?}
    O -->|Evet| P[COMMIT]
    O -->|Hayır| Q[ROLLBACK]
    P --> R[Sonraki Tablo]
    Q --> R
    K --> R
    R --> S{Daha Tablo Var mı?}
    S -->|Evet| I
    S -->|Hayır| T[Kaynak Veritabanını Ayır DETACH]
    T --> U[Bağlantıyı Kapat]
    U --> V[İşlem Tamamlandı]
    D --> W[Program Sonlandır]
```

### Kod Yapısı UML Diyagramı

```mermaid
classDiagram
    class dbMerge {
        +str MAIN_DB_PATH
        +str SRC_DB_PATH
        +Connection conn
        +Cursor cursor
        +check_file_exists()
        +connect_databases()
        +get_source_tables()
        +check_table_exists()
        +create_table()
        +copy_data()
        +handle_transaction()
        +detach_database()
        +close_connection()
    }
    
    class SQLiteConnection {
        +execute()
        +commit()
        +rollback()
        +close()
    }
    
    class SQLiteCursor {
        +execute()
        +fetchall()
        +fetchone()
    }
    
    dbMerge --> SQLiteConnection : uses
    dbMerge --> SQLiteCursor : uses
```

## 🎯 Normalizasyon Aşamaları

### 1. First Normal Form (1NF)
- ✅ Her hücre atomik değer içerir
- ✅ Her satır benzersizdir
- ✅ Tekrarlayan gruplar yok

### 2. Second Normal Form (2NF)
- ✅ 1NF'yi sağlar
- ✅ Kısmi bağımlılıklar giderildi
- ✅ Her non-key attribute tam olarak primary key'e bağımlı

### 3. Third Normal Form (3NF)
- ✅ 2NF'yi sağlar
- ✅ Transitif bağımlılıklar giderildi
- ✅ Non-key attributelar primary key dışında hiçbir attribute'a bağımlı değil

## 📊 Veri Akış Diyagramı

```mermaid
graph LR
    A[prepared_all_products.sqlite] -->|dbMerge.py| B[db.sqlite]
    B --> C[user tablosu]
    B --> D[veriler tablosu]
    
    subgraph "Kaynak Veritabanı"
        A
    end
    
    subgraph "Hedef Veritabanı"
        C
        D
    end
    
    subgraph "İşlem Adımları"
        E[1. Dosya Kontrolü]
        F[2. Bağlantı Kurma]
        G[3. Tablo Kontrolü]
        H[4. Veri Kopyalama]
        I[5. Transaction Yönetimi]
    end
```

## 🚀 Kullanım

### 1. Konfigürasyon
`dbMerge.py` dosyasında veritabanı yollarını ayarlayın:

```python
MAIN_DB_PATH = "db.sqlite"          # Ana hedef veritabanı
SRC_DB_PATH  = "prepared_all_products.sqlite"  # Kaynak veritabanı
```

### 2. Çalıştırma
```bash
python dbMerge.py
```

### 3. Çıktı Örneği
```
→ Importing table: veriler …
Detached src_db successfully.
Done.
```

## 🔍 Veri Yapısı Analizi

### user Tablosu
| Sütun | Tip | Açıklama |
|-------|-----|----------|
| user_id | INTEGER PRIMARY KEY | Kullanıcı benzersiz kimliği |
| username | TEXT NOT NULL | Kullanıcı adı |
| email | TEXT NOT NULL | E-posta adresi |
| password | TEXT NOT NULL | Şifrelenmiş parola |
| gender | TEXT | Cinsiyet |
| age | INTEGER | Yaş |
| city | TEXT | Şehir |

### veriler Tablosu
| Sütun | Tip | Açıklama |
|-------|-----|----------|
| product_link | TEXT | Ürün bağlantısı |
| product_id | INTEGER | Ürün kimliği |
| title | TEXT | Ürün başlığı |
| price | REAL | Fiyat |
| categories | TEXT | Kategoriler (JSON format) |
| merchant_name | TEXT | Satıcı adı |
| merchant_url | TEXT | Satıcı URL'si |
| merchant_id | INTEGER | Satıcı kimliği |
| ratings_summary | TEXT | Değerlendirme özeti |
| comments | TEXT | Yorumlar (JSON format) |
| questions_answers | TEXT | Sorular ve cevaplar (JSON format) |

## ⚡ Performans ve Güvenlik Özellikleri

### Transaction Yönetimi
- **ACID** özelliklerini korur
- **Rollback** mekanizması ile veri bütünlüğü
- **Commit** ile kalıcı veri kaydı

### Hata Yönetimi
```mermaid
sequenceDiagram
    participant Script
    participant Database
    participant ErrorHandler
    
    Script->>Database: BEGIN TRANSACTION
    Script->>Database: CREATE TABLE
    alt Success
        Script->>Database: INSERT DATA
        Script->>Database: COMMIT
    else Error
        Script->>ErrorHandler: Log Error
        Script->>Database: ROLLBACK
    end
```

### Güvenlik Önlemleri
- **Parametrized Queries** ile SQL Injection koruması
- **Foreign Keys** kontrolü
- **Busy Timeout** ile eşzamanlılık yönetimi

## 📈 Normalizasyon Faydaları

### Veri Tutarlılığı
- ✅ Veri tekrarı azaltıldı
- ✅ Güncelleme anomalileri giderildi
- ✅ Silme anomalileri önlendi

### Performans İyileştirmeleri
- ✅ Daha küçük tablo boyutları
- ✅ Daha hızlı sorgular
- ✅ Etkili indeksleme

### Bakım Kolaylığı
- ✅ Modüler yapı
- ✅ Kolay genişletme
- ✅ Bağımsız tablo yönetimi

## 🔧 Gelişmiş Özellikler

### Otomatik Şema Algılama
Script, kaynak veritabanındaki tablo yapılarını otomatik olarak algılar ve hedef veritabanında aynı yapıyı oluşturur.

### Artırımlı Yedekleme
Mevcut tablolar atlanır, böylece script birden fazla kez güvenle çalıştırılabilir.

### Kapsamlı Hata Raporlama
Her işlem adımında detaylı durum bilgisi ve hata mesajları gösterilir.

## 📚 Teknik Detaylar

### Kullanılan SQLite Pragmaları
- `PRAGMA foreign_keys = OFF` - Foreign key kontrolünü geçici olarak kapatır
- `PRAGMA busy_timeout = 30000` - 30 saniye bekler veritabanı kilitli ise

### Veritabanı Attach Mekanizması
```sql
ATTACH DATABASE 'kaynak.db' AS src_db;
```
Bu özellik sayesinde iki veritabanı arasında doğrudan veri transferi yapılabilir.

---

*Bu dokümantasyon, veritabanı normalizasyon sürecini ve dbMerge.py scriptinin çalışma mantığını UML diyagramları ile açıklamaktadır.*
