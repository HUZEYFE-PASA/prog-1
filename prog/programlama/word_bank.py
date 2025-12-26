# -*- coding: utf-8 -*-
# Kelime Havuzu Sistemi

import random

class KelimeHavuzu:
    
    def __init__(self):
        self._kelime_gruplari = {
            'meyveler': ['elma', 'armut', 'muz', 'üzüm', 'kiraz', 
                        'portakal', 'çilek', 'karpuz', 'kavun', 'şeftali'],
            'hayvanlar': ['kedi', 'köpek', 'kuş', 'balık', 'aslan',
                         'fil', 'zebra', 'maymun', 'tavşan', 'kaplumbağa']
        }
    
    def rastgele_kelime_sec(self):
        tum_kategoriler = list(self._kelime_gruplari.keys())
        secilen_kategori = random.choice(tum_kategoriler)
        secilen_kelime = random.choice(self._kelime_gruplari[secilen_kategori])
        return secilen_kelime, secilen_kategori
