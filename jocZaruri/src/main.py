import pygame
import sys
import random

pygame.init()


WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Joc")


BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GRAY = (200, 200, 200)

font_large = pygame.font.Font(None, 72)  
font_small = pygame.font.Font(None, 36)  


score = 0
roll_count = 0  
game_state = "start" 
dice_values = [1, 1, 1, 1, 1]  


reguli = "Scopul este de a lansa 5 zaruri prin apasarea butonului ROLL și de a aduna scoruri pe baza valorilor obținute."
reguli2 = "Fiecare valoare si combinatie a zarurilor are un impact asupra scorului final."
reguli3 = "Mult noroc pentru ca ai doar 5 incercari!!!!!"
def draw_top_text(reguli, reguli2,reguli3):
    font_small = pygame.font.Font(None, 16) 
    top_text1 = font_small.render(reguli, True, WHITE)
    top_text2 = font_small.render(reguli2, True, WHITE)
    top_text3 = font_small.render(reguli3, True, WHITE)
    screen.blit(top_text1, (100, 10)) 
    screen.blit(top_text2, (200, 30))  
    screen.blit(top_text3, (300,50)) 



def draw_button(text, x, y, width, height):
    pygame.draw.rect(screen, GRAY, (x, y, width, height))
    button_text = font_small.render(text, True, BLACK)
    text_rect = button_text.get_rect(center=(x + width // 2, y + height // 2))
    screen.blit(button_text, text_rect)


def is_button_clicked(mouse_pos, x, y, width, height):
    return x <= mouse_pos[0] <= x + width and y <= mouse_pos[1] <= y + height


def save_score(score):
    try:
        with open("leaderboard.txt", "a") as file:
            file.write(f"{score}\n")
    except Exception as e:
        print(f"Eroare la salvarea scorului: {e}")


def draw_dice(dice_values, x_start, y, size):
    for i, value in enumerate(dice_values):
        x = x_start + i * (size + 20)  
        pygame.draw.rect(screen, WHITE, (x, y, size, size))
        if value == 1:
            pygame.draw.circle(screen, BLACK, (x + size // 2, y + size // 2), 5)  
        elif value == 2:
            pygame.draw.circle(screen, BLACK, (x + size // 4, y + size // 4), 5)  
            pygame.draw.circle(screen, BLACK, (x + 3 * size // 4, y + 3 * size // 4), 5)  
        elif value == 3:
            pygame.draw.circle(screen, BLACK, (x + size // 4, y + size // 4), 5)
            pygame.draw.circle(screen, BLACK, (x + size // 2, y + size // 2), 5) 
            pygame.draw.circle(screen, BLACK, (x + 3 * size // 4, y + 3 * size // 4), 5)
        elif value == 4:
            pygame.draw.circle(screen, BLACK, (x + size // 4, y + size // 4), 5)
            pygame.draw.circle(screen, BLACK, (x + 3 * size // 4, y + size // 4), 5)
            pygame.draw.circle(screen, BLACK, (x + size // 4, y + 3 * size // 4), 5)
            pygame.draw.circle(screen, BLACK, (x + 3 * size // 4, y + 3 * size // 4), 5)
        elif value == 5:
            pygame.draw.circle(screen, BLACK, (x + size // 4, y + size // 4), 5)
            pygame.draw.circle(screen, BLACK, (x + 3 * size // 4, y + size // 4), 5)
            pygame.draw.circle(screen, BLACK, (x + size // 2, y + size // 2), 5)  
            pygame.draw.circle(screen, BLACK, (x + size // 4, y + 3 * size // 4), 5)
            pygame.draw.circle(screen, BLACK, (x + 3 * size // 4, y + 3 * size // 4), 5)
        elif value == 6:
            pygame.draw.circle(screen, BLACK, (x + size // 4, y + size // 4), 5)
            pygame.draw.circle(screen, BLACK, (x + 3 * size // 4, y + size // 4), 5)
            pygame.draw.circle(screen, BLACK, (x + size // 4, y + size // 2), 5)
            pygame.draw.circle(screen, BLACK, (x + 3 * size // 4, y + size // 2), 5)
            pygame.draw.circle(screen, BLACK, (x + size // 4, y + 3 * size // 4), 5)
            pygame.draw.circle(screen, BLACK, (x + 3 * size // 4, y + 3 * size // 4), 5)
def load_scores():
    try:
        with open("leaderboard.txt", "r") as file:
            scores = [int(line.strip()) for line in file.readlines()]
            scores.sort(reverse=True)  
            return scores
    except FileNotFoundError:
        return []

running = True
while running:
    screen.fill(BLACK)
    mouse_pos = pygame.mouse.get_pos()
    mouse_clicked = False

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.MOUSEBUTTONDOWN:
            mouse_clicked = True

    draw_top_text(reguli,reguli2,reguli3)

    if game_state == "start":
        draw_button("Play", WIDTH // 2 - 100, HEIGHT // 2 - 50, 200, 100)
        
        if mouse_clicked and is_button_clicked(mouse_pos, WIDTH // 2 - 100, HEIGHT // 2 - 50, 200, 100):
            game_state = "game"

    elif game_state == "game":
        roll_text = font_large.render(f"Score: {score}", True, WHITE)
        roll_rect = roll_text.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 150))
        screen.blit(roll_text, roll_rect)

     
        draw_dice(dice_values, WIDTH // 2 - 200, HEIGHT // 2 - 50, 60)
        

        draw_button("Roll", WIDTH // 2 - 50, HEIGHT // 2 + 100, 100, 50)
        if mouse_clicked and is_button_clicked(mouse_pos, WIDTH // 2 - 50, HEIGHT // 2 + 100, 100, 50):
   
            dice_values = [random.randint(1, 6) for _ in range(5)]
            roll_count += 1  
            scoreCurent = pow(dice_values.count(1),2)+pow(dice_values.count(2),2)*2+pow(dice_values.count(3),2)*3+pow(dice_values.count(4),2)*4+pow(dice_values.count(5),2)*5+pow(dice_values.count(6),2)*6
            score += scoreCurent  
            print(scoreCurent)

     
        if roll_count == 5:
            save_score(score)  
            scorafisi = score
            game_state = "game_over"

    elif game_state == "game_over":
      
        roll_text = font_large.render(f"Score: {scorafisi}", True, WHITE)
        roll_rect = roll_text.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 150))
        screen.blit(roll_text, roll_rect)
        
        game_over_text = font_large.render("Joc terminat!", True, WHITE)
        text_rect = game_over_text.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 100))
        screen.blit(game_over_text, text_rect)

        leaderboard_text = font_small.render("Leaderboard:", True, WHITE)
        leaderboard_rect = leaderboard_text.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 30))
        screen.blit(leaderboard_text, leaderboard_rect)

        scores = load_scores()  


        for i, score in enumerate(scores[:5]):  
            score_text = font_small.render(f"{i+1}. {score}", True, WHITE)
            score_rect = score_text.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 0 + i * 30))
            screen.blit(score_text, score_rect)

      
        draw_button("Joacă din nou", WIDTH // 2 - 150, HEIGHT // 2 + 150, 300, 50) 
        if mouse_clicked and is_button_clicked(mouse_pos, WIDTH // 2 - 150, HEIGHT // 2 + 150, 300, 50):
            roll_count = 0  
            score = 0
            dice_values = [1, 1, 1, 1, 1]  
            game_state = "game"

        draw_button("Ieșire", WIDTH // 2 - 50, HEIGHT // 2 + 220, 100, 50) 
        if mouse_clicked and is_button_clicked(mouse_pos, WIDTH // 2 - 50, HEIGHT // 2 + 220, 100, 50):
            running = False

  
    pygame.display.flip()


pygame.quit()
sys.exit()
