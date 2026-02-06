# interaction.py
import pygame

def handle_reactor_click(pos, game):
    if game.state == "DETAIL":
        r = game.selected_reactor
        if pos[1] < 180: # Üst şeride tıklayınca geri dön
            game.state = "MAP"
            return "Haritaya Donuldu"
        
        # BASINC TAHLIYE
        if 150 <= pos[0] <= 330 and 550 <= pos[1] <= 600:
            r.pressure = max(100.0, r.pressure - 40.0)
            return "Basinc Tahliye Edildi!"

        # YAKIT EKLE
        if 350 <= pos[0] <= 530 and 550 <= pos[1] <= 600:
            if game.money >= 5.0:
                game.money -= 5.0
                r.fuel = min(100.0, r.fuel + 25.0)
                return "Yakit Eklendi (-5B)"
            else: return "Yetersiz Butce!"
        return None

    # HARİTADA TIKLAMA: Atık toplama ve Detay ekranı
    for r in game.reactors:
        rect = pygame.Rect(r.base_x, r.base_y, 240, 150)
        if rect.collidepoint(pos):
            # Elle Atık Toplama: Reaktördeki atığı merkezi depoya aktar
            collected = int(r.waste)
            game.total_waste += collected
            r.waste = 0 
            
            game.selected_reactor = r
            game.state = "DETAIL"
            return f"{collected} Ton Atik Toplandi ve Detay Acildi"
    
    return None