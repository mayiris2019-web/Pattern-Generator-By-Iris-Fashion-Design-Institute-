import turtle
from measurements import SMALL_SIZE
from pattern_logic import get_back_calculations

def draw_iris_back():
    t = turtle.Turtle()
    s = turtle.Screen()
    s.setup(width=800, height=1000)
    t.speed(0)
    
    # Scale: 1cm = 20 pixels
    sc = 20
    # IRIS Margin: 5cm from top and left
    ox = -300 + (5 * sc)
    oy = 400 - (5 * sc)

    # တွက်ချက်မှုများ ရယူခြင်း
    bust_w, waist_w, bw_h = get_back_calculations(SMALL_SIZE)

    # 1. Center Back Line (CB)
    t.penup(); t.goto(ox, oy); t.pendown()
    t.setheading(-90); t.forward(SMALL_SIZE["wl_depth"] * sc)
    wl_base = t.pos()

    # 2. Neck Curve (6cm wide, 2cm deep)
    t.penup(); t.goto(ox, oy - (2 * sc)); t.pendown()
    t.goto(ox + (6 * sc), oy) 
    neck_pt = t.pos()

    # 3. Shoulder (12.5cm on 3.5cm slope)
    t.goto(ox + (18.5 * sc), oy - (3.5 * sc))
    sh_pt = t.pos()

    # 4. Back Width Point (BW/2 = 16.5cm)
    t.penup(); t.goto(ox, oy - (12 * sc)); t.pendown()
    t.forward(bw_h * sc)
    bw_pt = t.pos()

    # 5. Armhole (Shoulder -> BW -> BL+1.5cm)
    t.penup(); t.goto(sh_pt); t.pendown()
    t.goto(bw_pt)
    # Bust point logic: B/4-1
    arm_base = (ox + (bust_w * sc), oy - (SMALL_SIZE["bl_depth"] * sc) + (1.5 * sc))
    t.goto(arm_base)

    # 6. Side Seam & Waist (19cm)
    t.goto(ox + (waist_w * sc), oy - (SMALL_SIZE["wl_depth"] * sc))
    t.goto(wl_base)

    t.hideturtle()
    s.mainloop()

if __name__ == "__main__":
    draw_iris_back()
