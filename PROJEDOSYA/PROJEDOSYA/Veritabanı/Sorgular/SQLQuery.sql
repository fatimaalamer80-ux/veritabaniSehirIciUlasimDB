-- 1. Sorgu: Durak ve Bolge Bazinda Binis Hareketi ve Kesilen Tutar (Ilk 4 Durak)
USE SehirIciUlasimDB;
GO

SELECT TOP 4
    d.DurakKodu,
    d.DurakAdi,
    b.BolgeAdi,
    COUNT(bh.BinisID) AS BinisHareketSayisi,
    SUM(bh.KesilenTutar) AS ToplamKesilenTutar
FROM dbo.Binis_Hareketi bh
INNER JOIN dbo.Durak d ON bh.DurakID = d.DurakID
INNER JOIN dbo.Bolge b ON d.BolgeID = b.BolgeID
GROUP BY d.DurakID, d.DurakKodu, d.DurakAdi, b.BolgeAdi
HAVING COUNT(bh.BinisID) >= 1
ORDER BY BinisHareketSayisi DESC, d.DurakID ASC;
GO

-- 2. Sorgu: Kart Tiplerine Gore Bakiye Yukleme Istatistikleri
USE SehirIciUlasimDB;
GO

SELECT
    kt.TipAdi AS KartTipi,
    COUNT(byk.YuklemeID) AS YuklemeAdedi,
    AVG(byk.YuklenenTutar) AS OrtalamaYukleme,
    MIN(byk.YuklenenTutar) AS EnDusukYukleme,
    MAX(byk.YuklenenTutar) AS EnYuksekYukleme
FROM dbo.Bakiye_Yukleme AS byk
INNER JOIN dbo.Akilli_Kart AS k ON byk.KartNo = k.KartNo
INNER JOIN dbo.KartTipi AS kt ON k.KartTipiID = kt.KartTipiID
LEFT JOIN dbo.Yolcu AS y ON k.YolcuID = y.YolcuID
GROUP BY kt.TipAdi
HAVING COUNT(byk.YuklemeID) >= 1
ORDER BY OrtalamaYukleme ASC;
GO

-- 3. Sorgu: Hat Bazinda Binis Hareketi ve Durak Sayisi (Ilk 5 Hat)
USE SehirIciUlasimDB;
GO

SELECT TOP 5
    Hat.HatKodu,
    Hat.HatAdi,
    Hat.UlasimTuru,
    COUNT(DISTINCT Binis.BinisID) AS BinisHareketSayisi,
    COUNT(DISTINCT HatDurak.DurakID) AS ToplamDurakSayisi
FROM dbo.Binis_Hareketi AS Binis
INNER JOIN dbo.Hat AS Hat ON Binis.HatID = Hat.HatID
LEFT JOIN dbo.Hat_Durak AS HatDurak ON Hat.HatID = HatDurak.HatID
GROUP BY Hat.HatKodu, Hat.HatAdi, Hat.UlasimTuru
HAVING COUNT(DISTINCT Binis.BinisID) >= 1
ORDER BY BinisHareketSayisi DESC, ToplamDurakSayisi DESC;
GO

-- 4. Sorgu: Kayip veya Blokeli Kartli Yolcularin Bakiyeleri
USE SehirIciUlasimDB;
GO

SELECT
    k.KartNo AS KartNumarası,
    kt.TipAdi AS KartTipiAdi,
    y.AdSoyad AS YolcuAdiSoyadi,
    k.Durum AS KartDurumu,
    SUM(k.Bakiye) AS Bakiye
FROM dbo.Yolcu AS y
INNER JOIN dbo.Akilli_Kart AS k ON y.YolcuID = k.YolcuID
INNER JOIN dbo.KartTipi AS kt ON k.KartTipiID = kt.KartTipiID
WHERE k.Durum IN (N'Kayip', N'Blokeli')
  AND k.Bakiye > 0
GROUP BY y.YolcuID, y.AdSoyad, kt.TipAdi, k.Durum, k.KartNo
HAVING SUM(k.Bakiye) > 0
ORDER BY Bakiye DESC, YolcuAdiSoyadi ASC;
GO

-- 5. Sorgu: En Cok Yukleme Yapilan Ilk 5 Kart
USE SehirIciUlasimDB;
GO

SELECT TOP 5
    Kart.KartNo,
    ISNULL(Yolcu.AdSoyad, N'Anonim Kart') AS KartSahibi,
    COUNT(Yukleme.YuklemeID) AS YuklemeIslemSayisi,
    SUM(Yukleme.YuklenenTutar) AS ToplamYuklenenTutar
FROM dbo.Akilli_Kart AS Kart
LEFT JOIN dbo.Yolcu AS Yolcu ON Kart.YolcuID = Yolcu.YolcuID
INNER JOIN dbo.Bakiye_Yukleme AS Yukleme ON Kart.KartNo = Yukleme.KartNo
GROUP BY Kart.KartNo, Yolcu.AdSoyad
HAVING SUM(Yukleme.YuklenenTutar) > 0
ORDER BY ToplamYuklenenTutar DESC, YuklemeIslemSayisi DESC;
GO