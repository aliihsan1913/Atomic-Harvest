# reactor_logic.py
class NuclearPhysics:
    @staticmethod
    def smr_logic(reactor):
        # SMR: Küçük hacim, Pu-239 üretimi (Breeding)
        # Yakıt azaldıkça verim düşer ama atık üretimi stabildir.
        reactor.efficiency = 0.8 + (reactor.fuel / 500)
        
    @staticmethod
    def thorium_logic(reactor):
        # Thorium: Molten Salt (Erimiş Tuz) dengesi
        # Çorba kıvamı (viskozite) ve U-233 dönüşümü
        # Eğer çok ısınırsa tuz donar ve reaktör durur.
        if reactor.heat > 90: reactor.is_running = False
        reactor.efficiency = 1.2 # Yüksek verim, düşük atık