import math

def translate(x, y, dx, dy):                
    return x + dx, y + dy

def rotate_point(x, y, angle):              
    c, s = math.cos(angle), math.sin(angle)
    return x * c - y * s, x * s + y * c     

def rotate_about(x, y, px, py, angle):      
    x, y = translate(x, y, -px, -py)        
    x, y = rotate_point(x, y, angle)       
    return translate(x, y, px, py)          

def translate_all(points, dx, dy):          
    return [translate(x, y, dx, dy) for x, y in points]

def rotate_all(points, px, py, angle):     
    return [rotate_about(x, y, px, py, angle) for x, y in points]