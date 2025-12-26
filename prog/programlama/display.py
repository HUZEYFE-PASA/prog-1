# -*- coding: utf-8 -*-
# Ekran Yöneticisi

class EkranYoneticisi:
    
    ADAM_ASMACA_GORSELLERI = [
        # 6 hak - Başlangıç
        """
        
        
        
        
        
        ═══════════════
        """,
        # 5 hak - Direk
        """
        
            ║
            ║
            ║
            ║
        ═══════════════
        """,
        # 4 hak - Üst çubuk
        """
            ╔═══════╗
            ║
            ║
            ║
            ║
        ═══════════════
        """,
        # 3 hak - Baş
        """
            ╔═══════╗
            ║       ●
            ║
            ║
            ║
        ═══════════════
        """,
        # 2 hak - Gövde ve kollar
        """
            ╔═══════╗
            ║       ●
            ║      ╱│╲
            ║
            ║
        ═══════════════
        """,
        # 1 hak - Bir bacak
        """
            ╔═══════╗
            ║       ●
            ║      ╱│╲
            ║      ╱
            ║
        ═══════════════
        """,
        # 0 hak - Tam adam
        """
            ╔═══════╗
            ║       ●
            ║      ╱│╲
            ║      ╱ ╲
            ║
        ═══════════════
        """
    ]
    
    def adam_goster(self, kalan_hak):
        asama = 6 - kalan_hak
        print(self.ADAM_ASMACA_GORSELLERI[asama])
    
    def durum_goster(self, oyun_durumu):
        print("\n" + "▓"*50)
        print("░░░ OYUN DURUMU ░░░")
        print("▓"*50)
        
        self.adam_goster(oyun_durumu.kalan_hak)
        
        kelime_gorunum = ' '.join(oyun_durumu.gosterilen_kelime)
        print(f"\n▶ Kelime: {kelime_gorunum}")
        
        if oyun_durumu.denenen_harfler:
            sirali_harfler = sorted(list(oyun_durumu.denenen_harfler))
            harf_listesi = ', '.join(sirali_harfler)
            print(f"▶ Denenen Harfler: {harf_listesi}")
        else:
            print("▶ Denenen Harfler: Henüz yok")
        
        print(f"\n♥ Kalan Hak: {oyun_durumu.kalan_hak}")
        print(f"★ Bonus: {oyun_durumu.bonus_sayisi}")
        print(f"◆ Skor: {oyun_durumu.toplam_skor}")
        print("▓"*50 + "\n")
    
    def menu_goster(self):
        print("┌─────────────────────────────┐")
        print("│   Ne yapmak istersiniz?     │")
        print("├─────────────────────────────┤")
        print("│ [1] Harf tahmin et          │")
        print("│ [2] İşlem çöz               │")
        print("│ [3] İpucu al                │")
        print("│ [4] Çıkış                   │")
        print("└─────────────────────────────┘")
        print()
