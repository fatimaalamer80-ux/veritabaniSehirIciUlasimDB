ŞEHİR360 | Akıllı Ulaşım Yönetim Sistemi
Modern Amber — Kullanım raporları ve iki sütunlu kayıt formu

KURULUM
1. ZIP dosyasını bir klasöre çıkarın.
2. SQL Server'da SehirIciUlasimDB veritabanı geri yüklenmiş olmalıdır.
3. Python 3 (Tkinter dahil) ve Microsoft ODBC Driver 17 veya 18 for SQL Server gerekir.
4. BASLAT.bat dosyasını çalıştırın veya PyCharm'da klasörü açın.
   Terminal: python -m pip install -r requirements.txt
   Ardından sehir360.py dosyasını çalıştırın.
5. Varsayılan sunucu: localhost\SQLEXPRESS; veritabanı: SehirIciUlasimDB.
   Windows kimlik doğrulaması kullanılır. Gerekirse bağlantı ayarlarını SSMS'deki sunucu adıyla değiştirin.

ÖZELLİKLER
- Raporlar: en çok kullanılan hatlar ve duraklar (tüm kayıtlı biniş hareketleri), en çok bakiye yüklenen kartlar (toplam tutar) ve yükleme kanalları (işlem sayısı); ilk 5 kayıt, eşit değerlere aynı sıra.
- Yeni kayıt ve düzenleme formu: iki sütun, Türkçe alan başlıkları, sabit Kaydet/Vazgeç düğmeleri.
- Tablo başlıkları ve hücre değerleri aynı merkez hizasına sahiptir.
- Görünür kaydırma çubukları kaldırılmıştır. Gerektiğinde fare tekerleğiyle menü, form ve paneller kaydırılabilir. Tablolar 6 kayıtlık sayfalar halinde, kayıt sayısına uygun yükseklikte gösterilir; tüm alanlar seçili kayıt özetinde okunabilir. CSV arama sonucunun tamamını (en fazla 1000 kayıt) içerir.
- Hat.UlasimTuru üzerinden hat sayısı dağılımı; son beş işlem Binis_Hareketi ve Bakiye_Yukleme tablolarının gerçek zaman ve tutar alanlarından okunur.
- Ana sayfa yenileme düğmesi ile güncel veriler yeniden okunur.
- Tablolar, sütunlar, veri tipleri, varsayılan değerler, birincil anahtarlar ve tek sütunlu yabancı anahtarlar canlı SQL Server şemasından okunur.
- Hat, Durak ve Hat_Durak tablolarından SiraNo ile durak sırası çizilir. Coğrafi harita değil, şematik hat görünümüdür.
- Binis_Hareketi.BinisZamani kullanılarak son kayıt tarihine kadar 7 günlük tüm biniş kayıtlarının sayısı hesaplanır.
- Yolcu, Akilli_Kart, Hat, Durak, Arac, Binis_Hareketi sayıları canlıdır. Örnek kayıt üretilmez.
- Arama, CSV aktarımı ve uygun tablolarda ekleme/düzenleme/silme. Liste ve CSV en fazla 1000 kayıt içerir.
- Bakiye_Yukleme, Binis_Hareketi ve TARIFE_ARSIV güvenlik için salt okunurdur. Akilli_Kart bakiyesi doğrudan düzenlenmez; yeni kartın varsayılan bakiyesi korunur, varsayılan yoksa sıfır kullanılır. Çok tablolı mali işlemler tasarlanmamıştır.
- Veritabanında bulunan diğer tablolar da menüde görünür; sistem diyagram tablosu hariçtir.

DİKKAT
Ekleme, düzenleme ve silme gerçek veritabanını değiştirir. Önce yedek alın.
SQL Server kısıtlamaları geçerlidir. Program otomatik olarak tablo oluşturmaz veya şema değiştirmez.
BAK dosyasındaki okunabilir katalog adları incelenmiştir. Python derleme ve simüle SQL verisi ile Tkinter arayüz testi başarılıdır. Gerçek SQL Server bağlantısı bu ortamda test edilememiştir.
