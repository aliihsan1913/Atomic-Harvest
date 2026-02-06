import pygame
import sys
import random
import math
import json
import os
from constants import *
from entities import Reactor, Particle
from interaction import handle_reactor_click

# --- EXE İÇİN YOL DÜZELTİCİ (Mühendislik Çözümü) ---
def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)

def format_money(val):
    if val >= 1000: return f"${val/1000:.2f}T"
    return f"${val:.2f}B"

class Game:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((1200, 900))
        pygame.display.set_caption("Atomic Harvest: Final EXE Edition")
        self.clock = pygame.time.Clock()
        self.font = pygame.font.SysFont("Consolas", 16, bold=True)
        self.big_font = pygame.font.SysFont("Consolas", 32, bold=True)
        
        self.load_assets()
        self.money, self.world_health, self.total_waste = 36.66, 100.0, 0
        self.reactors, self.particles = [], []
        self.state, self.selected_reactor = "MAP", None
        self.log, self.shake_amount = "Sistem Hazir. EXE Baslatildi.", 0
        self.user_answer = ""
        self.milestone_reached = False

    def load_assets(self):
        try:
            # resource_path kullanımı burada kritik!
            bg_path = resource_path("assets/bg.png")
            self.bg_image = pygame.transform.smoothscale(pygame.image.load(bg_path).convert(), (1200, 900))
            
            self.reactor_images = {}
            for k in ["SMR", "Nuclear", "Thorium", "Fusion", "Antimatter"]:
                r_path = resource_path(f"assets/{k.lower()}.png")
                img = pygame.image.load(r_path).convert_alpha()
                self.reactor_images[k] = pygame.transform.smoothscale(img, (240, 150))
        except Exception as e:
            print(f"Gorsel hatasi: {e}"); pygame.quit(); sys.exit()

    def save_game(self):
        data = {"money": self.money, "health": self.world_health, "waste": self.total_waste, "reactors": [r.to_dict() for r in self.reactors]}
        with open("save_data.json", "w") as f: json.dump(data, f)
        self.log = "OYUN KAYDEDILDI (S)"

    def load_game(self):
        try:
            with open("save_data.json", "r") as f:
                data = json.load(f)
                self.money, self.world_health, self.total_waste = data["money"], data["health"], data["waste"]
                self.reactors = []
                for rd in data["reactors"]:
                    r = Reactor(rd["type"], rd["x"], rd["y"])
                    r.fuel, r.pressure, r.waste, r.is_melted = rd["fuel"], rd["pressure"], rd["waste"], rd["is_melted"]
                    self.reactors.append(r)
            self.log = "KAYIT YUKLENDI (L)"
        except: self.log = "Kayit dosyasi bulunamadi!"

    def handle_input(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT: pygame.quit(); sys.exit()
            
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE: self.state = "QUIT_PROMPT"
                
                if self.state == "QUIT_PROMPT":
                    if event.key == pygame.K_y: pygame.quit(); sys.exit()
                    if event.key == pygame.K_n: self.state = "MAP"
                elif self.state == "RICHEST":
                    if event.key == pygame.K_RETURN: self.state = "MAP"; self.log = "Vizyonun kaydedildi!"
                    elif event.key == pygame.K_BACKSPACE: self.user_answer = self.user_answer[:-1]
                    else: self.user_answer += event.unicode
                elif self.state in ["MAP", "DETAIL"]:
                    buy_map = {pygame.K_1:"SMR", pygame.K_2:"Nuclear", pygame.K_3:"Thorium", pygame.K_4:"Fusion", pygame.K_5:"Antimatter"}
                    if event.key in buy_map: self.buy(buy_map[event.key])
                    if event.key == pygame.K_o: self.dispose_waste("OCEAN")
                    if event.key == pygame.K_p: self.dispose_waste("DEEP_WELL")
                    if event.key == pygame.K_s: self.save_game()
                    if event.key == pygame.K_l: self.load_game()

            if event.type == pygame.MOUSEBUTTONDOWN and self.state in ["MAP", "DETAIL"]:
                msg = handle_reactor_click(event.pos, self)
                if msg: self.log = msg

    def buy(self, r_type):
        cost = REACTOR_DATA[r_type]["cost"]
        if self.money >= cost:
            self.money -= cost
            idx = len(self.reactors)
            x, y = 50 + (idx % 3) * 280, 200 + (idx // 3) * 220
            self.reactors.append(Reactor(r_type, x, y))
            self.log = f"{r_type} kuruldu. (-{cost}B)"
        else: self.log = "YETERSIZ SERMAYE!"

    def dispose_waste(self, method):
        if self.total_waste <= 0: return
        if method == "OCEAN": self.world_health -= (self.total_waste * 0.05); self.total_waste = 0; self.log = "Atiklar döküldü!"
        elif method == "DEEP_WELL":
            cost = self.total_waste * 0.5
            if self.money >= cost: self.money -= cost; self.total_waste = 0; self.world_health -= 0.01; self.log = f"Gider: {cost:.1f}B"
            else: self.log = "Bütçe yetersiz!"

    def update(self):
        if self.world_health <= 0 or self.state in ["QUIT_PROMPT", "RICHEST"]: return
        if self.money >= 100000.0 and not self.milestone_reached:
            self.milestone_reached = True; self.state = "RICHEST"
        if self.shake_amount > 0: self.shake_amount -= 1
        for r in self.reactors:
            if not r.is_melted:
                self.money += r.work() * 0.0001
                if r.pressure > 180: r.is_melted, self.world_health, self.shake_amount, self.log = True, self.world_health-25, 20, "MELTDOWN!"
            if r.fuel > 0 and not r.is_melted and random.random() < 0.1:
                rx, ry = r.get_pos(); self.particles.append(Particle(rx + 110, ry))
        self.particles = [p for p in self.particles if p.update()]

    def draw(self):
        ox, oy = random.randint(-self.shake_amount, self.shake_amount), random.randint(-self.shake_amount, self.shake_amount)
        self.screen.blit(self.bg_image, (0, 0))
        pygame.draw.rect(self.screen, (20, 20, 25), (0, 0, 1200, 180))
        self.screen.blit(self.font.render(f"KASA: {format_money(self.money)}", True, WHITE), (30+ox, 30+oy))
        self.screen.blit(self.font.render(f"DUNYA SAGLIGI: %{int(self.world_health)}", True, (0,255,0) if self.world_health > 50 else RED), (30, 70))
        self.screen.blit(self.font.render(f"LOG: {self.log}", True, GOLD), (30, 120))
        if self.state == "MAP": self.draw_map_ui(ox, oy)
        elif self.state == "DETAIL": self.draw_reactor_details()
        elif self.state == "QUIT_PROMPT": self.draw_overlay("CIKMAK ISTIYOR MUSUN? (Y/N)", RED)
        elif self.state == "RICHEST": self.draw_richest_ui()
        if self.world_health <= 0:
            s = pygame.Surface((1200, 900), pygame.SRCALPHA); s.fill((133, 154, 1, 180))
            self.screen.blit(s, (0, 0)); self.screen.blit(self.font.render("DUNYA COKTU!", True, WHITE), (500, 450))
        pygame.display.flip()

    def draw_map_ui(self, ox, oy):
        y_p, menu = 20, [("--- TEKNOLOJI ---", GOLD), ("1: SMR (25B)", WHITE), ("2: Nukleer (150B)", WHITE), ("3: Toryum (900B)", WHITE), ("4: Fuzyon (4.5T)", (100, 100, 255)), ("5: Antimadde (15T)", (255, 100, 255)), ("--- LOJISTIK ---", GOLD), (f"DEPO: {int(self.total_waste)}T", RED), ("O: OKYANUS", RED), ("P: DERIN KUYU", (0, 200, 0))]
        for t, c in menu: self.screen.blit(self.font.render(t, True, c), (950+ox, y_p+oy)); y_p += 30
        for r in self.reactors:
            rx, ry = r.get_pos(); rx, ry = rx+ox, ry+oy
            self.screen.blit(self.reactor_images[r.type], (rx, ry))
            if r.is_melted: 
                s = pygame.Surface((240, 150), pygame.SRCALPHA); s.fill((0,0,0,180)); self.screen.blit(s, (rx, ry))
                self.screen.blit(self.font.render("PATLADI", True, RED), (rx+80, ry+60))
            else:
                pygame.draw.rect(self.screen, RED, (rx+20, ry+130, 200, 8))
                pygame.draw.rect(self.screen, (0, 255, 0), (rx+20, ry+130, r.fuel*2.0, 8))
                self.screen.blit(self.font.render(f"Atik: {int(r.waste)}T", True, WHITE), (rx+20, ry+20))

    def draw_reactor_details(self):
        r = self.selected_reactor
        pygame.draw.rect(self.screen, (30, 30, 35), (100, 200, 1000, 600), border_radius=20)
        self.screen.blit(self.font.render(f"--- {r.type} PANEL ---", True, (0, 255, 255)), (400, 230))
        self.screen.blit(self.font.render("BASINC BARI", True, WHITE), (650, 320))
        p_w = min(350, (r.pressure / 180) * 350)
        pygame.draw.rect(self.screen, (50, 50, 50), (650, 350, 350, 40), border_radius=5)
        pygame.draw.rect(self.screen, RED if r.pressure > 140 else (0, 255, 0), (650, 350, p_w, 40), border_radius=5)
        self.draw_oscilloscope(r, 650, 450, 350, 150)
        for i in range(r.uranium_rods):
            c = (0, 255, 0) if r.fuel > (i*20) else (50, 50, 50)
            pygame.draw.rect(self.screen, c, (150+i*40, 300, 30, 200), border_radius=5)
        self.draw_detail_button("BASINC TAHLIYE", (150, 550), (100, 0, 0))
        self.draw_detail_button("YAKIT EKLE", (350, 550), (0, 100, 0))

    def draw_overlay(self, text, color):
        overlay = pygame.Surface((1200, 900), pygame.SRCALPHA); overlay.fill((0, 0, 0, 200))
        self.screen.blit(overlay, (0,0))
        txt = self.big_font.render(text, True, color)
        self.screen.blit(txt, (600 - txt.get_width()//2, 450))

    def draw_richest_ui(self):
        overlay = pygame.Surface((1200, 900), pygame.SRCALPHA); overlay.fill((0, 0, 0, 230))
        self.screen.blit(overlay, (0,0))
        t1 = self.big_font.render("TEBRIKLER! DUNYANIN EN ZENGIN INSANISIN!", True, GOLD)
        self.screen.blit(t1, (600 - t1.get_width()//2, 300))
        pygame.draw.rect(self.screen, (50, 50, 50), (300, 500, 600, 50), border_radius=10)
        ans_surf = self.font.render(self.user_answer + "|", True, WHITE)
        self.screen.blit(ans_surf, (310, 515))

    def draw_oscilloscope(self, r, x, y, w, h):
        pygame.draw.rect(self.screen, (10, 30, 10), (x, y, w, h), border_radius=5)
        if len(r.power_history) > 2:
            pts = [(x + (i*(w/49)), (y+h) - (p/(r.stats["pwr"]*1.5))*h) for i, p in enumerate(r.power_history)]
            pygame.draw.lines(self.screen, (0, 255, 0), False, pts, 2)

    def draw_detail_button(self, text, pos, color):
        pygame.draw.rect(self.screen, color, (pos[0], pos[1], 180, 50), border_radius=10)
        self.screen.blit(self.font.render(text, True, WHITE), (pos[0]+15, pos[1]+15))

    def run(self):
        while True: self.handle_input(); self.update(); self.draw(); self.clock.tick(30)

if __name__ == "__main__": Game().run()