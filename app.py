import pygame
import sys
import math

# ----------------------------
# 1. INITIALIZE PYGAME
# ----------------------------
pygame.init()

# WINDOW SETUP (Portrait Mode)
WIDTH, HEIGHT = 400, 850
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("FoodRescue Mobile")

# COLORS
BG_COLOR = (245, 245, 255)       # Very light purple/white
HEADER_BG = (200, 180, 255)      # Light purple for header background (if needed)
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY_TEXT = (100, 100, 100)

# Card Colors
CARD_GREEN = (46, 204, 113)
CARD_PURPLE = (200, 50, 200)
CARD_ORANGE = (255, 165, 0)

# Button Colors
BTN_PURPLE_LIGHT = (220, 200, 255)
BTN_PURPLE_DARK = (180, 150, 240)

# Stat Colors
STAT_RED = (231, 76, 60)
STAT_BLUE = (52, 152, 219)
STAT_GREEN = (46, 204, 113)

# FONTS
try:
    font_title = pygame.font.SysFont("Arial", 28, bold=True)
    font_header = pygame.font.SysFont("Arial", 22, bold=True)
    font_body = pygame.font.SysFont("Arial", 18)
    font_small = pygame.font.SysFont("Arial", 14)
    font_tiny = pygame.font.SysFont("Arial", 12)
except:
    font_title = pygame.font.Font(None, 36)
    font_header = pygame.font.Font(None, 28)
    font_body = pygame.font.Font(None, 24)
    font_small = pygame.font.Font(None, 20)
    font_tiny = pygame.font.Font(None, 16)

# ----------------------------
# 2. HELPER FUNCTIONS
# ----------------------------

def draw_rounded_rect(surface, color, rect, radius=15):
    """Draws a rectangle with rounded corners."""
    pygame.draw.rect(surface, color, rect, border_radius=radius)

def draw_card(surface, x, y, w, h, color, title, btn_text, image_placeholder_color, img_filename=None):
    """Draws a functionality card."""
    # Card Background
    card_rect = pygame.Rect(x, y, w, h)
    draw_rounded_rect(surface, color, card_rect, 15)
    
    # Title
    text_surf = font_header.render(title, True, BLACK)
    surface.blit(text_surf, (x + 15, y + 15))
    
    # Button (Buy Now / Donate Now)
    btn_rect = pygame.Rect(x + 15, y + 55, 100, 30)
    draw_rounded_rect(surface, BTN_PURPLE_LIGHT, btn_rect, 15)
    btn_text_surf = font_tiny.render(btn_text, True, BLACK)
    surface.blit(btn_text_surf, (
        btn_rect.centerx - btn_text_surf.get_width() // 2,
        btn_rect.centery - btn_text_surf.get_height() // 2
    ))
    
    # Details Text
    details_surf = font_tiny.render("Details", True, BLACK)
    surface.blit(details_surf, (x + 15, y + h - 25))
    
    # Image (Right side)
    # Increased size to 100x100
    img_size = 100
    img_rect = pygame.Rect(x + w - img_size - 15, y + (h - img_size) // 2, img_size, img_size)
    
    img_loaded = False
    if img_filename:
        try:
            full_path = os.path.join(current_dir, img_filename)
            if os.path.exists(full_path):
                card_img = pygame.image.load(full_path)
                card_img = pygame.transform.scale(card_img, (img_size, img_size))
                surface.blit(card_img, img_rect)
                img_loaded = True
        except Exception as e:
            print(f"Error loading {img_filename}: {e}")
            
    if not img_loaded:
        # Fallback: Draw a box representing the image
        pygame.draw.rect(surface, image_placeholder_color, img_rect, border_radius=10)
        # Add a label to the placeholder
        placeholder_text = font_tiny.render("IMG", True, WHITE)
        surface.blit(placeholder_text, (img_rect.centerx - 10, img_rect.centery - 8))

def draw_circular_stat(surface, x, y, radius, color, value_main, value_sub, label):
    """Draws a circular progress-like stat."""
    # Ring
    pygame.draw.circle(surface, color, (x, y), radius, 5)
    
    # Text inside
    # Split value_main (e.g. "3.2") and value_sub (e.g. "kg")
    main_surf = font_title.render(value_main, True, BLACK)
    sub_surf = font_small.render(value_sub, True, GRAY_TEXT)
    
    # Position text
    total_w = main_surf.get_width() + sub_surf.get_width()
    start_x = x - total_w // 2
    
    surface.blit(main_surf, (start_x, y - main_surf.get_height() // 2))
    surface.blit(sub_surf, (start_x + main_surf.get_width(), y - main_surf.get_height() // 2 + 8))
    
    # Label below
    label_surf = font_small.render(label, True, GRAY_TEXT)
    surface.blit(label_surf, (x - label_surf.get_width() // 2, y + radius + 10))

# LOAD IMAGES
import os
current_dir = os.path.dirname(os.path.abspath(__file__))
icon_images = [None, None, None, None]
icon_files = ["home.png", "map.png", "bell.png", "user.png"]

for i, filename in enumerate(icon_files):
    try:
        full_path = os.path.join(current_dir, filename)
        img = pygame.image.load(full_path)
        icon_images[i] = pygame.transform.scale(img, (24, 24))
        print(f"Loaded {filename} successfully from {full_path}")
    except Exception as e:
        print(f"Failed to load {filename}: {e}")

# Load Logo
logo_img = None
try:
    logo_path = os.path.join(current_dir, "logo.png")
    if os.path.exists(logo_path):
        logo_raw = pygame.image.load(logo_path)
        # Scale logo to fit in 140x40 area roughly, keep aspect ratio if possible or just fit height
        # Let's scale to height 40
        aspect_ratio = logo_raw.get_width() / logo_raw.get_height()
        new_h = 40
        new_w = int(new_h * aspect_ratio)
        logo_img = pygame.transform.scale(logo_raw, (new_w, new_h))
        print("Loaded logo.png successfully")
except Exception as e:
    print(f"Failed to load logo.png: {e}")

# Load Sound
click_sound = None
try:
    sound_path = os.path.join(current_dir, "click.wav")
    if os.path.exists(sound_path):
        click_sound = pygame.mixer.Sound(sound_path)
        print("Loaded click.wav successfully")
except Exception as e:
    print(f"Failed to load click.wav: {e}")

# Load Sound 2
click2_sound = None
try:
    sound2_path = os.path.join(current_dir, "click2.wav")
    if os.path.exists(sound2_path):
        click2_sound = pygame.mixer.Sound(sound2_path)
        print("Loaded click2.wav successfully")
except Exception as e:
    print(f"Failed to load click2.wav: {e}")

# Load Sound 3 (Notification)
noti_sound = None
try:
    noti_path = os.path.join(current_dir, "noti.wav")
    if os.path.exists(noti_path):
        noti_sound = pygame.mixer.Sound(noti_path)
        print("Loaded noti.wav successfully")
except Exception as e:
    print(f"Failed to load noti.wav: {e}")

# ----------------------------
# API CONNECTION
# ----------------------------
import threading
import requests
import time

# Stats Variables (Shared)
stat_food_saved = "0"
stat_carbon = "0"
stat_money = "0"

def fetch_stats_loop():
    """Fetches stats from the API continuously in a background thread."""
    global stat_food_saved, stat_carbon, stat_money
    while True:
        try:
            # print("Fetching stats from API...") # Commented out to reduce spam
            response = requests.get('http://127.0.0.1:5000/api/stats')
            if response.status_code == 200:
                data = response.json()
                # Update variables (convert to string if needed)
                stat_food_saved = str(data.get("food_saved", "0"))
                stat_carbon = str(data.get("carbon_impact", "0"))
                stat_money = str(data.get("money_saved", "0"))
                # print(f"Stats updated: {data}")
            else:
                print("API Error: Status", response.status_code)
        except Exception as e:
            # print(f"Could not connect to API: {e}")
            pass
        
        time.sleep(1) # Refresh every 1 second

# Start Auto-Fetch Loop
threading.Thread(target=fetch_stats_loop, daemon=True).start()

# ----------------------------
# 3. MAIN LOOP
# ----------------------------
clock = pygame.time.Clock()
running = True

# Layout Constants
CONTENT_START_Y = 110
CARD_H = 140
CARD_SPACING = 20

while running:
    # Handle Events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            
        if event.type == pygame.MOUSEBUTTONDOWN:
            mouse_pos = event.pos
            
            # --- CONTENT CLICKS ---
            # Card 1 Button
            c1_y = CONTENT_START_Y + 30
            btn1_rect = pygame.Rect(20 + 15, c1_y + 55, 100, 30)
            
            # Card 2 Button
            c2_y = CONTENT_START_Y + 30 + CARD_H + CARD_SPACING
            btn2_rect = pygame.Rect(20 + 15, c2_y + 55, 100, 30)
            
            # Card 3 Button
            c3_y = CONTENT_START_Y + 30 + 2*(CARD_H + CARD_SPACING)
            btn3_rect = pygame.Rect(20 + 15, c3_y + 55, 100, 30)
            
            # Dashboard Area
            dash_y = CONTENT_START_Y + 30 + 3*(CARD_H + CARD_SPACING) - 10
            dash_rect = pygame.Rect(0, dash_y, WIDTH, HEIGHT - 70 - dash_y)
            
            if btn1_rect.collidepoint(mouse_pos):
                print("Jumping to the Discounted Food Page...")
                if click_sound: click_sound.play()
            elif btn2_rect.collidepoint(mouse_pos):
                print("Jumping to the Mystery Food Hub Page...")
                if click_sound: click_sound.play()
            elif btn3_rect.collidepoint(mouse_pos):
                print("Jumping to the Food Donation Page...")
                if click_sound: click_sound.play()
            elif dash_rect.collidepoint(mouse_pos):
                print("Jumping to the Dashboard Page...")
                # No longer need manual refresh here, it's automatic now
                
            # --- BOTTOM NAV CLICKS ---
            nav_height = 70
            nav_y = HEIGHT - nav_height
            # Define rects for each icon area
            # We can approximate the touch target as a box around the icon
            # Width per icon is WIDTH // 4
            section_w = WIDTH // 4
            
            for i in range(4):
                # Rect for the i-th section
                nav_rect = pygame.Rect(i * section_w, nav_y, section_w, nav_height)
                if nav_rect.collidepoint(mouse_pos):
                    # Play appropriate sound
                    if i == 2: # Notification Icon
                         if noti_sound: noti_sound.play()
                    else:
                         if click2_sound: click2_sound.play()
                         
                    if i == 0:
                        print("Jumping to the Home Page...")
                    elif i == 1:
                        print("Jumping to the Map Page...")
                    elif i == 2:
                        print("Jumping to the Notification Page...")
                    elif i == 3:
                        print("Jumping to the Profile Page...")

    # DRAWING
    screen.fill(WHITE)
    
    # --- HEADER ---
    # Top bar background (Light Purple)
    pygame.draw.rect(screen, (220, 200, 255), (0, 0, WIDTH, 100))
    
    # Logo Area (Top Left)
    logo_x, logo_y = 20, 40
    if logo_img:
        screen.blit(logo_img, (logo_x, logo_y))
    else:
        # Fallback Logo
        logo_rect = pygame.Rect(logo_x, logo_y, 140, 40)
        pygame.draw.rect(screen, WHITE, logo_rect) 
        logo_text = font_small.render("FoodRescue", True, (50, 150, 50))
        screen.blit(logo_text, (logo_rect.x + 40, logo_rect.y + 10))
        # Icon placeholder
        pygame.draw.circle(screen, (50, 150, 50), (logo_rect.x + 20, logo_rect.centery), 15)
    
    # Welcome User Button (Top Right)
    welcome_rect = pygame.Rect(WIDTH - 160, 45, 140, 35)
    draw_rounded_rect(screen, WHITE, welcome_rect, 18)
    welcome_text = font_small.render("Welcome User", True, (100, 50, 150))
    screen.blit(welcome_text, (
        welcome_rect.centerx - welcome_text.get_width() // 2,
        welcome_rect.centery - welcome_text.get_height() // 2
    ))
    
    # --- SCROLLABLE CONTENT AREA (Simulated) ---
    # We'll just draw it below the header
    
    # Section Title: Functionalities
    func_title = font_header.render("Functionalities", True, BLACK)
    screen.blit(func_title, (20, CONTENT_START_Y))
    
    # Card 1: Discounted Food
    draw_card(screen, 20, CONTENT_START_Y + 30, WIDTH - 40, CARD_H, CARD_GREEN, 
              "Discounted Food", "Buy Now", (200, 100, 100), "discount.png")
              
    # Card 2: Mystery Food Hub
    draw_card(screen, 20, CONTENT_START_Y + 30 + CARD_H + CARD_SPACING, WIDTH - 40, CARD_H, CARD_PURPLE, 
              "Mystery Food Hub", "Buy Now", (200, 200, 100), "mystery.png")
              
    # Card 3: Food Donation Zone
    draw_card(screen, 20, CONTENT_START_Y + 30 + 2*(CARD_H + CARD_SPACING), WIDTH - 40, CARD_H, CARD_ORANGE, 
              "Food Donation Zone", "Donate Now", (100, 100, 200), "donate.png")
              
    # Section Title: Dashboard
    # Move it slightly higher to give more space at the bottom
    dash_y = CONTENT_START_Y + 30 + 3*(CARD_H + CARD_SPACING) - 10 # Reduced spacing
    dash_title = font_header.render("Dashboard", True, BLACK)
    screen.blit(dash_title, (20, dash_y))
    
    # Stats
    stat_y = dash_y + 80 # Pushed further from the title (was 45)
    stat_radius = 40
    spacing = (WIDTH - 40) // 3
    
    # Stat 1
    draw_circular_stat(screen, 20 + spacing//2, stat_y, stat_radius, STAT_RED, stat_food_saved, "kg", "Food Saved")
    # Stat 2
    draw_circular_stat(screen, 20 + spacing + spacing//2, stat_y, stat_radius, STAT_BLUE, stat_carbon, "kg", "Carbon Impact")
    # Stat 3
    draw_circular_stat(screen, 20 + 2*spacing + spacing//2, stat_y, stat_radius, STAT_GREEN, "RM" + stat_money, "", "Money Saved")
    
    # --- BOTTOM NAVIGATION ---
    nav_height = 70
    nav_y = HEIGHT - nav_height
    pygame.draw.rect(screen, WHITE, (0, nav_y, WIDTH, nav_height))
    # Shadow/Line
    pygame.draw.line(screen, (230, 230, 230), (0, nav_y), (WIDTH, nav_y), 1)
    
    # Nav Icons
    labels = ["Home", "Map", "Bell", "User"]

    for i, label in enumerate(labels):
        cx = (WIDTH // 4) * i + (WIDTH // 8)
        cy = nav_y + nav_height // 2
        
        color = BLACK
        if i == 0: # Home selected
            color = (100, 50, 150)
            # Draw pill background for selected
            # Increased width to 90 (was 70) to fit text
            pill_rect = pygame.Rect(cx - 45, cy - 15, 90, 30)
            draw_rounded_rect(screen, (240, 230, 255), pill_rect, 15)
        
        # Draw Icon
        icon_x = cx - 12
        if i == 0:
            icon_x = cx - 30 # Move icon left if selected
            
        if icon_images[i]:
            screen.blit(icon_images[i], (icon_x, cy - 12))
        else:
            # Fallback Icon (Circle)
            pygame.draw.circle(screen, color, (cx, cy - 5), 8, 1)

        # Text
        if i == 0:
            lbl = font_tiny.render(label, True, color)
            screen.blit(lbl, (cx + 0, cy - 8)) # Adjusted text position to be inside pill
        else:
            pass

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()
