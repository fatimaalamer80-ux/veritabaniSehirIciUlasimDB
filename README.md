# Şehir360 — Şehir İçi Akıllı Ulaşım ve Yolcu Kart Takip Sistemi

Veritabanı Yönetim Sistemleri (VTYS) dersi kapsamında geliştirilen bu proje; şehir içi toplu taşıma ağını, yolcu ve akıllı kart işlemlerini, bakiye yükleme süreçlerini ve biniş hareketlerini ilişkisel bir SQL Server veritabanı (`SehirIciUlasimDB`) üzerinde modelleyen ve Python (`Tkinter` + `pyodbc`) tabanlı masaüstü arayüzüyle yöneten uçtan uca bir sistemdir.

## Proje Klasör Yapısı

```text
veritabaniSehirIciUlasimDB/
├── PROJEDOSYA/
│   └── PROJEDOSYA/
│       ├── Drawio/
│       │   └── ProjeER.drawio
│       ├── Uygulama/
│       │   └── Sehir360_Amber_Raporlar/
│       │       └── Sehir360/
│       │           ├── sehir360.py
│       │           ├── BASLAT.bat
│       │           ├── requirements.txt
│       │           └── README.txt
│       └── Veritabani/
│           ├── SehirIciUlasimDB.bak
│           └── Sorgular/
│               └── SQLQuery.sql
├── .gitignore
└── README.md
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

1. SSMS uygulamasını açın ve yerel SQL Server örneğinize bağlanın.
2. Databases üzerine sağ tıklayıp Restore Database seçeneğine tıklayın.
3. Device seçeneği üzerinden aşağıdaki dosyayı seçin:

`PROJEDOSYA/PROJEDOSYA/Veritabani/SehirIciUlasimDB.bak`

4. Veritabanını `SehirIciUlasimDB` adıyla geri yükleyin.

### 3. Analitik Sorguları Çalıştırma

`PROJEDOSYA/PROJEDOSYA/Veritabani/Sorgular/SQLQuery.sql` dosyasını SSMS içerisinde açıp `SehirIciUlasimDB` veritabanı üzerinde çalıştırabilirsiniz.

### 4. Şehir360 Uygulamasını Başlatma

1. Komut isteminde aşağıdaki uygulama klasörüne gidin:

`PROJEDOSYA/PROJEDOSYA/Uygulama/Sehir360_Amber_Raporlar/Sehir360`

2. Gerekli Python bağımlılıklarını yükleyin:

```bash
pip install -r requirements.txt
```

3. Uygulamayı `BASLAT.bat` dosyasına çift tıklayarak veya terminal üzerinden başlatın:

```bash
python sehir360.py
```

4. Uygulama açıldığında Bağlantı ayarları bölümünden kendi SQL Server sunucu adınızı (ör. `localhost\SQLEXPRESS`) ve veritabanı adınızı (`SehirIciUlasimDB`) girerek bağlantıyı yapılandırın.

## Katkıda Bulunanlar

- **Eda Öztürk**
- **Fatima Al Zahraa Alamer**
