import random
import math
import random
import math

class Reactor:
    def to_dict(self):
        return {
            "type": self.type,
            "x": self.base_x,
            "y": self.base_y,
            "fuel": self.fuel,
            "pressure": self.pressure,
            "waste": self.waste,
            "is_melted": self.is_melted
        }
    def __init__(self, r_type, x, y):
        from constants import REACTOR_DATA
        self.type = r_type
        self.stats = REACTOR_DATA[r_type]
        self.base_x = x
        self.base_y = y
        self.fuel = 100.0
        self.waste = 0.0
        self.pressure = 100.0
        self.uranium_rods = 5
        self.power_history = [0] * 50 # Osiloskop verisi
        self.angle = random.uniform(0, 6.28)
        self.is_melted = False # Patlama durumu

    def get_pos(self):
        # Reaktörün hafif titreme hareketi
        self.angle += 0.1
        return self.base_x, self.base_y + math.sin(self.angle) * 1.5

    def work(self):
        """Enerji üretir, basınç artırır ve veri kaydeder."""
        if self.fuel > 0 and not self.is_melted:
            # Yakıt tüketimi
            self.fuel -= self.stats["f_burn"]
            # Atık üretimi
            self.waste += self.stats["w_gen"]
            
            # Basınç artışı (Her karede)
            self.pressure += 0.05
            
            # Güç verisini kaydet (Grafik için küçük gürültü ekleyerek)
            current_pwr = self.stats["pwr"] + random.uniform(-1, 1)
            self.power_history.append(current_pwr)
            if len(self.power_history) > 50:
                self.power_history.pop(0)
            
            return current_pwr
        return 0

    def refill(self):
        if not self.is_melted:
            self.fuel = 100.0

    def to_dict(self):
        # Reaktör verilerini kaydedilebilir sözlük formatına çevirir
        return {
            "type": self.type,
            "x": self.base_x,
            "y": self.base_y,
            "fuel": self.fuel,
            "pressure": self.pressure,
            "waste": self.waste,
            "is_melted": self.is_melted
        }

class Particle:
    """Bacalardan çıkan buhar parçacıkları."""
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.size = random.randint(4, 8)
        self.alpha = 255 # Şeffaflık
        self.vel_y = random.uniform(-1, -3) # Yukarı çıkış hızı
        self.vel_x = random.uniform(-0.5, 0.5) # Yatay salınım

    def update(self):
        """Parçacığı hareket ettirir ve şeffaflaştırır."""
        self.y += self.vel_y
        self.x += self.vel_x
        self.alpha -= 5 # Her karede daha görünmez olur
        
        # Eğer alpha 0'dan küçükse parçacık ölmüştür
        return self.alpha > 0
class Reactor:
    def __init__(self, r_type, x, y):
        from constants import REACTOR_DATA
        self.type = r_type
        self.stats = REACTOR_DATA[r_type]
        self.base_x, self.base_y = x, y
        self.fuel = 100.0
        self.waste = 0.0
        self.pressure = 100.0
        self.uranium_rods = 5
        self.power_history = [0] * 50 # Grafiğin can damarı
        self.angle = random.uniform(0, 6.28)
        self.is_melted = False # Patlama kontrolü

    def get_pos(self):
        self.angle += 0.1
        return self.base_x, self.base_y + math.sin(self.angle) * 1.5

    def work(self):
        if self.fuel > 0 and not self.is_melted:
            self.fuel -= self.stats["f_burn"]
            # Atık artık reaktörün içinde birikir, toplanmayı bekler
            self.waste += self.stats["w_gen"]
            
            # Basınç artışı
            self.pressure += 0.1
            
            # Güç verisini kaydet (Grafik için)
            current_pwr = self.stats["pwr"] + random.uniform(-2, 2)
            self.power_history.append(current_pwr)
            if len(self.power_history) > 50: self.power_history.pop(0)
            
            return current_pwr
        return 0