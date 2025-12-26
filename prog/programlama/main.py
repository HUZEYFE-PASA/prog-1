# -*- coding: utf-8 -*-
# Calc & Hang - Ana Oyun

import sys
from word_bank import KelimeHavuzu
from game_state import OyunDurumu
from math_engine import HesaplamaMotoru
from display import EkranYoneticisi


def matematik_islemi_yap(durum, hesap_motoru, ekran):
    kullanilabilir_islemler = [islem for islem in hesap_motoru.ISLEM_TURLERI.keys() 
                               if islem not in durum.kullanilan_islemler]
    
    if not kullanilabilir_islemler:
        print("\n⚠ Tüm işlemler tükendi! Farklı bir seçenek deneyin.\n")
        return
    
    print("\n╔════════════════════════╗")
    print("║  Mevcut İşlemler       ║")
    print("╠════════════════════════╣")
    for idx, islem in enumerate(kullanilabilir_islemler, 1):
        print(f"║ [{idx}] {islem.capitalize():<18} ║")
    print("╚════════════════════════╝")
    print()
    
    print("▶ İşlem seçin (veya 'iptal' yazın):")
    secim = input("→ ").strip().lower()
    
    if secim == 'iptal':
        print("\n✖ İşlem iptal edildi.\n")
        return
    
    try:
        secim_idx = int(secim) - 1
        if secim_idx < 0 or secim_idx >= len(kullanilabilir_islemler):
            print("\n✖ Hatalı seçim!\n")
            return
        secilen_islem = kullanilabilir_islemler[secim_idx]
    except ValueError:
        print("\n✖ Geçersiz! Sayı girmelisiniz.\n")
        return
    
    if not hesap_motoru.islem_kullanilabilir_mi(secilen_islem, durum.kullanilan_islemler):
        print("\n✖ Bu işlem daha önce kullanıldı!\n")
        return
    
    try:
        print("\n▶ Birinci sayıyı girin (iptal için 'iptal'):")
        sayi1_girdi = input("→ ").strip().lower()
        if sayi1_girdi == 'iptal':
            print("\n✖ İşlem iptal edildi.\n")
            return
        sayi1 = float(sayi1_girdi)
        
        print("▶ İkinci sayıyı girin (iptal için 'iptal'):")
        sayi2_girdi = input("→ ").strip().lower()
        if sayi2_girdi == 'iptal':
            print("\n✖ İşlem iptal edildi.\n")
            return
        sayi2 = float(sayi2_girdi)
    except ValueError:
        print("\n✖ Hatalı sayı girişi!\n")
        return
    
    try:
        dogru_sonuc = hesap_motoru.islem_yap(sayi1, sayi2, secilen_islem)
    except ZeroDivisionError as hata:
        print(f"\n⚠ {hata}")
        print("♥ Hakkınız azaldı! (-1 hak)\n")
        durum.kalan_hak -= 1
        durum.kullanilan_islemler.add(secilen_islem)
        return
    
    operator_sembol = hesap_motoru.ISLEM_TURLERI[secilen_islem]
    print(f"\n╔════════════════════════╗")
    print(f"║ Soru: {sayi1} {operator_sembol} {sayi2} = ?")
    print(f"╚════════════════════════╝")
    
    try:
        kullanici_cevap_girdi = input("→ Cevabınız: ").strip()
        kullanici_cevap = float(kullanici_cevap_girdi)
    except ValueError:
        print("\n✖ Geçersiz cevap!\n")
        return
    
    dogru_mu = hesap_motoru.cevap_dogru_mu(kullanici_cevap, dogru_sonuc)
    
    if dogru_mu:
        durum.bonus_sayisi += 1
        harf_acildi = durum.rastgele_harf_ac()
        
        print(f"\n✓ DOĞRU! Cevap: {dogru_sonuc:.2f}")
        print(f"★ Bonus kazandınız! (+1 bonus)")
        if harf_acildi:
            print(f"✓ Bir harf açıldı!")
        print(f"◆ Skor artışı! (+15)")
        
        durum.skor_guncelle('matematik', True)
    else:
        durum.kalan_hak -= 1
        
        print(f"\n✗ YANLIŞ! Doğru cevap: {dogru_sonuc:.2f}")
        print(f"♥ Hakkınız azaldı! (-1 hak)")
        print(f"◆ Skor düştü! (-10)")
        
        durum.skor_guncelle('matematik', False)
    
    durum.kullanilan_islemler.add(secilen_islem)
    print()


def oyun_sonu_goster(durum, ekran):
    print("\n" + "▓"*50)
    print("░░░░░░░░░░ OYUN SONU ░░░░░░░░░░")
    print("▓"*50)
    
    if durum.kazanildi_mi():
        print("\n★★★ TEBRIKLER! KAZANDINIZ! ★★★")
        print(f"\n▶ Kelime: {durum.gizli_kelime}")
    else:
        print("\n✗✗✗ KAYBETTINIZ! ✗✗✗")
        print(f"\n▶ Kelime: {durum.gizli_kelime}")
        print("\n▼ Son Durum:")
        ekran.adam_goster(0)
    
    print(f"\n◆ Final Skorunuz: {durum.toplam_skor}")
    print("\n" + "▓"*50 + "\n")


def cikis_yap():
    print("\n╔════════════════════════════════╗")
    print("║  Oyundan çıkılıyor...          ║")
    print("║  Teşekkürler! Hoşça kalın!     ║")
    print("╚════════════════════════════════╝\n")


def ipucu_kullan(durum, ekran):
    if durum.bonus_sayisi >= 1:
        durum.bonus_sayisi -= 1
        print(f"\n╔════════════════════════════════╗")
        print(f"║ İPUCU: '{durum.kelime_kategorisi}' kategorisi")
        print(f"╚════════════════════════════════╝")
        print(f"★ Bonus harcandı! (-1 bonus)")
        print(f"◆ Skor düştü! (-5)")
        durum.skor_guncelle('ipucu', False)
    else:
        print("\n⚠ Yetersiz bonus! İşlem çözerek bonus kazanın.")
    print()


def harf_tahmin_et(durum, ekran):
    harf_girdi = input("\n→ Bir harf girin: ").strip()
    
    gecerli_mi, hata_mesaji = durum.harf_kontrol_et(harf_girdi)
    
    if not gecerli_mi:
        print(f"\n✖ {hata_mesaji}\n")
        return
    
    sonuc = durum.harf_dene(harf_girdi)
    durum.skor_guncelle('harf', sonuc['dogru'])
    
    print(f"\n{sonuc['mesaj']}")
    if sonuc['dogru']:
        print(f"◆ Skor artışı! (+10)")
    else:
        print(f"◆ Skor düştü! (-5)")
    print()


def oyunu_baslat():
    if sys.platform == 'win32':
        import os
        os.system('chcp 65001 >nul 2>&1')
    
    kelime_havuzu = KelimeHavuzu()
    kelime, kategori = kelime_havuzu.rastgele_kelime_sec()
    
    oyun_durumu = OyunDurumu(kelime, kategori)
    hesap_motoru = HesaplamaMotoru()
    ekran = EkranYoneticisi()
    
    print("\n" + "▓"*50)
    print("░░░ CALC & HANG - İŞLEM YAP, HARFİ KURTAR ░░░")
    print("▓"*50)
    print("\n★ Oyuna hoş geldiniz!")
    print(f"▶ Kelime uzunluğu: {len(kelime)} harf\n")
    
    while not oyun_durumu.kazanildi_mi() and not oyun_durumu.kaybedildi_mi():
        ekran.durum_goster(oyun_durumu)
        ekran.menu_goster()
        
        kullanici_secimi = input("→ Seçiminiz (1-4): ").strip()
        
        if kullanici_secimi == '1':
            harf_tahmin_et(oyun_durumu, ekran)
        elif kullanici_secimi == '2':
            matematik_islemi_yap(oyun_durumu, hesap_motoru, ekran)
        elif kullanici_secimi == '3':
            ipucu_kullan(oyun_durumu, ekran)
        elif kullanici_secimi == '4':
            cikis_yap()
            break
        else:
            print("\n✖ Hatalı seçim! 1-4 arası sayı girin.\n")
    
    oyun_sonu_goster(oyun_durumu, ekran)


if __name__ == "__main__":
    oyunu_baslat()
