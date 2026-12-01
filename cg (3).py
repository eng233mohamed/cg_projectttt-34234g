mode = "Bresenham"                         

def toggle_mode():                         
    global mode
    mode = "DDA" if mode == "Bresenham" else "Bresenham"

def plot(surf, x, y, color):                
    if 0 <= x < surf.get_width() and 0 <= y < surf.get_height():
        surf.set_at((int(x), int(y)), color)

def dda_line(surf, x0, y0, x1, y1, color):
    steps = int(max(abs(x1 - x0), abs(y1 - y0)))   
    if steps == 0:                                 
        plot(surf, round(x0), round(y0), color)
        return
    dx, dy = (x1 - x0) / steps, (y1 - y0) / steps  
    x, y = x0, y0
    for _ in range(steps + 1):
        plot(surf, round(x), round(y), color)
        x += dx                                   
        y += dy

def bresenham_line(surf, x0, y0, x1, y1, color):
    x0, y0, x1, y1 = round(x0), round(y0), round(x1), round(y1)
    steep = abs(y1 - y0) > abs(x1 - x0)            
    if steep:
        x0, y0, x1, y1 = y0, x0, y1, x1
    if x0 > x1:                                    
        x0, x1, y0, y1 = x1, x0, y1, y0
    dx, dy = x1 - x0, abs(y1 - y0)
    err, y = dx // 2, y0                           
    ystep = 1 if y0 < y1 else -1
    for x in range(x0, x1 + 1):
        if steep:
            plot(surf, y, x, color)                
        else:
            plot(surf, x, y, color)
        err -= dy
        if err < 0:                                
            y += ystep
            err += dx

def draw_line(surf, x0, y0, x1, y1, color):        
    (dda_line if mode == "DDA" else bresenham_line)(surf, x0, y0, x1, y1, color)

def draw_thick_line(surf, x0, y0, x1, y1, color, thickness=3):
    shallow = abs(x1 - x0) >= abs(y1 - y0)         
    for o in range(-((thickness - 1) // 2), thickness // 2 + 1):   
        if shallow:
            draw_line(surf, x0, y0 + o, x1, y1 + o, color)   
        else:
            draw_line(surf, x0 + o, y0, x1 + o, y1, color)