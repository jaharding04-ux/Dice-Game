# CST119 Project - Drop Dead
#  Jordan Harding
# Code Edited and Shared on Replit - https://replit.com
# Dice game: https://dice-play.com/Games/DropDead.htm
# Used 3D Dice images from ChatGPT Generation - https://chat.openai.com/
# Modified Dice Images using Flickr and Photoshop - https://www.flickr.com/
# Backgrounds from NASA - https://science.nasa.gov/
# Fonts from dafont - https://www.dafont.com/

import pygame, sys, random, os

# Initialize pygame
pygame.init()
game_folder = os.path.dirname(__file__)
img_folder = os.path.join(game_folder, 'images')

# Constants
SCREEN_WIDTH, SCREEN_HEIGHT       = 1000, 600
WHITE, BLACK                      = (255,255,255), (0,0,0)
BUTTON_COLOR                      = (200,200,200)
BUTTON_HOVER                      = (170,170,170)
ALLOWED_DROP                      = (2,5)
MIN_PLAYERS, MAX_PLAYERS          = 2, 8
DICE_SIZE                         = 170
FPS                               = 60

# Standard button sizes
BTN_W, BTN_H                      = 240, 70
SMALL_BTN_W, SMALL_BTN_H          = 60, 60
FINAL_BTN_W, FINAL_BTN_H          = 180, 60

# Fonts
title_font   = pygame.font.SysFont("Arial", 48, bold=True)
instr_font   = pygame.font.SysFont("Arial", 36, bold=True)
button_font  = pygame.font.SysFont("Arial", 32)
popup_font   = pygame.font.SysFont("Arial", 40, bold=True)

# Create a simple green background for playing & selection screens
play_bg = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
play_bg.fill((50, 120, 50))

# Screen setup
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Drop Dead Dice Game")
clock = pygame.time.Clock()

# Load splash & win backgrounds
splash_bg = pygame.image.load(os.path.join(img_folder, 'start_back.jpg'))
splash_bg = pygame.transform.scale(splash_bg, (SCREEN_WIDTH, SCREEN_HEIGHT))
win_bg    = pygame.image.load(os.path.join(img_folder, 'win_screen.png'))
win_bg    = pygame.transform.scale(win_bg, (SCREEN_WIDTH, SCREEN_HEIGHT))

def draw_button(rect, text, active, text_color=BLACK):
    color = BUTTON_HOVER if active else BUTTON_COLOR
    pygame.draw.rect(screen, color, rect, border_radius=8)
    surf = button_font.render(text, True, text_color)
    screen.blit(surf, surf.get_rect(center=rect.center))

class Die:
    def __init__(self, x, y):
        self.value = random.randint(1,6)
        self.x, self.y = x, y
    def roll(self):
        self.value = random.randint(1,6)
    def draw(self):
        img = pygame.image.load(os.path.join(img_folder, f"dice_{self.value}.png"))
        img = pygame.transform.scale(img, (DICE_SIZE, DICE_SIZE))
        screen.blit(img, (self.x, self.y))

def create_dice(count):
    spacing = DICE_SIZE + 30
    start_x = (SCREEN_WIDTH - (spacing*(count-1) + DICE_SIZE))//2
    return [Die(start_x + i*spacing, 200) for i in range(count)]

def splash_screen():
    click_rect   = pygame.Rect((SCREEN_WIDTH//2 - BTN_W//2, SCREEN_HEIGHT//2 + 160), (BTN_W, BTN_H))
    instructions = [
        "Players take turns rolling up to five dice",
        "On each roll, any 2’s or 5’s are “dead” — set them aside",
        "If no 2 or 5 appears, add the sum of all dice to your score",
        "Keep rolling until all dice are dead",
        "Highest total wins once everyone’s dice are gone"
    ]
    # render surfaces
    instr_surfs = [instr_font.render(line, True, WHITE) for line in instructions]
    title_surf  = title_font.render("DROP DEAD", True, WHITE)

    # calculate box
    padding = 20
    widths  = [s.get_width() for s in instr_surfs] + [title_surf.get_width()]
    box_w   = max(widths) + padding*2
    box_h   = title_surf.get_height() + len(instr_surfs)*(instr_font.get_height()+10) + padding*2

    overlay = pygame.Surface((box_w, box_h), pygame.SRCALPHA)
    pygame.draw.rect(overlay, (0, 0, 0, 180), overlay.get_rect(), border_radius=16)

    while True:
        screen.blit(splash_bg, (0,0))
        # draw overlay box
        bx = SCREEN_WIDTH//2 - box_w//2
        by = 60
        screen.blit(overlay, (bx, by))
        # draw title and instructions inside box
        screen.blit(title_surf, (SCREEN_WIDTH//2 - title_surf.get_width()//2, by + padding))
        for i, surf in enumerate(instr_surfs):
            x = SCREEN_WIDTH//2 - surf.get_width()//2
            y = by + padding + title_surf.get_height() + 10 + i*(instr_font.get_height()+10)
            screen.blit(surf, (x, y))

        mx, my = pygame.mouse.get_pos()
        active = click_rect.collidepoint(mx, my)
        draw_button(click_rect, "START", active, text_color=WHITE)

        for e in pygame.event.get():
            if e.type==pygame.QUIT:
                pygame.quit(); sys.exit()
            if e.type==pygame.MOUSEBUTTONDOWN and active:
                return

        pygame.display.flip()
        clock.tick(FPS)

def select_player_count():
    count = MIN_PLAYERS
    dec   = pygame.Rect((SCREEN_WIDTH//2 - SMALL_BTN_W - 20, SCREEN_HEIGHT//2), (SMALL_BTN_W, SMALL_BTN_H))
    inc   = pygame.Rect((SCREEN_WIDTH//2 + 20, SCREEN_HEIGHT//2), (SMALL_BTN_W, SMALL_BTN_H))
    conf  = pygame.Rect((SCREEN_WIDTH//2 - BTN_W//2, SCREEN_HEIGHT//2 + 100), (BTN_W, BTN_H))
    while True:
        screen.blit(play_bg, (0,0))
        prompt = button_font.render("Select Number of Players", True, WHITE)
        screen.blit(prompt, (SCREEN_WIDTH//2 - prompt.get_width()//2, SCREEN_HEIGHT//2 - 100))
        mx, my = pygame.mouse.get_pos()
        draw_button(dec, "-", dec.collidepoint(mx,my), text_color=WHITE)
        n_surf = instr_font.render(str(count), True, WHITE)
        screen.blit(n_surf, (SCREEN_WIDTH//2 - n_surf.get_width()//2, SCREEN_HEIGHT//2 + 5))
        draw_button(inc, "+", inc.collidepoint(mx,my), text_color=WHITE)
        active = conf.collidepoint(mx,my)
        draw_button(conf, "CONFIRM", active, text_color=WHITE)

        for e in pygame.event.get():
            if e.type==pygame.QUIT:
                pygame.quit(); sys.exit()
            if e.type==pygame.MOUSEBUTTONDOWN:
                if dec.collidepoint(mx,my) and count>MIN_PLAYERS: count -=1
                if inc.collidepoint(mx,my) and count<MAX_PLAYERS: count +=1
                if conf.collidepoint(mx,my): return count

        pygame.display.flip()
        clock.tick(FPS)

def show_turn_animation(message, final=False):
    use_bg    = not final
    text_col  = WHITE if use_bg else BLACK
    text_surf = title_font.render(message, True, text_col)
    overlay   = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
    overlay.fill(WHITE if final else (50,120,50))
    for alpha in range(255, -1, -15):
        overlay.set_alpha(alpha)
        if use_bg:
            screen.blit(play_bg, (0,0))
        screen.blit(overlay, (0,0))
        screen.blit(text_surf, (SCREEN_WIDTH//2 - text_surf.get_width()//2,
                                SCREEN_HEIGHT//2 - text_surf.get_height()//2))
        pygame.display.flip()
        clock.tick(FPS)
    pygame.time.delay(500)

def animate_score_popup(player, gain):
    text = popup_font.render(f"+{gain}", True, WHITE)
    x, y = 200, 60
    for i in range(FPS):
        screen.blit(play_bg, (0,0))
        for die in player['dice']: die.draw()
        score = button_font.render(f"{player['name']} Score: {player['score']}", True, WHITE)
        screen.blit(score, (20,20))
        offset = i * 0.5
        alpha  = max(255 - i*4, 0)
        popup  = text.copy(); popup.set_alpha(alpha)
        screen.blit(popup, (x, y - offset))
        pygame.display.flip()
        clock.tick(FPS)

def animate_dice_removal(old, new, player):
    removed = [d for d in old if d not in new]
    for i in range(FPS):
        screen.blit(play_bg, (0,0))
        score = button_font.render(f"{player['name']} Score: {player['score']}", True, WHITE)
        screen.blit(score, (20,20))
        for d in new: d.draw()
        for d in removed:
            img = pygame.image.load(os.path.join(img_folder, f"dice_{d.value}.png"))
            img = pygame.transform.scale(img, (DICE_SIZE, DICE_SIZE))
            img.set_alpha(max(255 - i*3, 0))
            screen.blit(img, (d.x, d.y))
        pygame.display.flip()
        clock.tick(FPS)
    pygame.time.delay(300)

def final_screen(message):
    exit_btn  = pygame.Rect((SCREEN_WIDTH//2 - FINAL_BTN_W - 10, SCREEN_HEIGHT//2 + 100),
                           (FINAL_BTN_W, FINAL_BTN_H))
    again_btn = pygame.Rect((SCREEN_WIDTH//2 + 10, SCREEN_HEIGHT//2 + 100),
                           (FINAL_BTN_W, FINAL_BTN_H))
    text_surf = title_font.render(message, True, BLACK)

    # box behind text
    padding = 20
    box_w   = text_surf.get_width() + padding*2
    box_h   = text_surf.get_height() + padding*2
    overlay = pygame.Surface((box_w, box_h), pygame.SRCALPHA)
    pygame.draw.rect(overlay, (255,255,255,200), overlay.get_rect(), border_radius=16)

    while True:
        screen.blit(win_bg, (0,0))
        bx = SCREEN_WIDTH//2 - box_w//2
        by = SCREEN_HEIGHT//2 - box_h//2 - 30
        screen.blit(overlay, (bx, by))
        screen.blit(text_surf, (SCREEN_WIDTH//2 - text_surf.get_width()//2,
                                SCREEN_HEIGHT//2 - text_surf.get_height()//2 - 30))

        mx, my = pygame.mouse.get_pos()
        draw_button(again_btn, "PLAY AGAIN", again_btn.collidepoint(mx,my), text_color=BLACK)
        draw_button(exit_btn,  "EXIT",       exit_btn.collidepoint(mx,my),    text_color=BLACK)

        for e in pygame.event.get():
            if e.type==pygame.QUIT:
                pygame.quit(); sys.exit()
            if e.type==pygame.MOUSEBUTTONDOWN:
                if exit_btn.collidepoint(mx,my):
                    pygame.quit(); sys.exit()
                if again_btn.collidepoint(mx,my):
                    return

        pygame.display.flip()
        clock.tick(FPS)

def main():
    splash_screen()
    while True:
        num     = select_player_count()
        players = [{'name': f"Player {i+1}", 'dice': create_dice(5), 'score': 0}
                   for i in range(num)]

        show_turn_animation(f"{players[0]['name']}'s TURN")
        roll_btn = pygame.Rect((SCREEN_WIDTH//2 - BTN_W//2, 500), (BTN_W, BTN_H))
        current  = 0

        while any(p['dice'] for p in players):
            if not players[current]['dice']:
                show_turn_animation(f"{players[current]['name']} has no dice left")
                current = (current+1) % num
                continue

            mx, my = pygame.mouse.get_pos()
            screen.blit(play_bg, (0,0))
            for die in players[current]['dice']: die.draw()
            score = button_font.render(f"{players[current]['name']} Score: {players[current]['score']}",
                                       True, WHITE)
            screen.blit(score, (20,20))

            active = roll_btn.collidepoint(mx,my)
            draw_button(roll_btn, "ROLL DICE", active, text_color=WHITE)

            for e in pygame.event.get():
                if e.type==pygame.QUIT:
                    pygame.quit(); sys.exit()
                if e.type==pygame.MOUSEBUTTONDOWN and active:
                    state     = players[current]
                    old_dice  = list(state['dice'])
                    for d in old_dice: d.roll()
                    survivors = [d for d in old_dice if d.value not in ALLOWED_DROP]
                    gain      = sum(d.value for d in survivors) if len(survivors)==len(old_dice) else 0
                    state['score'] += gain
                    state['dice']  = survivors

                    if gain>0: animate_score_popup(state, gain)
                    animate_dice_removal(old_dice, survivors, state)

                    current = (current+1) % num
                    show_turn_animation(f"{players[current]['name']}'s TURN")

            pygame.display.flip()
            clock.tick(FPS)

        top     = max(p['score'] for p in players)
        all_tie = all(p['score']==top for p in players)
        if all_tie:
            msg = f"Tie! All players have {top} points"
        else:
            winners = [p['name'] for p in players if p['score']==top]
            msg     = f"{' and '.join(winners)} wins with {top} points"

        final_screen(msg)

if __name__ == "__main__":
    main()
