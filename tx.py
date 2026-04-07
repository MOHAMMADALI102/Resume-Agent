import turtle

def draw_rectangle(t, x, y, width, height, color):
    t.penup()
    t.goto(x, y)
    t.pendown()
    t.color(color)
    t.begin_fill()
    for _ in range(2):
        t.forward(width)
        t.right(90)
        t.forward(height)
        t.right(90)
    t.end_fill()

def write_text(t, x, y, text, color, font_size, font_weight="normal", align="left"):
    t.penup()
    t.goto(x, y)
    t.color(color)
    t.write(text, align=align, font=("Arial", font_size, font_weight))

def draw_resume_template(t, screen_width, screen_height, user_info):
    # Sidebar
    sidebar_width = screen_width * 0.35
    draw_rectangle(t, -screen_width/2, screen_height/2, sidebar_width, screen_height, "#2C3E50")
    
    # Main Body Background
    main_width = screen_width - sidebar_width
    draw_rectangle(t, -screen_width/2 + sidebar_width, screen_height/2, main_width, screen_height, "#ECF0F1")
    
    # --- Sidebar Content ---
    t_sidebar_x = -screen_width/2 + 30
    # Profile Picture Placeholder
    t.penup()
    t.goto(-screen_width/2 + sidebar_width/2, screen_height/2 - 100)
    t.color("#E74C3C")
    t.begin_fill()
    t.circle(50)
    t.end_fill()
    
    # Contact Info
    write_text(t, t_sidebar_x, screen_height/2 - 220, "CONTACT", "#FFFFFF", 16, "bold")
    draw_rectangle(t, t_sidebar_x, screen_height/2 - 230, sidebar_width - 60, 2, "#FFFFFF")
    
    write_text(t, t_sidebar_x, screen_height/2 - 260, f"📞 {user_info.get('phone', '+1 234 567 890')}", "#BDC3C7", 12)
    write_text(t, t_sidebar_x, screen_height/2 - 290, f"✉ {user_info.get('email', 'email@example.com')}", "#BDC3C7", 12)
    write_text(t, t_sidebar_x, screen_height/2 - 320, f"📍 {user_info.get('location', 'City, Country')}", "#BDC3C7", 12)
    write_text(t, t_sidebar_x, screen_height/2 - 350, f"🔗 {user_info.get('linkedin', 'linkedin.com/in/user')}", "#BDC3C7", 12)
    
    # Skills
    write_text(t, t_sidebar_x, screen_height/2 - 420, "SKILLS", "#FFFFFF", 16, "bold")
    draw_rectangle(t, t_sidebar_x, screen_height/2 - 430, sidebar_width - 60, 2, "#FFFFFF")
    
    y_skill = screen_height/2 - 460
    skills = user_info.get('skills', ["Python Programming", "Graphic Design", "Communication", "Decision Making", "Data Analysis"])
    for skill in skills:
        write_text(t, t_sidebar_x, y_skill, f"• {skill}", "#BDC3C7", 12)
        y_skill -= 30
        
    # --- Main Content ---
    t_main_x = -screen_width/2 + sidebar_width + 40
    
    # Name and Title
    write_text(t, t_main_x, screen_height/2 - 80, user_info.get('name', 'JOHN DOE').upper(), "#2C3E50", 36, "bold")
    write_text(t, t_main_x, screen_height/2 - 120, user_info.get('title', 'Professional Title / Profession'), "#34495E", 18, "italic")
    
    # Summary
    write_text(t, t_main_x, screen_height/2 - 180, "SUMMARY", "#2980B9", 16, "bold")
    draw_rectangle(t, t_main_x, screen_height/2 - 190, main_width - 80, 2, "#2980B9")
    write_text(t, t_main_x, screen_height/2 - 220, user_info.get('summary', "Highly motivated professional with experience in building\ninnovative solutions and leading teams."), "#7F8C8D", 12)
    
    # Experience
    write_text(t, t_main_x, screen_height/2 - 300, "EXPERIENCE", "#2980B9", 16, "bold")
    draw_rectangle(t, t_main_x, screen_height/2 - 310, main_width - 80, 2, "#2980B9")
    
    experience = user_info.get('experience', [
        {"title": "Company Name | Job Title", "dates": "2020 - Present", "desc": "• Led development of core products.\n• Increased efficiency by 20%.\n• Managed a team of 5 members."},
        {"title": "Previous Company | Junior Role", "dates": "2018 - 2020", "desc": "• Supported daily operations and metrics tracking.\n• Developed internal tools."}
    ])
    
    y_exp = screen_height/2 - 340
    for exp in experience:
        write_text(t, t_main_x, y_exp, exp['title'], "#2C3E50", 14, "bold")
        write_text(t, t_main_x, y_exp - 25, exp['dates'], "#7F8C8D", 10, "italic")
        write_text(t, t_main_x, y_exp - 50, exp['desc'], "#7F8C8D", 11)
        y_exp -= 120

    # Education
    write_text(t, t_main_x, screen_height/2 - 580, "EDUCATION", "#2980B9", 16, "bold")
    draw_rectangle(t, t_main_x, screen_height/2 - 590, main_width - 80, 2, "#2980B9")
    
    write_text(t, t_main_x, screen_height/2 - 620, user_info.get('education_place', "University Name"), "#2C3E50", 14, "bold")
    write_text(t, t_main_x, screen_height/2 - 645, user_info.get('education_degree', "Bachelor of Science in Field, 2018"), "#7F8C8D", 11)



def draw_memo_template(t, screen_width, screen_height):
    # Overall background
    draw_rectangle(t, -screen_width/2, screen_height/2, screen_width, screen_height, "#FDFEFE")
    
    # Header Pattern
    draw_rectangle(t, -screen_width/2, screen_height/2, screen_width, 100, "#8E44AD")
    write_text(t, 0, screen_height/2 - 70, "COMPANY MEMORANDUM", "#FFFFFF", 28, "bold", "center")
    
    # Fields
    x_left = -screen_width/2 + 50
    write_text(t, x_left, screen_height/2 - 160, "TO:", "#8E44AD", 14, "bold")
    write_text(t, x_left + 100, screen_height/2 - 160, "All Staff", "#2C3E50", 14)
    draw_rectangle(t, x_left, screen_height/2 - 165, screen_width - 100, 1, "#BDC3C7")

    write_text(t, x_left, screen_height/2 - 210, "FROM:", "#8E44AD", 14, "bold")
    write_text(t, x_left + 100, screen_height/2 - 210, "Management", "#2C3E50", 14)
    draw_rectangle(t, x_left, screen_height/2 - 215, screen_width - 100, 1, "#BDC3C7")

    write_text(t, x_left, screen_height/2 - 260, "DATE:", "#8E44AD", 14, "bold")
    write_text(t, x_left + 100, screen_height/2 - 260, "Today's Date", "#2C3E50", 14)
    draw_rectangle(t, x_left, screen_height/2 - 265, screen_width - 100, 1, "#BDC3C7")

    write_text(t, x_left, screen_height/2 - 310, "SUBJECT:", "#8E44AD", 14, "bold")
    write_text(t, x_left + 100, screen_height/2 - 310, "Important Updates", "#2C3E50", 14)
    draw_rectangle(t, x_left, screen_height/2 - 315, screen_width - 100, 1, "#BDC3C7")

    # Body
    body_text = (
        "This is a placeholder for the main body of the memorandum.\n"
        "Here you can write out any formal updates, policies, or notifications\n"
        "for the team.\n\n"
        "A memo template often features a spacious area for context, and\n"
        "clear headers as presented above. The minimalist design ensures readability\n"
        "and professionalism."
    )
    write_text(t, x_left, screen_height/2 - 380, body_text, "#34495E", 12)
    
    # Footer
    write_text(t, 0, -screen_height/2 + 50, "CONFIDENTIAL", "#E74C3C", 10, "bold", "center")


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
            write_text(t, 0, 0, f"Sorry, I don't have a template for '{prompt}'.\nTry 'resume' or 'memo'.", "black", 20, align="center")
    else:
         write_text(t, 0, 0, "No input provided. Please restart.", "black", 20, align="center")

         
    # Render final canvas
    screen.update()
    
    # Wait for click to close
    screen.exitonclick()

if __name__ == "__main__":
    main()