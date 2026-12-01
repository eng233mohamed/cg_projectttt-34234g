import math, random
import lines, shapes, curves
from transformations import rotate_about

def circle_hit(px, py, cx, cy, r):          
    return (px - cx) ** 2 + (py - cy) ** 2 <= r * r

def ellipse_hit(px, py, cx, cy, rx, ry):    
    return ((px - cx) / rx) ** 2 + ((py - cy) / ry) ** 2 <= 1

class Laser:
    def __init__(self, x, y, angle):
        self.x, self.y, self.alive = x, y, True
        self.dx, self.dy = math.sin(angle) * 14, -math.cos(angle) * 14   
    def update(self):
        self.x += self.dx
        self.y += self.dy
        self.alive = -20 < self.x < 720 and -20 < self.y < 620
    def points(self):                      
        return [(self.x, self.y), (self.x - self.dx * 0.7, self.y - self.dy * 0.7)]
    def draw(self, surf, debug=False):
        lines.draw_thick_line(surf, self.x, self.y, self.x - self.dx * 1.4,
                              self.y - self.dy * 1.4, (255, 60, 60), 3)

class Asteroid:
    points = 10                           
    def __init__(self):
        self.x, self.y, self.r = random.randint(40, 660), -30, random.randint(14, 28)
        self.vx, self.vy = random.uniform(-1, 1), random.uniform(1.5, 3)
        self.spin, self.alive = 0.0, True
    def update(self):
        self.x += self.vx
        self.y += self.vy
        self.spin += 0.05                  
        self.alive = -50 < self.x < 750
    def hit(self, px, py):
        return circle_hit(px, py, self.x, self.y, self.r + 3)
    def draw(self, surf, debug=False):
        c = (190, 160, 120)
        shapes.midpoint_circle(surf, self.x, self.y, self.r, c)
        for k in range(4):                  
            ex, ey = rotate_about(self.x + self.r, self.y, self.x, self.y,
                                  self.spin + k * math.pi / 2)
            lines.draw_line(surf, self.x, self.y, ex, ey, c)
        if debug:
            shapes.midpoint_circle(surf, self.x, self.y, self.r + 3, (0, 255, 0))

class UFO:
    points, rx, ry, r = 25, 26, 12, 16      
    def __init__(self):
        x0 = random.randint(100, 600)
        k = random.choice([-300, 300])      
        self.p0, self.p1 = (x0, -30), (x0 + random.randint(-120, 120), 620)
        self.t0 = self.t1 = (k, 500)
        self.t, self.alive = 0.0, True
        self.x, self.y = self.p0
    def update(self):
        self.t = min(self.t + 0.004, 1)     
        self.x, self.y = curves.hermite_point(self.p0, self.p1, self.t0, self.t1, self.t)
    def hit(self, px, py):
        return ellipse_hit(px, py, self.x, self.y, self.rx + 3, self.ry + 3)
    def draw(self, surf, debug=False):
        shapes.midpoint_ellipse(surf, self.x, self.y, self.rx, self.ry, (255, 90, 200))
        shapes.midpoint_circle(surf, self.x, self.y - 8, 9, (255, 150, 230))  
        if debug:
            curves.draw_hermite(surf, self.p0, self.p1, self.t0, self.t1, (255, 255, 0))
            curves.draw_hermite_debug(surf, self.p0, self.p1, self.t0, self.t1)
            shapes.midpoint_ellipse(surf, self.x, self.y, self.rx + 3, self.ry + 3, (0, 255, 0))

class Explosion:
    def __init__(self, x, y):
        self.x, self.y, self.r, self.alive = x, y, 4, True
    def update(self):
        self.r += 2                         
        self.alive = self.r < 36
    def draw(self, surf, debug=False):
        fade = max(0, 255 - self.r * 6)     
        shapes.midpoint_circle(surf, self.x, self.y, self.r, (255, fade, 0))
        if self.r > 10:
            shapes.midpoint_circle(surf, self.x, self.y, self.r - 8, (255, 255, fade))