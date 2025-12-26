# -*- coding: utf-8 -*-
# Hesaplama Motoru

class HesaplamaMotoru:
    
    ISLEM_TURLERI = {
        'toplama': '+',
        'çıkarma': '-',
        'çarpma': '*',
        'bölme': '/'
    }
    
    HATA_PAYI = 1e-6
    
    def islem_yap(self, sayi1, sayi2, islem_adi):
        operator = self.ISLEM_TURLERI.get(islem_adi)
        
        if operator == '+':
            return sayi1 + sayi2
        elif operator == '-':
            return sayi1 - sayi2
        elif operator == '*':
            return sayi1 * sayi2
        elif operator == '/':
            if sayi2 == 0:
                raise ZeroDivisionError("Sıfıra bölme hatası!")
            return sayi1 / sayi2
    
    def cevap_dogru_mu(self, kullanici_cevap, dogru_cevap):
        return abs(kullanici_cevap - dogru_cevap) <= self.HATA_PAYI
    
    def islem_kullanilabilir_mi(self, islem_adi, kullanilan_islemler):
        return islem_adi in self.ISLEM_TURLERI and islem_adi not in kullanilan_islemler
