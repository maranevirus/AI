import math
from PIL import Image

width, height = 800, 600

balls = [
    (0, 14, 0, 4, (0, 200, 255)),     
    (-4, 12, 3, 2.5, (255, 50, 50)),  
    (4, 11, 2, 2, (50, 255, 100)),    
    (0, 10, -4, 3, (255, 0, 255))    
]

light_pos = (5.0, 2.0, 6.0)


def intersect_ray_sphere(xv, yv, zv, xo, yo, zo, r):
    a = xv*xv + yv*yv + zv*zv
    b = -2 * (xv*xo + yv*yo + zv*zo)
    c = xo*xo + yo*yo + zo*zo - r*r

    d = b*b - 4*a*c
    if d < 0:
        return -1

    t1 = (-b + math.sqrt(d)) / (2*a)
    t2 = (-b - math.sqrt(d)) / (2*a)

    tmin = -1
    if t1 > 0:
        tmin = t1
    if t2 > 0 and (tmin < 0 or t2 < tmin):
        tmin = t2

    return tmin


def count_light(xl, yl, zl, x, y, z, ball):
    xo, yo, zo, _, _ = ball

    x1, y1, z1 = xl - x, yl - y, zl - z
    x2, y2, z2 = x - xo, y - yo, z - zo

    v1 = math.sqrt(x1*x1 + y1*y1 + z1*z1)
    v2 = math.sqrt(x2*x2 + y2*y2 + z2*z2)

    if v1 == 0 or v2 == 0:
        return 0

    angcos = (x1*x2 + y1*y2 + z1*z2) / (v1 * v2)
    return angcos * 1.1 + 0.7   


def apply_light(color, light):
    b, g, r = color

    light = max(0, min(light, 2))

    if light <= 1:
        return (
            int(b * light),
            int(g * light),
            int(r * light)
        )
    else:
        return (
            int(255 - (255 - b) * (2 - light)),
            int(255 - (255 - g) * (2 - light)),
            int(255 - (255 - r) * (2 - light))
        )


img = Image.new("RGB", (width, height))
pixels = img.load()

for y in range(height):
    for x in range(width):

        xv = x - width/2
        yv = 500
        zv = y - height/2

        tmin = -1
        hit_ball = None

        for ball in balls:
            t = intersect_ray_sphere(xv, yv, zv, ball[0], ball[1], ball[2], ball[3])
            if t > 0 and (tmin < 0 or t < tmin):
                tmin = t
                hit_ball = ball

        if tmin <= 0:
            pixels[x, y] = (10, 10, 25) 
        else:
            xi = xv * tmin
            yi = yv * tmin
            zi = zv * tmin

            light = count_light(*light_pos, xi, yi, zi, hit_ball)
            color = apply_light(hit_ball[4], light)

            pixels[x, y] = (color[2], color[1], color[0]) 

img.save("raytrace_custom.bmp")

