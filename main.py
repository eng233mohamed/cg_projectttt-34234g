import math, random, pygame
import lines, shapes, curves, entities as ent
from transformations import rotate_about

W, H, PIVOT = 700, 600, (350, 570)                       
SHIELD = ((100, 560), (600, 560), (0, -480), (0, 480))   
SHIELD_PTS = [curves.hermite_point(*SHIELD, i / 80) for i in range(81)]  

def new_game():
    return dict(score=0, lives=3, enemies=[], lasers=[], fx=[], timer=0, cool=0, angle=0.0)

def barrel_tip(angle):                     
    return rotate_about(PIVOT[0], PIVOT[1] - 45, *PIVOT, angle)

def update(g, keys):
    g["cool"] -= 1
    if (keys[pygame.K_SPACE] or pygame.mouse.get_pressed()[0]) and g["cool"] <= 0:
        g["lasers"].append(ent.Laser(*barrel_tip(g["angle"]), g["angle"]))
        g["cool"] = 12                     
    g["timer"] -= 1
    if g["timer"] <= 0:                     
        g["enemies"].append(ent.Asteroid() if random.random() < 0.65 else ent.UFO())
        g["timer"] = max(20, 60 - g["score"] // 20)
    for o in g["enemies"] + g["lasers"] + g["fx"]:
        o.update()
    for l in g["lasers"]:                   
        for e in g["enemies"]:
            if l.alive and e.alive and any(e.hit(x, y) for x, y in l.points()):
                l.alive = e.alive = False
                g["score"] += e.points
                g["fx"].append(ent.Explosion(e.x, e.y))
    for e in g["enemies"]:                  
        r = getattr(e, "r", 0) + 4
        if e.alive and (e.y > H - 15 or any(ent.circle_hit(sx, sy, e.x, e.y, r) for sx, sy in SHIELD_PTS)):
            e.alive = False
            g["lives"] -= 1
            g["fx"].append(ent.Explosion(e.x, e.y))
    for k in ("enemies", "lasers", "fx"):  
        g[k] = [o for o in g[k] if o.alive]

def draw(screen, font, g, debug):
    screen.fill((8, 8, 24))
    curves.draw_hermite(screen, *SHIELD, (90, 200, 255), steps=80, thick=2)  
    if debug:
        curves.draw_hermite_debug(screen, *SHIELD)
    for o in g["enemies"] + g["lasers"] + g["fx"]:
        o.draw(screen, debug)
    shapes.midpoint_circle(screen, *PIVOT, 22, (60, 160, 90), fill=True)     
    shapes.midpoint_circle(screen, *PIVOT, 26, (150, 255, 170))
    lines.draw_thick_line(screen, *PIVOT, *barrel_tip(g["angle"]), (150, 255, 170), 3)
    hud = f"Score {g['score']}   Lives {g['lives']}   Mode: {lines.mode} (L)   Debug (D): {'ON' if debug else 'OFF'}"
    screen.blit(font.render(hud, True, (255, 255, 255)), (10, 10))
    if g["lives"] <= 0:
        msg = font.render("GAME OVER - press R to restart", True, (255, 220, 80))
        screen.blit(msg, msg.get_rect(center=(W // 2, H // 2)))

def main():
    pygame.init()
    screen = pygame.display.set_mode((W, H))
    pygame.display.set_caption("Laser Defender")
    font, clock = pygame.font.SysFont(None, 26), pygame.time.Clock()
    g, debug = new_game(), False
    while True:
        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                return
            if e.type == pygame.MOUSEMOTION:             
                g["angle"] = math.atan2(e.pos[0] - PIVOT[0], PIVOT[1] - e.pos[1])
            if e.type == pygame.KEYDOWN:
                if e.key == pygame.K_l: lines.toggle_mode()
                if e.key == pygame.K_d: debug = not debug
                if e.key == pygame.K_r: g = new_game()
        keys = pygame.key.get_pressed()
        g["angle"] += 0.04 * (keys[pygame.K_RIGHT] - keys[pygame.K_LEFT])   
        g["angle"] = max(-1.4, min(1.4, g["angle"]))                       
        if g["lives"] > 0:
            update(g, keys)
        draw(screen, font, g, debug)
        pygame.display.flip()
        clock.tick(60)

if __name__ == "__main__":
    main()