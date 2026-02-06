# constants.py
PASTEL_GREEN = (193, 225, 193)
UI_DARK = (20, 20, 25)
WHITE = (255, 255, 255)
GOLD = (255, 215, 0)
RED = (200, 50, 50)

# Milyar $ bazlı büyük ekonomi
REACTOR_DATA = {
    "SMR": {"cost": 25.0, "pwr": 60, "w_gen": 0.05, "f_burn": 0.015},
    "Nuclear": {"cost": 150.0, "pwr": 350, "w_gen": 0.3, "f_burn": 0.06},
    "Thorium": {"cost": 900.0, "pwr": 1200, "w_gen": 0.02, "f_burn": 0.03},
    "Fusion": {"cost": 4500.0, "pwr": 8000, "w_gen": 0.0, "f_burn": 0.1},
    "Antimatter": {"cost": 15000.0, "pwr": 45000, "w_gen": 0.0, "f_burn": 0.3}
}

MAX_WASTE_CAPACITY = 1000 # Atık kapasitesi artırıldı