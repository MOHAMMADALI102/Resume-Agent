import turtle
import math

# --- Modern Color Palette ---
COLORS = {
    "primary": "#1B2631",      # Deep Navy
    "secondary": "#2E86C1",    # Lapis Blue
    "background": "#F4F7F6",   # Soft Off-White
    "accent": "#D4AC0D",       # Muted Gold
    "text_main": "#212F3C",    # Dark Charcoal
    "text_sub": "#7B7D7D",     # Slate Gray
    "white": "#FFFFFF",
    "divider": "#D5DBDB",
    "sidebar": "#17202A",      # Very Dark Navy
}

def draw_rounded_rectangle(t, x, y, width, height, radius, color):
    t.penup()
    t.goto(x + radius, y)
    t.setheading(0)
    t.pendown()
    t.color(color)
    t.begin_fill()
    for _ in range(2):
        t.forward(width - 2 * radius)
        t.circle(-radius, 90)
        t.forward(height - 2 * radius)
        t.circle(-radius, 90)
    t.end_fill()

def draw_shadow(t, x, y, width, height, radius, offset=8, blur_steps=4):
    """Draws a soft drop shadow behind a box."""
    t.penup()
    for i in range(blur_steps, 0, -1):
        # Extremely light gray simulation for shadow
        shadow_color = "#EBEDEF"
        draw_rounded_rectangle(t, x + offset + (i*1.5), y - offset - (i*1.5), width, height, radius + (i*1.5), shadow_color)

def draw_gradient_rect(t, x, y, width, height, color_start, color_end):
    """Draws a vertical gradient by blending two colors."""
    def hex_to_rgb(hex_color):
        hex_color = hex_color.lstrip('#')
        return tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))
    def rgb_to_hex(rgb):
        return '#{:02x}{:02x}{:02x}'.format(*rgb)
    c1 = hex_to_rgb(color_start); c2 = hex_to_rgb(color_end)
    steps = 40; step_h = height / steps
    for i in range(steps):
        r = int(c1[0] + (c2[0] - c1[0]) * (i / steps))
        g = int(c1[1] + (c2[1] - c1[1]) * (i / steps))
        b = int(c1[2] + (c2[2] - c1[2]) * (i / steps))
        t.penup(); t.goto(x, y - (i * step_h)); t.pendown()
        t.color(rgb_to_hex((r, g, b))); t.begin_fill()
        for _ in range(2):
            t.forward(width); t.right(90); t.forward(step_h + 1); t.right(90)
        t.end_fill()

def draw_abstract_bg(t, screen_width, screen_height):
    """Draws a subtle micro-dot pattern for the background."""
    spacing = 50
    t.color("#EAEDED")
    for i in range(-screen_width//2, screen_width//2, spacing):
        for j in range(-screen_height//2, screen_height//2, spacing):
            t.penup(); t.goto(i, j); t.pendown(); t.circle(0.5)

def draw_icon_phone(t, x, y, size, color):
    t.penup(); t.goto(x + size/2, y - size/2); t.pendown(); t.color(color)
    t.pensize(2); t.circle(size/3, 180); t.pensize(1)

def draw_icon_email(t, x, y, size, color):
    t.penup(); t.goto(x, y); t.pendown(); t.color(color)
    for _ in range(2): t.forward(size); t.right(90); t.forward(size * 0.6); t.right(90)
    t.goto(x + size/2, y - size * 0.4); t.goto(x + size, y)

def draw_circle_frame(t, x, y, radius, color, border_color=None):
    t.penup(); t.goto(x, y - radius); t.setheading(0); t.pendown()
    if border_color: t.pencolor(border_color); t.pensize(3)
    else: t.pencolor(color)
    t.color(color); t.begin_fill(); t.circle(radius); t.end_fill(); t.pensize(1)

def write_text(t, x, y, text, color, font_size, font_weight="normal", align="left"):
    t.penup(); t.goto(x, y); t.color(color)
    t.write(text, align=align, font=("Segoe UI", font_size, font_weight))

def draw_accent_line(t, x, y, width, height, color):
    t.penup(); t.goto(x, y); t.pendown(); t.color(color); t.begin_fill()
    for _ in range(2): t.forward(width); t.right(90); t.forward(height); t.right(90)
    t.end_fill()
    t.color(color)
    t.begin_fill()
    for _ in range(2):
        t.forward(width)
        t.right(90)
        t.forward(height)
        t.right(90)
    t.end_fill()

def draw_resume_template(t, screen_width, screen_height, user_info):
    # 1. Modern Background
    draw_rounded_rectangle(t, -screen_width/2, screen_height/2, screen_width, screen_height, 0, COLORS["background"])
    draw_abstract_bg(t, screen_width, screen_height)

    # 2. Main Floating Card With Shadow
    card_w = screen_width * 0.90
    card_h = screen_height * 0.92
    card_x = -card_w/2
    card_y = card_h/2
    
    draw_shadow(t, card_x, card_y, card_w, card_h, 20)
    draw_rounded_rectangle(t, card_x, card_y, card_w, card_h, 20, COLORS["white"])

    # 3. Sidebar (Material Style - Subtle tint)
    sidebar_w = card_w * 0.32
    draw_rounded_rectangle(t, card_x, card_y, sidebar_w, card_h, 20, COLORS["sidebar"])
    
    # --- Sidebar Content ---
    t_side_x = card_x + 30
    
    # Profile Photo (Circular Frame with Gradient border)
    draw_circle_frame(t, card_x + sidebar_w/2, card_y - 70, 65, COLORS["secondary"], COLORS["white"])
    
    # Contact Sections with Icons
    y_contact = card_y - 230
    write_text(t, t_side_x, y_contact, "CONTACT", COLORS["white"], 13, "bold")
    draw_accent_line(t, t_side_x, y_contact - 10, sidebar_w - 60, 2, COLORS["accent"])
    
    y_contact -= 50
    # Phone Icon + Text
    draw_icon_phone(t, t_side_x, y_contact, 15, COLORS["accent"])
    write_text(t, t_side_x + 25, y_contact - 12, user_info.get('phone', '+1 234 567 890'), COLORS["text_sub"], 10)
    
    y_contact -= 35
    # Email Icon + Text
    draw_icon_email(t, t_side_x, y_contact, 15, COLORS["accent"])
    write_text(t, t_side_x + 25, y_contact - 12, user_info.get('email', 'email@example.com'), COLORS["text_sub"], 10)
    
    # Skills (Better Pills)
    y_skills = y_contact - 60
    write_text(t, t_side_x, y_skills, "CORE SKILLS", COLORS["white"], 13, "bold")
    draw_accent_line(t, t_side_x, y_skills - 10, sidebar_w - 60, 2, COLORS["accent"])
    
    y_skills -= 50
    skills = user_info.get('skills', ["Python", "UI/UX", "Management"])
    for skill in skills:
        pill_w = len(skill) * 8 + 20
        draw_rounded_rectangle(t, t_side_x, y_skills + 5, pill_w, 24, 12, COLORS["primary"])
        write_text(t, t_side_x + 10, y_skills - 12, skill, COLORS["white"], 9, "bold")
        y_skills -= 35

    # --- Main Content Area ---
    t_main_x = card_x + sidebar_w + 40
    main_w = card_w - sidebar_w - 80
    
    # Name Header with Gradient
    write_text(t, t_main_x, card_y - 80, user_info.get('name', 'John Doe').upper(), COLORS["primary"], 34, "bold")
    write_text(t, t_main_x, card_y - 120, user_info.get('title', 'Senior Architect'), COLORS["secondary"], 16, "italic")
    draw_gradient_rect(t, t_main_x, card_y - 145, main_w, 4, COLORS["secondary"], COLORS["accent"])
    
    # Summary
    y_sec = card_y - 190
    write_text(t, t_main_x, y_sec, "OBJECTIVE", COLORS["primary"], 12, "bold")
    draw_accent_line(t, t_main_x, y_sec - 10, 80, 3, COLORS["secondary"])
    write_text(t, t_main_x, y_sec - 45, user_info.get('summary', "Driven professional focused on excellence."), COLORS["text_main"], 11)
    
    # Experience
    y_sec -= 120
    write_text(t, t_main_x, y_sec, "EXPERIENCE", COLORS["primary"], 12, "bold")
    draw_accent_line(t, t_main_x, y_sec - 10, 80, 3, COLORS["secondary"])
    
    exp = user_info.get('experience', [{"title": "Company | Position", "dates": "2020", "desc": "Role description"}])
    y_sec -= 50
    for e in exp:
        write_text(t, t_main_x, y_sec, e['title'], COLORS["text_main"], 11, "bold")
        write_text(t, t_main_x + main_w, y_sec, e['dates'], COLORS["secondary"], 9, "bold", align="right")
        write_text(t, t_main_x, y_sec - 22, e['desc'], COLORS["text_sub"], 10)
        y_sec -= 90

    # Education
    y_edu = y_exp - 20
    write_text(t, t_main_x, y_edu, "EDUCATION", COLORS["primary"], 12, "bold")
    draw_accent_line(t, t_main_x, y_edu - 10, main_width, 1, COLORS["divider"])
    
    write_text(t, t_main_x, y_edu - 40, user_info.get('education_place', "University of Technology"), COLORS["text_main"], 11, "bold")
    write_text(t, t_main_x, y_edu - 60, user_info.get('education_degree', "B.Sc. Computer Science, 2019"), COLORS["text_sub"], 10)



def draw_rectangle(t, x, y, width, height, color):
    # Compatibility wrapper for existing rectangle calls
    draw_rounded_rectangle(t, x, y, width, height, 0, color)

def draw_memo_template(t, screen_width, screen_height):
    # Overall background
    draw_rounded_rectangle(t, -screen_width/2, screen_height/2, screen_width, screen_height, 0, COLORS["background"])
    
    # Premium Header
    header_h = 140
    draw_rounded_rectangle(t, -screen_width/2, screen_height/2, screen_width, header_h, 0, COLORS["primary"])
    
    # Geometric Accent
    draw_accent_line(t, -screen_width/2, screen_height/2 - header_h + 5, screen_width, 5, COLORS["accent"])
    
    write_text(t, 0, screen_height/2 - 90, "INTERNAL MEMORANDUM", COLORS["white"], 24, "bold", "center")
    
    # Fields
    x_left = -screen_width/2 + 60
    field_y = screen_height/2 - 180
    fields = [
        ("TO:", "All Creative & Tech Staff"),
        ("FROM:", "The Executive Office"),
        ("DATE:", "April 07, 2026"),
        ("SUBJECT:", "Visual Design System Upgrade")
    ]
    
    for label, value in fields:
        write_text(t, x_left, field_y, label, COLORS["secondary"], 12, "bold")
        write_text(t, x_left + 120, field_y, value, COLORS["text_main"], 12)
        draw_accent_line(t, x_left, field_y - 12, screen_width - 120, 1, COLORS["divider"])
        field_y -= 50

    # Body Content with refined typography
    body_y = field_y - 20
    body_text = (
        "We are pleased to announce the official rollout of our new premium design system.\n\n"
        "This update focuses on minimalist elegance, improved readability, and a more\n"
        "professional aesthetic. All internal documents should now utilize these refined\n"
        "templates to maintain consistency across our branding.\n\n"
        "Thank you for your continued dedication to excellence."
    )
    write_text(t, x_left, body_y, body_text, COLORS["text_main"], 11)
    
    # Footer
    write_text(t, 0, -screen_height/2 + 60, "PROPRIETARY & CONFIDENTIAL", COLORS["text_sub"], 9, "bold", "center")


def main():
    screen = turtle.Screen()
    screen.title("Python Turtle Template Maker")
    
    # Use standard screen sizes
    screen_width = 800
    screen_height = 800
    screen.setup(width=screen_width, height=screen_height)
    
    # Turn off animation for instant drawing
    screen.tracer(0) 
    
    t = turtle.Turtle()
    t.hideturtle()
    t.speed(0)

    # Prompt user
    prompt = screen.textinput(
        "Template Maker", 
        "What type of template do you want?\n(Options: 'resume', 'memo')"
    )
    
    if prompt:
        prompt = prompt.lower().strip()
        t.clear()
        
        if "resume" in prompt:
            user_info = {}
            # Start dynamic prompts
            user_info['name'] = screen.textinput("Resume Details", "Enter your Full Name:") or "John Doe"
            user_info['title'] = screen.textinput("Resume Details", "Enter your Profession:") or "Professional Title"
            user_info['email'] = screen.textinput("Resume Details", "Enter your Email:") or "email@example.com"
            user_info['phone'] = screen.textinput("Resume Details", "Enter your Phone Number:") or "+1 234 567 890"
            skills_str = screen.textinput("Resume Details", "Enter your Skills (comma separated):") or "Python, Design, Strategy"
            user_info['skills'] = [s.strip() for s in skills_str.split(',')]
            user_info['summary'] = screen.textinput("Resume Details", "Enter a short Summary about yourself:") or "Experienced professional with deep expertise."
            
            # Simple single job for now, or use defaults
            user_info['experience'] = [
                {
                    "title": screen.textinput("Experience", "Your current company and job title:") or "Company Name | Job Title",
                    "dates": screen.textinput("Experience", "Your working dates (e.g., 2020 - Present):") or "2020 - Present",
                    "desc": "• Primary responsibilities and achievements."
                }
            ]
            
            user_info['education_place'] = screen.textinput("Education", "Your University:") or "University Name"
            user_info['education_degree'] = screen.textinput("Education", "Your Degree & Year:") or "Bachelor's Degree, 2018"

            draw_resume_template(t, screen_width, screen_height, user_info)
        elif "memo" in prompt:
            draw_memo_template(t, screen_width, screen_height)
        else:
            write_text(t, 0, 0, f"Sorry, I don't have a template for '{prompt}'.\nTry 'resume' or 'memo'.", COLORS["primary"], 20, align="center")
    else:
         write_text(t, 0, 0, "No input provided. Please restart.", COLORS["primary"], 20, align="center")

         
    # Render final canvas
    screen.update()
    
    # Wait for click to close
    screen.exitonclick()

if __name__ == "__main__":
    main()