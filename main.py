import pygame
import random
from src import Rock, Paper, Scissor, scissor

N_ELEMENTS = 30
FPS = 30
WIDTH, HEIGHT = 1920, 1080
ROCKS, SCISSORS, PAPERS = list(), list(), list()
ALREADY_USED_CORDS = list()
LAST_KILLS = list()
SCREEN = pygame.display.set_mode((WIDTH, HEIGHT))
CLOCK = pygame.time.Clock()

def main():
    pygame.init()
    CANVAS_READY = False
    
    # While game running
    while True:

        # If user wants to close the game
        if close_game():
            break

        SCREEN.fill("white")

        if not CANVAS_READY:
            CANVAS_READY = spawn_elements(N_ELEMENTS)

        scores = {
            " Rocks": len([item for item in ROCKS if item.get_status()]),
            " Papers": len([item for item in PAPERS if item.get_status()]),
            " Scissors": len([item for item in SCISSORS if item.get_status()])
        }

        draw_scoreboard(SCREEN, scores, 10)
        draw_killfee(SCREEN, LAST_KILLS[::-1], WIDTH)
        move_pieces()

        # SET FPS AND RENDER GAME
        render()
        CLOCK.tick(FPS)

def draw_killfee(surface, kills, width):
 
    font = pygame.font.SysFont(None, 30)  # font size 30
    
    WHITE = (255, 255, 255)
    GREY = (50, 50, 50)

    pygame.draw.rect(surface, GREY, (width - 300, HEIGHT - 200, 295, 195))
    
    x_offset = width - 290
    y_offset = 20

    for kill in kills:
        text_surface = font.render(kill, True, WHITE)
        surface.blit(text_surface, (x_offset, y_offset))
        y_offset += 30  # spacing between lines


           

def draw_scoreboard(surface, scores, width):

    font = pygame.font.SysFont(None, 30)  # font size 30
    
    WHITE = (255, 255, 255)
    GREY = (50, 50, 50)

    pygame.draw.rect(surface, GREY, (width, 5, 140, 80))
    
    x_offset = width 
    y_offset = 10

    for label, value in scores.items():
        text_surface = font.render(f"{label}: {value}", True, WHITE)
        surface.blit(text_surface, (x_offset, y_offset))
        y_offset += 25  # spacing between lines


def move_pieces():

    MOVE_SPEED = 10

    ALL_PLAYERS = ROCKS + PAPERS + SCISSORS 

    for element in ALL_PLAYERS:
        if element.get_status():
            move(element, MOVE_SPEED)
           


def move(element, speed):

    element_x, element_y = element.get_current_position()

    element_direction_x, element_direction_y = element.get_current_direction()

    kill_feed = element_collision(element_x, element_y, element)

    if kill_feed:

        victim, victim_position, killer = kill_feed

        if isinstance(victim, Paper) and isinstance(killer, Scissor):

            LAST_KILLS.append(f"Scissors killed Paper")

            victim_x_pos, victim_y_pos = PAPERS[victim_position].get_current_position()

            PAPERS[victim_position].set_status(False)

            SCISSORS.append( Scissor(victim_x_pos, victim_y_pos) )
            element = SCISSORS[-1]

            element.set_current_direction(*generate_direction())
            element_x, element_y = element.get_current_position()
            element_direction_x, element_direction_y = element.get_current_direction()

        elif isinstance(victim, Scissor) and isinstance(killer, Rock):

            LAST_KILLS.append(f"Rock killed Paper")

            victim_x_pos, victim_y_pos = SCISSORS[victim_position].get_current_position()

            SCISSORS[victim_position].set_status(False)

            ROCKS.append( Rock(victim_x_pos, victim_y_pos) )
            element = ROCKS[-1]

            element.set_current_direction(*generate_direction())
            element_x, element_y = element.get_current_position()
            element_direction_x, element_direction_y = element.get_current_direction()

        elif isinstance(victim, Rock) and isinstance(killer, Paper):

            LAST_KILLS.append(f"Paper killed Rock")

            victim_x_pos, victim_y_pos = ROCKS[victim_position].get_current_position()

            ROCKS[victim_position].set_status(False)

            PAPERS.append( Paper(victim_x_pos, victim_y_pos) )

            element = PAPERS[-1]

            element.set_current_direction(*generate_direction())
            element_x, element_y = element.get_current_position()
            element_direction_x, element_direction_y = element.get_current_direction()
        
        else:

            element.set_current_direction( *generate_direction() )
        


    element_new_x_pos, element_new_y_pos = generate_new_position( element_x, element_y, element_direction_x, element_direction_y, speed) 

    while wall_collision(element_new_x_pos, element_new_y_pos):
            
        element_direction_x, element_direction_y = generate_direction()

        element_new_x_pos, element_new_y_pos = generate_new_position( element_x, element_y, element_direction_x, element_direction_y, speed) 

    element.set_current_direction(element_direction_x, element_direction_y)
    element.set_current_position(element_new_x_pos, element_new_y_pos)
    element.spawn(SCREEN)

def element_collision(x, y, element):
    for target_list in [ROCKS, PAPERS, SCISSORS]:
        for target in target_list:
            if target.get_status() and target != element:
                if element.rect.colliderect(target.rect):
                    return target, target_list.index(target), element  # victim, killer
    return None

def wall_collision(new_x_pos, new_y_pos):
     return new_x_pos >= WIDTH or new_x_pos <= 0 or new_y_pos >= HEIGHT or new_y_pos <= 0

def generate_new_position(x_pos, y_pos, x_dir, y_dir, speed):

    new_x_pos = (x_pos + speed) if x_dir else (x_pos - speed)
    new_y_pos = (y_pos + speed) if y_dir else (y_pos - speed)

    return new_x_pos, new_y_pos

def spawn_elements(n_elements: int):

    HEIGHT_MID = int(HEIGHT /2)
    WIDTH_MID = int(WIDTH / 2)
    WIDTH_QUARTER = int(WIDTH / 4)

    # Elements limits
    rock_limit = HEIGHT_MID, WIDTH_MID # BELOW BOTH
    paper_limit = HEIGHT_MID, WIDTH_MID # BELOW [0], ABOVE [1]
    scissor_limit = HEIGHT_MID, (WIDTH_MID - WIDTH_QUARTER), (WIDTH_MID + WIDTH_QUARTER) # ABOVE [0], ABOVE [1], BELOW [2]

    # Spawn elements 

    for _ in range(n_elements):

        # Generate Rock
        # X_MIN, X_MAX, Y_MIN, Y_MAX
        ROCKS.append(Rock(*generate_cords(0, rock_limit[1], 0, rock_limit[0])))
        ROCKS[_].set_current_direction( *generate_direction() )
        ROCKS[_].spawn(SCREEN)

        # Generate paper
        PAPERS.append(Paper(*generate_cords(paper_limit[1], WIDTH, 0, paper_limit[0])))
        PAPERS[_].set_current_direction( *generate_direction() )
        PAPERS[_].spawn(SCREEN)
    
        # Generate scissor
        SCISSORS.append( Scissor(*generate_cords(scissor_limit[1], scissor_limit[2], scissor_limit[0], HEIGHT)))
        SCISSORS[_].set_current_direction( *generate_direction() )
        SCISSORS[_].spawn(SCREEN)

    return True

def generate_direction():

    # False (0) -> Negative (-)
    # True (1) -> Positive (+)
    
    x = random.choice([False, True])
    y = random.choice([False, True])

    return x, y

    
def generate_cords(x_min,x_max,y_min,y_max):

    spawing_margin = 100

    spawn_x = random.randint(x_min, x_max - spawing_margin)
    spawn_y = random.randint(y_min, y_max - spawing_margin)

    return spawn_x, spawn_y


def render():
    pygame.display.flip()


def close_game():
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
           return True 
    return False





























if __name__ == "__main__":
     main()
