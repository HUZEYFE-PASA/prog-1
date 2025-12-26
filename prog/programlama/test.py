# -*- coding: utf-8 -*-
"""
CALC & HANG - Test Modülü
Tüm oyun bileşenlerini test eder
"""

import sys
import os

# Windows için UTF-8 desteği
if sys.platform == 'win32':
    os.system('chcp 65001 >nul 2>&1')

# Modülleri import et
from word_bank import KelimeHavuzu
from game_state import OyunDurumu
from math_engine import HesaplamaMotoru
from display import EkranYoneticisi


class OyunTesti:
    """Oyun bileşenlerini test eden sınıf"""
    
    def __init__(self):
        self.basarili_testler = 0
        self.basarisiz_testler = 0
    
    def test_kelime_havuzu(self):
        """Kelime havuzu modülünü test eder"""
        print("\n[TEST 1] Kelime Havuzu Testi")
        try:
            havuz = KelimeHavuzu()
            
            # 10 kez rastgele kelime seç
            for i in range(10):
                kelime, kategori = havuz.rastgele_kelime_sec()
                assert len(kelime) > 0, "Kelime boş olamaz"
                assert kategori in ['meyveler', 'hayvanlar'], "Geçersiz kategori"
                print(f"  ✓ Test {i+1}: '{kelime}' ({kategori})")
            
            # Kategori kontrolü
            assert 'meyveler' in havuz._kelime_gruplari, "Meyveler kategorisi yok"
            assert 'hayvanlar' in havuz._kelime_gruplari, "Hayvanlar kategorisi yok"
            print("  ✓ Kategoriler doğru tanımlanmış")
            
            # Her kategoride en az 5 kelime olmalı
            for kategori, kelimeler in havuz._kelime_gruplari.items():
                assert len(kelimeler) >= 5, f"{kategori} kategorisinde yetersiz kelime"
            print("  ✓ Her kategoride yeterli kelime var")
            
            self.basarili_testler += 1
            return True
        except Exception as e:
            print(f"  ✗ Hata: {e}")
            self.basarisiz_testler += 1
            return False
    
    def test_oyun_durumu(self):
        """OyunDurumu sınıfını test eder"""
        print("\n[TEST 2] Oyun Durumu Testi")
        try:
            # Oyun başlatma
            oyun = OyunDurumu("elma", "meyveler")
            assert oyun.kalan_hak == 6, "Başlangıç hakkı 6 olmalı"
            assert oyun.toplam_skor == 0, "Başlangıç skoru 0 olmalı"
            assert oyun.bonus_sayisi == 0, "Başlangıç bonusu 0 olmalı"
            print("  ✓ Oyun başlatma başarılı")
            
            # Gizli kelime kontrolü
            assert oyun.gizli_kelime == "ELMA", "Gizli kelime büyük harf olmalı"
            assert len(oyun.gosterilen_kelime) == 4, "Maskelenmiş kelime uzunluğu yanlış"
            assert all(c == '_' for c in oyun.gosterilen_kelime), "Başlangıçta tüm harfler kapalı olmalı"
            print("  ✓ Kelime maskeleme çalışıyor")
            
            # Doğru harf tahmini
            sonuc = oyun.harf_dene('e')
            assert sonuc['dogru'] == True, "Doğru harf False döndü"
            assert oyun.gosterilen_kelime[0] == 'E', "Harf açılmadı"
            oyun.skor_guncelle('harf', True)
            assert oyun.toplam_skor == 10, "Doğru tahminde +10 puan gelmedi"
            print("  ✓ Doğru harf tahmini çalışıyor")
            
            # Yanlış harf tahmini
            hak_oncesi = oyun.kalan_hak
            sonuc = oyun.harf_dene('x')
            assert sonuc['dogru'] == False, "Yanlış harf True döndü"
            assert oyun.kalan_hak == hak_oncesi - 1, "Yanlış tahminde hak azalmadı"
            oyun.skor_guncelle('harf', False)
            assert oyun.toplam_skor == 5, "Yanlış tahminde -5 puan gelmedi"
            print("  ✓ Yanlış harf tahmini çalışıyor")
            
            # Harf doğrulama
            gecerli, mesaj = oyun.harf_kontrol_et('ab')
            assert gecerli == False, "Çift karakter kabul edildi"
            
            gecerli, mesaj = oyun.harf_kontrol_et('1')
            assert gecerli == False, "Sayı kabul edildi"
            
            gecerli, mesaj = oyun.harf_kontrol_et('e')
            assert gecerli == False, "Tekrar harf kabul edildi"
            print("  ✓ Harf doğrulama çalışıyor")
            
            # Kazanma kontrolü
            oyun.harf_dene('l')
            oyun.harf_dene('m')
            oyun.harf_dene('a')
            assert oyun.kazanildi_mi() == True, "Kelime tamamlandı ama algılanmadı"
            assert oyun.kaybedildi_mi() == False, "Yanlış kaybetme algılandı"
            print("  ✓ Kazanma kontrolü çalışıyor")
            
            # Kaybetme kontrolü
            oyun2 = OyunDurumu("test", "test")
            oyun2.kalan_hak = 0
            assert oyun2.kaybedildi_mi() == True, "Kaybetme algılanmadı"
            print("  ✓ Kaybetme kontrolü çalışıyor")
            
            # Rastgele harf açma
            oyun3 = OyunDurumu("python", "test")
            acildi = oyun3.rastgele_harf_ac()
            assert acildi == True, "Harf açılamadı"
            acik_harf_sayisi = sum(1 for c in oyun3.gosterilen_kelime if c != '_')
            assert acik_harf_sayisi == 1, "Yanlış sayıda harf açıldı"
            print("  ✓ Rastgele harf açma çalışıyor")
            
            self.basarili_testler += 1
            return True
        except Exception as e:
            print(f"  ✗ Hata: {e}")
            self.basarisiz_testler += 1
            return False
    
    def test_hesaplama_motoru(self):
        """HesaplamaMotoru sınıfını test eder"""
        print("\n[TEST 3] Hesaplama Motoru Testi")
        try:
            motor = HesaplamaMotoru()
            
            # İşlem türleri kontrolü
            assert 'toplama' in motor.ISLEM_TURLERI, "Toplama işlemi yok"
            assert 'çıkarma' in motor.ISLEM_TURLERI, "Çıkarma işlemi yok"
            assert 'çarpma' in motor.ISLEM_TURLERI, "Çarpma işlemi yok"
            assert 'bölme' in motor.ISLEM_TURLERI, "Bölme işlemi yok"
            print("  ✓ Tüm işlem türleri tanımlı")
            
            # Toplama testi
            sonuc = motor.islem_yap(5, 3, 'toplama')
            assert sonuc == 8, "Toplama yanlış"
            print("  ✓ Toplama işlemi: 5 + 3 = 8")
            
            # Çıkarma testi
            sonuc = motor.islem_yap(10, 4, 'çıkarma')
            assert sonuc == 6, "Çıkarma yanlış"
            print("  ✓ Çıkarma işlemi: 10 - 4 = 6")
            
            # Çarpma testi
            sonuc = motor.islem_yap(6, 7, 'çarpma')
            assert sonuc == 42, "Çarpma yanlış"
            print("  ✓ Çarpma işlemi: 6 × 7 = 42")
            
            # Bölme testi
            sonuc = motor.islem_yap(15, 3, 'bölme')
            assert sonuc == 5, "Bölme yanlış"
            print("  ✓ Bölme işlemi: 15 ÷ 3 = 5")
            
            # Sıfıra bölme koruması
            try:
                motor.islem_yap(10, 0, 'bölme')
                assert False, "Sıfıra bölme koruması çalışmıyor"
            except ZeroDivisionError:
                print("  ✓ Sıfıra bölme koruması aktif")
            
            # Cevap kontrolü (tam eşleşme)
            assert motor.cevap_dogru_mu(10.0, 10.0) == True, "Tam eşleşme başarısız"
            print("  ✓ Tam eşleşme kontrolü çalışıyor")
            
            # Cevap kontrolü (tolerans içi)
            assert motor.cevap_dogru_mu(10.0, 10.0000001) == True, "Tolerans çalışmıyor"
            print("  ✓ Tolerans kontrolü çalışıyor")
            
            # Cevap kontrolü (tolerans dışı)
            assert motor.cevap_dogru_mu(10.0, 11.0) == False, "Yanlış cevap doğru sayıldı"
            print("  ✓ Yanlış cevap algılanıyor")
            
            # İşlem kullanılabilirlik kontrolü
            kullanilan = set()
            assert motor.islem_kullanilabilir_mi('toplama', kullanilan) == True, "Kullanılabilir işlem reddedildi"
            
            kullanilan.add('toplama')
            assert motor.islem_kullanilabilir_mi('toplama', kullanilan) == False, "Kullanılmış işlem kabul edildi"
            print("  ✓ İşlem kullanılabilirlik kontrolü çalışıyor")
            
            self.basarili_testler += 1
            return True
        except Exception as e:
            print(f"  ✗ Hata: {e}")
            self.basarisiz_testler += 1
            return False
    
    def test_ekran_yoneticisi(self):
        """EkranYoneticisi sınıfını test eder"""
        print("\n[TEST 4] Ekran Yöneticisi Testi")
        try:
            ekran = EkranYoneticisi()
            
            # Adam figürü sayısı kontrolü
            assert len(ekran.ADAM_ASMACA_GORSELLERI) == 7, "7 aşama olmalı"
            print("  ✓ 7 aşamalı adam figürü mevcut")
            
            # Her aşama için figür gösterimi
            for i in range(7):
                hak = 6 - i
                ekran.adam_goster(hak)
                print(f"  ✓ Aşama {i} (Hak: {hak}) gösterildi")
            
            # Oyun durumu gösterimi
            oyun = OyunDurumu("test", "test")
            ekran.durum_goster(oyun)
            print("  ✓ Oyun durumu ekranı çalışıyor")
            
            # Menü gösterimi
            ekran.menu_goster()
            print("  ✓ Menü ekranı çalışıyor")
            
            self.basarili_testler += 1
            return True
        except Exception as e:
            print(f"  ✗ Hata: {e}")
            self.basarisiz_testler += 1
            return False
    
    def test_skor_sistemi(self):
        """Skor sistemini test eder"""
        print("\n[TEST 5] Skor Sistemi Testi")
        try:
            oyun = OyunDurumu("test", "test")
            
            # Doğru harf: +10
            oyun.skor_guncelle('harf', True)
            assert oyun.toplam_skor == 10, "Doğru harf skoru yanlış"
            print("  ✓ Doğru harf: +10 puan")
            
            # Yanlış harf: -5
            oyun.skor_guncelle('harf', False)
            assert oyun.toplam_skor == 5, "Yanlış harf skoru yanlış"
            print("  ✓ Yanlış harf: -5 puan")
            
            # Doğru matematik: +15
            oyun.skor_guncelle('matematik', True)
            assert oyun.toplam_skor == 20, "Doğru matematik skoru yanlış"
            print("  ✓ Doğru matematik: +15 puan")
            
            # Yanlış matematik: -10
            oyun.skor_guncelle('matematik', False)
            assert oyun.toplam_skor == 10, "Yanlış matematik skoru yanlış"
            print("  ✓ Yanlış matematik: -10 puan")
            
            # İpucu: -5
            oyun.skor_guncelle('ipucu', False)
            assert oyun.toplam_skor == 5, "İpucu skoru yanlış"
            print("  ✓ İpucu: -5 puan")
            
            self.basarili_testler += 1
            return True
        except Exception as e:
            print(f"  ✗ Hata: {e}")
            self.basarisiz_testler += 1
            return False
    
    def test_hata_yonetimi(self):
        """Hata yönetimini test eder"""
        print("\n[TEST 6] Hata Yönetimi Testi")
        try:
            oyun = OyunDurumu("test", "test")
            
            # Aynı harfi iki kez tahmin etme
            oyun.harf_dene('t')
            assert 'T' in oyun.denenen_harfler, "Harf kaydedilmedi"
            
            gecerli, mesaj = oyun.harf_kontrol_et('t')
            assert gecerli == False, "Tekrar harf kontrolü çalışmıyor"
            print("  ✓ Tekrar harf kontrolü çalışıyor")
            
            # Geçersiz harf girişleri
            gecerli, mesaj = oyun.harf_kontrol_et('')
            assert gecerli == False, "Boş giriş kabul edildi"
            
            gecerli, mesaj = oyun.harf_kontrol_et('abc')
            assert gecerli == False, "Çoklu karakter kabul edildi"
            
            gecerli, mesaj = oyun.harf_kontrol_et('5')
            assert gecerli == False, "Sayı kabul edildi"
            
            gecerli, mesaj = oyun.harf_kontrol_et('!')
            assert gecerli == False, "Özel karakter kabul edildi"
            print("  ✓ Geçersiz girişler engelleniyor")
            
            # Matematik motoru sıfıra bölme koruması
            motor = HesaplamaMotoru()
            hata_yakalandi = False
            try:
                motor.islem_yap(100, 0, 'bölme')
            except ZeroDivisionError:
                hata_yakalandi = True
            assert hata_yakalandi == True, "Sıfıra bölme koruması çalışmıyor"
            print("  ✓ Sıfıra bölme koruması çalışıyor")
            
            # Geçersiz işlem kontrolü
            motor = HesaplamaMotoru()
            kullanilan = {'toplama', 'çıkarma'}
            assert motor.islem_kullanilabilir_mi('toplama', kullanilan) == False, "Kullanılmış işlem kontrolü yok"
            assert motor.islem_kullanilabilir_mi('çarpma', kullanilan) == True, "Kullanılabilir işlem reddedildi"
            print("  ✓ İşlem kullanım kontrolü çalışıyor")
            
            self.basarili_testler += 1
            return True
        except Exception as e:
            print(f"  ✗ Hata: {e}")
            self.basarisiz_testler += 1
            return False
    
    def tum_testleri_calistir(self):
        """Tüm testleri sırayla çalıştırır"""
        print("▓"*60)
        print("░░░ CALC & HANG - TEST SÜRECİ ░░░")
        print("▓"*60)
        
        self.test_kelime_havuzu()
        self.test_oyun_durumu()
        self.test_hesaplama_motoru()
        self.test_ekran_yoneticisi()
        self.test_skor_sistemi()
        self.test_hata_yonetimi()
        
        print("\n" + "▓"*60)
        print("░░░ TEST SONUÇLARI ░░░")
        print("▓"*60)
        print(f"✓ Başarılı Testler: {self.basarili_testler}")
        print(f"✗ Başarısız Testler: {self.basarisiz_testler}")
        print(f"◆ Toplam Test: {self.basarili_testler + self.basarisiz_testler}")
        
        if self.basarisiz_testler == 0:
            print("\n★★★ Tüm testler başarıyla tamamlandı! ★★★")
            print("✓ Yazılım doğrulandı ve kullanıma hazır.")
        else:
            print(f"\n⚠️  {self.basarisiz_testler} test başarısız oldu.")
            print("✗ Lütfen hataları düzeltin ve tekrar test edin.")
        
        print("▓"*60 + "\n")


if __name__ == "__main__":
    test = OyunTesti()
    test.tum_testleri_calistir()
