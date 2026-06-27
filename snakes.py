import pygame
import os
import random
pygame.init()

# initialising music 
pygame.mixer.init()

# defining colors
white=(255, 255, 255)
red=(255, 0, 0)
black=(0, 0, 0)
green=(120, 225, 120)
lightpink=(233, 195, 229)
blue=(60, 60, 180)

# creating window and specifying title
screen_width=900
screen_height=600
gameWindow=pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption('SnakesByParth')
pygame.display.update()

# clock initialisation
clock=pygame.time.Clock()

# providing score on the window
font=pygame.font.SysFont('Comic Sans MS', 40) # by giving none it takes the default font style
def screen_text(text, color, x, y):
    screen_text=font.render(text, True, color) # the second arg is antialias which is set to true. It helps in putting a high resol thing into low resol
    gameWindow.blit(screen_text, [x, y])

# plotting snake
def plot_snake(gameWindow, color, snk_list, snake_size):
    for x, y in snk_list:
        pygame.draw.rect(gameWindow, color, [x, y, snake_size, snake_size])

def welcome():
    pygame.mixer.music.load('C:\\Users\\chira\\OneDrive\\Desktop\\My Python Projects\\PYGAME\\back.mp3')
    pygame.mixer.music.play()
    exit_game=False
    while not exit_game:
        gameWindow.fill(lightpink)
        screen_text("WELCOME TO SNAKES", black, 210, 200)
        screen_text("press spacebar to play", black, 230, 250)
        for event in pygame.event.get():
            if event.type==pygame.QUIT:
                exit_game=True
            if event.type==pygame.KEYDOWN:
                if event.key==pygame.K_SPACE:
                    gameloop()
        pygame.display.update()
        clock.tick(30)
def gameloop():
    
    pygame.mixer.music.fadeout(2000)
    # game specific variables
    exit_game=False
    game_over=False
    snake_x=screen_width/2
    snake_y=screen_height/2
    velocity_x=0
    velocity_y=0
    init_velocity=5
    score=0
    snake_size=10
    food_x=random.randint(0, 850)
    food_y=random.randint(300, 550)
    fps=30
    snk_list=[]
    snk_length=1

    # check if hiscore.txt exists if not create one
    current_dir = os.path.dirname(os.path.abspath(__file__))
    file_path = os.path.join(current_dir, "hiscore.txt")
    if(not os.path.exists(file_path)):
        with open(file_path, 'w') as f:
            f.write('0')
    
    with open(file_path, 'r') as f:
            hiscore=f.read()    

    # creating a game loop
    while not exit_game:
        gameWindow.fill(green)
        if game_over:
            
            with open(file_path, "w") as f:
                f.write(str(hiscore)) 
            screen_text('GAME OVER!', black, 300, 190)
            screen_text('Press Enter To Play Again', black, 200, 250)
            screen_text('Press Spacebar To Return', black, 195, 310)

            for event in pygame.event.get():
                if event.type==pygame.QUIT:
                    exit_game=True
                elif event.type==pygame.KEYDOWN:
                    if event.key==pygame.K_SPACE:
                        welcome()
                    if event.key==pygame.K_RETURN:
                        gameloop()
        else:
            
            for event in pygame.event.get():
                if event.type==pygame.QUIT:
                    exit_game=True
                elif event.type==pygame.KEYDOWN:
                    if event.key==pygame.K_RIGHT:
                        velocity_x=init_velocity
                        velocity_y=0
                    elif event.key==pygame.K_LEFT:
                        velocity_x=-init_velocity
                        velocity_y=0
                    elif event.key==pygame.K_DOWN:
                        velocity_y=init_velocity
                        velocity_x=0
                    elif event.key==pygame.K_UP:
                        velocity_y=-init_velocity
                        velocity_x=0
                    elif event.key==pygame.K_q:
                        score+=10
                
            snake_x+=velocity_x
            snake_y+=velocity_y
        
            if abs(snake_x-food_x)<10 and abs(snake_y-food_y)<4:
                score+=10
                pygame.mixer.music.load('C:\\Users\\chira\\OneDrive\\Desktop\\My Python Projects\\PYGAME\\eat.mp3')
                pygame.mixer.music.play()
                food_x=random.randint(0, screen_width)
                food_y=random.randint(0, screen_height)
                snk_length+=4

                if score>int(hiscore):
                    hiscore=score
                    
            screen_text(f'Score:- {score}   High Score:- {str(hiscore)}', black, 5, 5)
            pygame.draw.rect(gameWindow, red, (food_x, food_y, snake_size, snake_size))

            head=[]
            head.append(snake_x)
            head.append(snake_y)
            snk_list.append(head)
        
            if len(snk_list)>snk_length:
                del snk_list[0]
            if head in snk_list[:-1]:
                game_over=True
                pygame.mixer.music.load('C:\\Users\\chira\\OneDrive\\Desktop\\MY PYTHON PROJECTS\\PYGAME\\gameover.mp3')
                pygame.mixer.music.play()

            if snake_x<0 or snake_y<0 or snake_y>screen_height or snake_x>screen_width:
                game_over=True
                pygame.mixer.music.load('C:\\Users\\chira\\OneDrive\\Desktop\\My Python Projects\\PYGAME\\gameover.mp3')
                pygame.mixer.music.play()

        plot_snake(gameWindow, blue, snk_list, snake_size)
        pygame.display.update()
        clock.tick(fps)

    pygame.quit()
    quit()
welcome()

