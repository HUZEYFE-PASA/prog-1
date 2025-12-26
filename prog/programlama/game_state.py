# -*- coding: utf-8 -*-
# Oyun Durum Yöneticisi

import random

class OyunDurumu:
    
    def __init__(self, kelime, kategori):
        self.gizli_kelime = kelime.upper()
        self.kelime_kategorisi = kategori
        self.gosterilen_kelime = ['_'] * len(kelime)
        self.denenen_harfler = set()
        self.kalan_hak = 6
        self.bonus_sayisi = 0
        self.toplam_skor = 0
        self.kullanilan_islemler = set()

    def harf_dene(self, harf):
        harf = harf.upper()
        
        if harf in self.gizli_kelime:
            for pozisyon, karakter in enumerate(self.gizli_kelime):
                if karakter == harf:
                    self.gosterilen_kelime[pozisyon] = harf
            
            self.denenen_harfler.add(harf)
            return {'basarili': True, 'mesaj': f'Doğru! "{harf}" harfi kelimede var.', 'dogru': True}
        else:
            self.kalan_hak -= 1
            self.denenen_harfler.add(harf)
            return {'basarili': True, 'mesaj': f'Yanlış! "{harf}" harfi kelimede yok.', 'dogru': False}

    def harf_kontrol_et(self, harf):
        if len(harf) != 1:
            return (False, 'Lütfen tek bir harf girin.')
        if not harf.isalpha():
            return (False, 'Lütfen sadece harf girin.')
        if harf.upper() in self.denenen_harfler:
            return (False, 'Bu harf zaten denendi.')
        return (True, '')

    def rastgele_harf_ac(self):
        kapali_pozisyonlar = [i for i, k in enumerate(self.gosterilen_kelime) if k == '_']
        if not kapali_pozisyonlar:
            return False
        secilen_poz = random.choice(kapali_pozisyonlar)
        self.gosterilen_kelime[secilen_poz] = self.gizli_kelime[secilen_poz]
        return True

    def kazanildi_mi(self):
        return '_' not in self.gosterilen_kelime
    
    def kaybedildi_mi(self):
        return self.kalan_hak == 0

    def skor_guncelle(self, islem_tipi, dogru_mu):
        if islem_tipi == 'harf':
            if dogru_mu:
                self.toplam_skor += 10
            else:
                self.toplam_skor -= 5
        elif islem_tipi == 'matematik':
            if dogru_mu:
                self.toplam_skor += 15
            else:
                self.toplam_skor -= 10
        elif islem_tipi == 'ipucu':
            self.toplam_skor -= 5
