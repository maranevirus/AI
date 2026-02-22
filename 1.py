import tkinter as tk

def draw_my_pixel(canvas, x0, y0, color, size=16):
    x_start = x0 * size
    y_start = y0 * size
    canvas.create_rectangle(x_start, y_start, x_start + size, y_start + size, fill=color, outline="")

def my_line(canvas, x1, y1, x2, y2, c):
    xd = abs(x2 - x1)
    yd = abs(y2 - y1)
    
    colors = ["white", "blue", "green", "cyan", "red", "magenta", "brown", "lightgray", 
              "darkgray", "lightblue", "lightgreen", "lightcyan", "pink", "purple", "yellow"]
    
    col_idx = 0 if c == 16 else (c % 16)
    current_color = colors[col_idx]

    if xd >= yd:
        if xd == 0:
            draw_my_pixel(canvas, x1, y1, current_color)
            return
        
        y = y1
        yr = xd // 2
        for sh in range(xd + 1):
            x = x1 + sh if x1 < x2 else x1 - sh
            
            if c == 16:
                current_color = colors[col_idx % 15]
                col_idx += 1
            
            draw_my_pixel(canvas, x, y, current_color)
            
            yr += yd
            if yr >= xd:
                yr -= xd
                y = y + 1 if y1 < y2 else y - 1
    else:
        x = x1
        xr = yd // 2
        for sh in range(yd + 1):
            y = y1 + sh if y1 < y2 else y1 - sh
            
            if c == 16:
                current_color = colors[col_idx % 15]
                col_idx += 1
                
            draw_my_pixel(canvas, x, y, current_color)
            
            xr += xd
            if xr >= yd:
                xr -= yd
                x = x + 1 if x1 < x2 else x - 1

root = tk.Tk()
root.title("Лабораторна робота №1 - Лінії")
canvas = tk.Canvas(root, width=800, height=600, bg="black")
canvas.pack()

my_line(canvas, 5, 5, 20, 5, 3)     
my_line(canvas, 5, 7, 5, 20, 2)     
my_line(canvas, 10, 10, 30, 15, 1)  
my_line(canvas, 35, 10, 40, 30, 16) 

root.mainloop()