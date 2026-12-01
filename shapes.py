from lines import plot

def _hline(surf, x0, x1, y, color):         
    for x in range(x0, x1 + 1):
        plot(surf, x, y, color)

def midpoint_circle(surf, cx, cy, r, color, fill=False):
    cx, cy, r = int(cx), int(cy), int(r)
    x, y, d = 0, r, 1 - r                   
    while x <= y:                          
        if fill:                            
            for yy in (cy + y, cy - y):
                _hline(surf, cx - x, cx + x, yy, color)
            for yy in (cy + x, cy - x):
                _hline(surf, cx - y, cx + y, yy, color)
        else:                              
            for px, py in [(x, y), (y, x), (-x, y), (-y, x),
                        (x, -y), (y, -x), (-x, -y), (-y, -x)]:
                plot(surf, cx + px, cy + py, color)
        if d < 0:
            d += 2 * x + 3                 
        else:
            d += 2 * (x - y) + 5           
            y -= 1
        x += 1

def _four(surf, cx, cy, x, y, color):       
    for px, py in [(x, y), (-x, y), (x, -y), (-x, -y)]:
        plot(surf, cx + px, cy + py, color)

def midpoint_ellipse(surf, cx, cy, rx, ry, color):
    cx, cy, rx, ry = int(cx), int(cy), int(rx), int(ry)
    x, y = 0, ry
    rx2, ry2 = rx * rx, ry * ry
    d = ry2 - rx2 * ry + rx2 / 4            
    while ry2 * x < rx2 * y:                
        _four(surf, cx, cy, x, y, color)
        if d < 0:
            d += ry2 * (2 * x + 3)
        else:
            d += ry2 * (2 * x + 3) + rx2 * (2 - 2 * y)
            y -= 1
        x += 1
    d = ry2 * (x + 0.5) ** 2 + rx2 * (y - 1) ** 2 - rx2 * ry2  
    while y >= 0:                           
        _four(surf, cx, cy, x, y, color)
        if d > 0:
            d += rx2 * (3 - 2 * y)
        else:
            d += rx2 * (3 - 2 * y) + ry2 * (2 * x + 2)
            x += 1
        y -= 1