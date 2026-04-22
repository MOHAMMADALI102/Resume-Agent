import turtle
import json
import os
import argparse
import random

# --- AI Theme Logic ---
# In a real app, this would call an LLM. Here, we use keyword-based coordination.
PALETTE_MAP = {
    "ocean": {"primary": "#134E4A", "secondary": "#0D9488", "background": "#F0FDFA", "sidebar": "#115E59"},
    "forest": {"primary": "#064E3B", "secondary": "#059669", "background": "#ECFDF5", "sidebar": "#064E3B"},
    "sunset": {"primary": "#7C2D12", "secondary": "#EA580C", "background": "#FFF7ED", "sidebar": "#7C2D12"},
    "midnight": {"primary": "#1E1B4B", "secondary": "#4F46E5", "background": "#F5F3FF", "sidebar": "#1E1B4B"},
    "minimalist": {"primary": "#18181B", "secondary": "#71717A", "background": "#FFFFFF", "sidebar": "#F4F4F5"},
    "royal": {"primary": "#4C1D95", "secondary": "#8B5CF6", "background": "#F5F3FF", "sidebar": "#4C1D95"}
}

LAYOUTS = ["split-30-70", "split-70-30", "single-col"]

def generate_theme(prompt):
    prompt = prompt.lower()
    theme = PALETTE_MAP.get("minimalist").copy() # Default
    
    for key in PALETTE_MAP:
        if key in prompt:
            theme = PALETTE_MAP[key].copy()
            break
            
    # Random layout if not specified
    theme["layout"] = random.choice(LAYOUTS)
    if "sidebar" in prompt: theme["layout"] = "split-30-70"
    if "single" in prompt: theme["layout"] = "single-col"
    
    return theme

# --- Turtle Thumbnail Generator ---
def draw_thumbnail(theme, output_name):
    screen = turtle.Screen()
    screen.setup(400, 600)
    screen.tracer(0)
    t = turtle.Turtle()
    t.hideturtle()
    
    # Background
    t.penup(); t.goto(-200, 300); t.pendown()
    t.color(theme["background"]); t.begin_fill()
    for _ in range(2): t.forward(400); t.right(90); t.forward(600); t.right(90)
    t.end_fill()
    
    # Header
    t.penup(); t.goto(-200, 300); t.pendown()
    t.color(theme["primary"]); t.begin_fill()
    for _ in range(2): t.forward(400); t.right(90); t.forward(100); t.right(90)
    t.end_fill()
    
    # Sidebar (if applicable)
    if "split" in theme["layout"]:
        is_left = "30-70" in theme["layout"]
        side_x = -200 if is_left else 80
        t.penup(); t.goto(side_x, 200); t.pendown()
        t.color(theme["sidebar"]); t.begin_fill()
        for _ in range(2): t.forward(120); t.right(90); t.forward(500); t.right(90)
        t.end_fill()
        
    # Dummy Content Lines
    t.penup(); t.goto(-160, 260); t.color("#ffffff")
    t.write("NAME", font=("Arial", 18, "bold"))
    
    # Save (Turtle normally saves to PostScript, which is hard to preview in web)
    # So for this preview, we'll store a placeholder URL or a "Generated" tag
    screen.update()
    # screen.getcanvas().postscript(file=output_name + ".ps") # Skipping PS conversion for now

def update_list(new_entry):
    path = "public/templates/list.json"
    data = []
    if os.path.exists(path):
        with open(path, "r") as f:
            data = json.load(f)
    
    data.append(new_entry)
    with open(path, "w") as f:
        json.dump(data, f, indent=4)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--prompt", required=True)
    args = parser.parse_args()
    
    prompt = args.prompt
    theme = generate_theme(prompt)
    id_name = prompt.replace(" ", "-").lower() + "-" + str(random.randint(100, 999))
    
    new_entry = {
        "id": id_name,
        "name": prompt.title(),
        "description": f"AI-Generated theme based on: {prompt}",
        "preview": "https://images.unsplash.com/photo-1618005182384-a83a8bd57fbe?w=400&h=600&fit=crop", # Placeholder
        "theme": theme
    }
    
    # draw_thumbnail(theme, f"public/previews/{id_name}") # Turtle needs a DISPLAY to run
    update_list(new_entry)
    print(f"✅ Template '{prompt}' generated successfully!")
    print(f"🎨 Theme: {json.dumps(theme)}")

if __name__ == "__main__":
    main()
