# Şehir360 — Şehir İçi Akıllı Ulaşım ve Yolcu Kart Takip Sistemi

Veritabanı Yönetim Sistemleri (VTYS) dersi kapsamında geliştirilen bu proje; şehir içi toplu taşıma ağını, yolcu ve akıllı kart işlemlerini, bakiye yükleme süreçlerini ve biniş hareketlerini ilişkisel bir SQL Server veritabanı (`SehirIciUlasimDB`) üzerinde modelleyen ve Python (`Tkinter` + `pyodbc`) tabanlı masaüstü arayüzüyle yöneten uçtan uca bir sistemdir.

## Proje Klasör Yapısı

```text
VeritabanıPROJE/
├── Drawio/
│   └── ProjeER.drawio                  # Veritabanı Varlık-İlişki (ER) diyagramı
├── Uygulama/
│   └── Sehir360_Amber_Raporlar/
│       └── Sehir360/
│           ├── sehir360.py             # Masaüstü yönetim ve raporlama uygulaması
│           ├── BASLAT.bat              # Windows hızlı başlatma betiği
│           ├── requirements.txt        # Gerekli Python paketleri
│           └── README.txt              # Uygulama kullanım notları
└── Veritabanı/
    ├── SehirIciUlasimDB.bak            # SQL Server veritabanı yedek dosyası
    └── Sorgular/
        └── SQLQuery.sql                # Raporlama ve analiz T-SQL sorguları
```

## Temel Özellikler

- **İlişkisel Veritabanı Mimarisi (`SehirIciUlasimDB`):** Yolcu, akıllı kart, kart tipi, bölge, durak, hat, hat-durak sıralaması, araç, tarife, bakiye yükleme, biniş hareketi, tarife arşivi ve arıza kayıtlarını kapsayan bütüncül veri modeli.
- **Analitik T-SQL Sorguları:** Yoğun durak ve hat analizleri, kart tipine göre bakiye yükleme istatistikleri ve kayıp/blokeli kart bakiyesi raporları.
- **Şehir360 Masaüstü Uygulaması:**
  - **Genel Bakış Paneli:** Anlık özet metrikler, haftalık biniş grafiği, hat-durak şeması, ulaşım türü dağılımı ve son işlemler listesi.
  - **Veri Yönetimi (CRUD):** Tablolar üzerinde arama, sayfalama, yeni kayıt ekleme, güncelleme, silme ve CSV formatında dışa aktarma desteği.

## Kurulum ve Çalıştırma

### 1. Gereksinimler

- Microsoft SQL Server ve SQL Server Management Studio (SSMS)
- Python 3.x
- Microsoft ODBC Driver 18 for SQL Server (veya ODBC Driver 17)

### 2. Veritabanını Geri Yükleme

1. **SSMS** uygulamasını açın ve yerel SQL Server örneğinize bağlanın.
2. **Databases** üzerine sağ tıklayıp **Restore Database...** seçeneğine tıklayın.
3. **Device** seçeneği üzerinden `VeritabanıPROJE/Veritabanı/SehirIciUlasimDB.bak` dosyasını seçerek veritabanını `SehirIciUlasimDB` adıyla geri yükleyin.

### 3. Analitik Sorguları Çalıştırma

- `VeritabanıPROJE/Veritabanı/Sorgular/SQLQuery.sql` dosyasını SSMS içinde açıp `SehirIciUlasimDB` veritabanı üzerinde çalıştırabilirsiniz.

### 4. Şehir360 Uygulamasını Başlatma

1. Komut isteminde `VeritabanıPROJE/Uygulama/Sehir360_Amber_Raporlar/Sehir360` klasörüne giderek gerekli bağımlılığı kurun:
   ```bash
   pip install -r requirements.txt
   ```
2. Uygulamayı `BASLAT.bat` dosyasına çift tıklayarak veya terminalden başlatın:
   ```bash
   python sehir360.py
   ```
3. Uygulama açıldığında sol alttaki **Bağlantı ayarları** butonuna tıklayın; kendi SQL Server **Sunucu adı**nızı (ör. `localhost\SQLEXPRESS`) ve **Veritabanı adı** olarak `SehirIciUlasimDB` bilgisini girerek bağlanın.

## Katkıda Bulunanlar

- **Grup Üyesi 1:** Eda Öztürk
- **Grup Üyesi 2:** Fatima Al Zahraa Alamer
- ##
