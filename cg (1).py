import lines, shapes
from transformations import rotate_about

M = [[ 2, -2,  1,  1],
    [-3,  3, -2, -1],
    [ 0,  0,  1,  0],
    [ 1,  0,  0,  0]]

def parametric_line(p0, p1, t):            
    return (p0[0] + t * (p1[0] - p0[0]), p0[1] + t * (p1[1] - p0[1]))

def hermite_point(p0, p1, t0, t1, t):
    T = [t ** 3, t ** 2, t, 1]              
    G = [p0, p1, t0, t1]                    
    w = [sum(T[r] * M[r][c] for r in range(4)) for c in range(4)]   
    return (sum(w[i] * G[i][0] for i in range(4)),                 
            sum(w[i] * G[i][1] for i in range(4)))                 

def draw_hermite(surf, p0, p1, t0, t1, color, steps=40, thick=1):
    prev = p0                              
    for i in range(1, steps + 1):
        cur = hermite_point(p0, p1, t0, t1, i / steps)
        if thick > 1:
            lines.draw_thick_line(surf, *prev, *cur, color, thick)
        else:
            lines.draw_line(surf, *prev, *cur, color)
        prev = cur

def draw_hermite_debug(surf, p0, p1, t0, t1):
    for p, t in ((p0, t0), (p1, t1)):
        shapes.midpoint_circle(surf, p[0], p[1], 4, (255, 60, 60), fill=True)  
        tip = (p[0] + t[0] * 0.15, p[1] + t[1] * 0.15)       
        lines.draw_line(surf, *p, *tip, (255, 160, 40))
        back = parametric_line(tip, p, 0.15)                 
        for a in (0.5, -0.5):                                
            wx, wy = rotate_about(back[0], back[1], tip[0], tip[1], a)
            lines.draw_line(surf, *tip, wx, wy, (255, 160, 40))