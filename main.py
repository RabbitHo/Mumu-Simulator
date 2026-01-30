import pygame
pygame.init()


WIDTH = 1000
HEIGHT = 700
SCREEN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Mumu Simulator")

BACKGROUND_COLOR = (108, 213, 230)
BLACK = (0, 0, 0)
ORANGE = (245, 164, 66)
BUTTON_COLOR = (36, 20, 252)

idle_count = 0

FPS = 30
clock = pygame.time.Clock()

clicked = False

last_action_time = 0

idle_rect = pygame.Rect(0, 0, 0, 0)

player_balance = 0
balance_grow = 1
moneyCooldown = 0
clicksPerSecond = 0

shop_y = 0
firstButtonClicked = False
secondButtonClicked = False

sound = 0
click_sound = pygame.mixer.Sound("sounds/click_sound.mp3")
shop_sound = pygame.mixer.Sound("sounds/shop_sound.mp3")
wrong_sound = pygame.mixer.Sound("sounds/buzzer_sound.mp3")

running = True
def startGame():
    global current_time
    while running:
        current_time = pygame.time.get_ticks()
        clock.tick(FPS)
        SCREEN.fill(BACKGROUND_COLOR)
        findEvents()
        drawCharacter()
        drawBackground()
        drawShop()
        checkScroll()
        checkShop()

        if firstButtonClicked == True:
            drawTV()

        if secondButtonClicked == True:
            drawHat()

        if clicked == True:
            clickedAnimation()

        pygame.display.update()

def findEvents():
    global clicked, idle_rect, mouse_pos, firstButtonClicked, player_balance, balance_grow, secondButtonClicked
    events = pygame.event.get()
    for event in events:
        if event.type == pygame.QUIT:
            quitGame()

        mouse_pos = pygame.mouse.get_pos()
        if idle_rect.collidepoint(mouse_pos) and event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:
                clicked = True

        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:
                if firstButton.collidepoint(event.pos):
                    pygame.mouse.set_system_cursor(pygame.SYSTEM_CURSOR_ARROW)
                    if player_balance >= 25:
                        shop_sound.play()
                        firstButtonClicked = True
                        firstButton.center = (1000, 1000)  
                        player_balance -= 25
                        balance_grow += 1
                    
                    else:
                        wrong_sound.play()

                if secondButton.collidepoint(event.pos):
                    pygame.mouse.set_system_cursor(pygame.SYSTEM_CURSOR_ARROW)
                    if player_balance >= 50:
                        shop_sound.play()
                        secondButtonClicked = True
                        secondButton.center = (1000, 1000)
                        player_balance -= 50

                    else:
                        wrong_sound.play()
                    
        
def quitGame():
    pygame.quit()
    import sys
    sys.exit()

def drawTV():
    TV_image = pygame.image.load("TV.png").convert_alpha()
    TV_rect = TV_image.get_rect(topleft=(50, 500))

    SCREEN.blit(TV_image, TV_rect)

def drawHat():
    global moneyCooldown, player_balance, clicksPerSecond
    if moneyCooldown == 0:
        moneyCooldown = current_time

    if current_time - moneyCooldown >= 1000:
        player_balance += 1
        moneyCooldown = 0

    if clicksPerSecond == 0:
        clicksPerSecond += 1

    hat_imageUnsized = pygame.image.load("birthday_hat.png").convert_alpha()
    hat_image = pygame.transform.scale(hat_imageUnsized, (120, 120))
    hat_rect = hat_image.get_rect(topleft=(430, 0))

    SCREEN.blit(hat_image, hat_rect)

    clickPerSecondText = (f"Clicks Per Second: {clicksPerSecond}")
    clickPerSecondFont = pygame.font.SysFont("Comic Sans MS", 30)
    click_surf = clickPerSecondFont.render(clickPerSecondText, True, BLACK)
    click_rect = click_surf.get_rect(topleft=(5, 70))
    SCREEN.blit(click_surf, click_rect)

def drawShop():
    global shop_rect, shop_y, firstButton, firstButtonClicked, secondButton
    pygame.draw.rect(SCREEN, BLACK, (700, 0, 300, 700))
    shop_rect = pygame.Rect(700, 0, 300, 700)
    shop_font = pygame.font.SysFont("Comic Sans MS", 20)
    description_font = pygame.font.SysFont("Comic Sans MS", 30)
    second_desc_font = pygame.font.SysFont("Comic Sans MS", 17)
    buy_text = "BUY"
    buy_surface = description_font.render(buy_text, True, BLACK)

    #First shop item
    shop_text1 = "Screen Time           $25"
    description_text1 = "Get a TV"
    shop_surface1 = shop_font.render(shop_text1, True, BLACK)
    text_rect = shop_surface1.get_rect(topleft=(715, shop_y + 3))
    desc_surface1 = description_font.render(description_text1, True, BLACK)
    desc_rect = desc_surface1.get_rect(topleft=(715, shop_y + 30))
    buy_rect = buy_surface.get_rect(topleft=(890, shop_y + 30))

    if firstButtonClicked == False:
        pygame.draw.rect(SCREEN, ORANGE, (710, shop_y + 5, 280, 70))
        SCREEN.blit(shop_surface1, text_rect)
        SCREEN.blit(desc_surface1, desc_rect)

        #First shop button
        pygame.draw.rect(SCREEN, BUTTON_COLOR, (870, shop_y + 33, 100, 40))
        firstButton = pygame.Rect(870, shop_y + 33, 100, 40)
        SCREEN.blit(buy_surface, buy_rect)

    #Second shop item
    shop_text2 = "Birthday Time        $50"
    description_text2 = "It's your birthday!"
    shop_surface2 = shop_font.render(shop_text2 , True, BLACK)
    text_rect2 = shop_surface2.get_rect(topleft=(715, shop_y + 85))
    desc_surface2 = second_desc_font.render(description_text2, True, BLACK)
    desc_rect2 = desc_surface2.get_rect(topleft=(715, shop_y + 120))
    buy_rect2 = buy_surface.get_rect(topleft=(890, shop_y + 110))

    if secondButtonClicked == False:
        pygame.draw.rect(SCREEN, ORANGE, (710, shop_y + 90, 280, 70))
        SCREEN.blit(shop_surface2, text_rect2)
        SCREEN.blit(desc_surface2, desc_rect2)

        #Second shop button
        pygame.draw.rect(SCREEN, BUTTON_COLOR, (870, shop_y + 115, 100, 40))
        secondButton = pygame.Rect(870, shop_y + 108, 100, 40)
        SCREEN.blit(buy_surface, buy_rect2)

def checkShop():
    global firstButtonClicked, firstButton, mouse_pos, secondButton
    mouse_pos = pygame.mouse.get_pos()

    if firstButton.collidepoint(mouse_pos) or secondButton.collidepoint(mouse_pos):
        pygame.mouse.set_system_cursor(pygame.SYSTEM_CURSOR_HAND)
    if not (firstButton.collidepoint(mouse_pos) or secondButton.collidepoint(mouse_pos)):
        pygame.mouse.set_system_cursor(pygame.SYSTEM_CURSOR_ARROW)

def checkScroll():
    global shop_y
    if shop_rect.collidepoint(mouse_pos):
        events = pygame.event.get()
        for event in events:
            if event.type == pygame.MOUSEWHEEL:
                if event.y > 0 and shop_y != 0:
                    shop_y += 10
                
                elif event.y < 0:
                    shop_y -= 10

def drawBackground():
    global player_balance
    cash_imageUnsized = pygame.image.load("cash.png").convert_alpha()
    cash_image = pygame.transform.scale(cash_imageUnsized, (100, 53))
    cash_rect = cash_image.get_rect(topleft=(5, 5))

    SCREEN.blit(cash_image, cash_rect)

    cash_font = pygame.font.SysFont("Comic Sans MS", 30)
    cash_text = (f"{player_balance}")
    cash_surface = cash_font.render(cash_text, True, BLACK)
    cash_text_rect = cash_surface.get_rect(topleft=(120, 8))

    SCREEN.blit(cash_surface, cash_text_rect)

def drawCharacter():
    global idle_count, idle_rect, clicked
    if clicked == False:
        idle_image = pygame.image.load(f"idle/{idle_count}.png").convert_alpha()
        idle_rect = idle_image.get_rect(topleft=(400, 100))

        idle_count += 1

        if idle_count == 8:
            idle_count = 0

        SCREEN.blit(idle_image, idle_rect)

def clickedAnimation():
    global last_action_time, clicked, sound, player_balance
    if last_action_time == 0:
        last_action_time = current_time
    
    if sound == 0:
        click_sound.play()
        player_balance += balance_grow
        sound = 1
    clicked_image = pygame.image.load("clicked.png").convert_alpha()
    clicked_rect = clicked_image.get_rect(topleft=(350, 100))

    SCREEN.blit(clicked_image, clicked_rect)

    if current_time - last_action_time >= 500:
        clicked = False
        last_action_time = 0
        sound = 0

startGame()