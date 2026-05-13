# Импортирование нужных библиотек
import pygame as pg
import pygame_menu
from random import randrange

# Настройка окна, дефолтный цвет змеи, также скорость
WINDOW = 1000
snake_color = (0, 255, 0)
time, time_step = 0, 110 

# Функции для меню
# Выбор цвета змеи
# Выбор фона
# Выбор сложности игры (скорости)
# Функция для отключения меню
def set_color(selected_item, value):
    global snake_color
    snake_color = value

def set_background(selected_item, value):
    global bg
    bg = value

def set_difficulty(selected_item, value):
    global time_step
    difficulties = {1: 150, 2: 110, 3: 60}
    time_step = difficulties[value]

def start_the_game():
    menu.disable()

# Функция для окна проигрыша
def show_game_over(screen, score, best_score):
    overlay = pg.Surface((WINDOW, WINDOW), pg.SRCALPHA)
    overlay.fill((0, 0, 0, 150))
    screen.blit(overlay, (0, 0))
    
    text1 = font.render('ВЫ ПРОИГРАЛИ', True, (255, 50, 50))
    text2 = font.render(f'Счёт: {score}', True, 'white')
    text3 = font.render(f'Рекорд: {best_score}', True, 'blue')
    text4 = font.render('Нажмите R чтобы заново начать, ESC - в меню', True, 'white')
    
    screen.blit(text1, text1.get_rect(center=(WINDOW//2, WINDOW // 2 - 80)))
    screen.blit(text2, text2.get_rect(center=(WINDOW//2, WINDOW // 2 - 20)))
    screen.blit(text3, text3.get_rect(center=(WINDOW//2, WINDOW // 2 + 40)))
    screen.blit(text4, text4.get_rect(center=(WINDOW//2, WINDOW // 2 + 100)))
            
    pg.display.flip()
    
    waiting = True
    while waiting:
        for event in pg.event.get():
            if event.type == pg.QUIT:
                exit()
            if event.type == pg.KEYDOWN:
                if event.key == pg.K_r:
                    waiting = False
                    return 'restart'
                if event.key == pg.K_ESCAPE:
                    waiting = False
                    return 'menu'
                
# Инициализация pygame
# pygame.mixer для звука  
pg.init()
pg.mixer.init()

# Оконо, счет и рекорд
screen = pg.display.set_mode([WINDOW] * 2)
score = 0
best_score = 0

# Файл для чтения рекорда
try:
    with open('record.txt', 'r') as f:
        best_score = int(f.read())
except:
    best_score = 0

# Звуки
eat_sound = pg.mixer.Sound('sounds/eat.wav')
lose_sound = pg.mixer.Sound('sounds/lose.wav')

# Шрифт
font = pg.font.SysFont('Arial', 36)
clock = pg.time.Clock()

# Фоны
backgrounds = {
    'Трава': pg.transform.scale(pg.image.load('images/grass.png'), (WINDOW, WINDOW)),
    'Космос': pg.transform.scale(pg.image.load('images/galaxy.png'), (WINDOW, WINDOW)),
    'Хэллоуин': pg.transform.scale(pg.image.load('images/horror.png'), (WINDOW, WINDOW)),
    'Снег': pg.transform.scale(pg.image.load('images/snow.png'), (WINDOW, WINDOW))
}

# Дефолт фон
bg = backgrounds['Трава']

# Окно меню
menu = pygame_menu.Menu('Настройки', 400, 300, theme=pygame_menu.themes.THEME_GREEN)
menu.add.selector('Цвет змеи: ', [('Зеленый', (0, 255, 0)), ('Синий', (0, 0, 255)), ('Красный', (255, 0, 0))], onchange=set_color)
menu.add.selector('Карта:', [('Трава', backgrounds['Трава']), ('Космос', backgrounds['Космос']), ('Хэллоуин', backgrounds['Хэллоуин']), ('Снег', backgrounds['Снег'])], onchange=set_background)
menu.add.selector('Сложность:', [('Легкий', 1), ('Средний', 2), ('Сложный', 3)], onchange=set_difficulty)
menu.add.button('Играть', start_the_game)
menu.add.button('Выйти', pygame_menu.events.EXIT)

# Ширина одной клетки
TILE_SIZE = 50
# Позиции яблок
RANGE = (TILE_SIZE // 2, WINDOW - TILE_SIZE // 2, TILE_SIZE) 
# Функция для получения рандомного места в карте
get_random_position = lambda: [randrange(*RANGE), randrange(*RANGE)]

# Змея
snake = pg.rect.Rect([0, 0, TILE_SIZE - 2, TILE_SIZE - 2])
snake.center = get_random_position()
length = 1
segments = [snake.copy()]
snake_dir = (0, 0)

# Яболоко
food = snake.copy()
food.center = get_random_position()

# Проверка что змея не двигается в противоположную сторону на одной линии
dirs = {pg.K_w: 1, pg.K_s: 1, pg.K_a: 1, pg.K_d: 1}

# Процесс игры
running = True
while running == True:
    
    events = pg.event.get()
    for event in events:
        if event.type == pg.QUIT:
            exit()
    if menu.is_enabled():
        screen.fill('black')
        menu.update(events)
        if menu.is_enabled():
            menu.draw(screen)
    else:
        # Управление змеи
        for event in events:
            if event.type == pg.KEYDOWN:
                if event.key == pg.K_w and dirs[pg.K_w]:
                    snake_dir = (0, -TILE_SIZE)
                    dirs = {pg.K_w: 1, pg.K_s: 0, pg.K_a: 1, pg.K_d: 1}
                if event.key == pg.K_s and dirs[pg.K_s]:
                    snake_dir = (0, TILE_SIZE)
                    dirs = {pg.K_w: 0, pg.K_s: 1, pg.K_a: 1, pg.K_d: 1}
                if event.key == pg.K_a and dirs[pg.K_a]:
                    snake_dir = (-TILE_SIZE, 0)
                    dirs = {pg.K_w: 1, pg.K_s: 1, pg.K_a: 1, pg.K_d: 0}
                if event.key == pg.K_d and dirs[pg.K_d]:
                    snake_dir = (TILE_SIZE, 0)
                    dirs = {pg.K_w: 1, pg.K_s: 1, pg.K_a: 0, pg.K_d: 1}
                
        # Фон
        screen.blit(bg, (0, 0))
    
        # Проверка смерти и сброс игрового процесса
        self_eating = pg.Rect.collidelist(snake, segments[:-1]) != -1
        if snake.left < 0 or snake.right > WINDOW or snake.top < 0 or snake.bottom > WINDOW or self_eating:
            lose_sound.play()
            if score > best_score:
                best_score = score
                with open('record.txt', 'w') as f:
                    f.write(str(best_score))
            result = show_game_over(screen, score, best_score)
            if result == 'menu':
                menu.enable()
            elif result == 'restart':
                pass
            score = 0
            snake.center, food.center = get_random_position(), get_random_position()
            segments = [snake.copy()]
            length, snake_dir = 1, (0, 0)
            dirs = {pg.K_w: 1, pg.K_s: 1, pg.K_a: 1, pg.K_d: 1}

            
        # Осмотр еды и рисовка еды
        if snake.center == food.center:
            eat_sound.play()
            food.center = get_random_position()
            length += 1
            score += 50
        
        cx, cy = food.centerx, food.centery
        r = TILE_SIZE // 2 - 2 # 23
        pg.draw.circle(screen, (180, 0, 0), (cx, cy), r) # Яблоко
        pg.draw.circle(screen, (220, 50, 50), (cx - 6, cy - 6), r // 3) # Блеск
        pg.draw.line(screen, (101, 67, 33), (cx, cy - r), (cx + 4, cy - r - 8),  3) # Хвосттк 
        pg.draw.ellipse(screen, (0, 180, 0), (cx + 2, cy - r - 10, 10, 6)) # Листик
        
        # Глаза змеи
        for segment in segments:
            pg.draw.rect(screen, 'black', segment.inflate(2, 2))
            pg.draw.rect(screen, snake_color, segment)
            
        head = segments[-1]
        eye_radius = 12
        offset = 10
        
        if snake_dir == (TILE_SIZE, 0):
            eye1 = (head.right - 8, head.top + 8)
            eye2 = (head.right - 8, head.bottom - 8)
        elif snake_dir == (-TILE_SIZE, 0):
            eye1 = (head.left + 8, head.top + 8)
            eye2 = (head.left + 8, head.bottom - 8)
        elif snake_dir == (0, -TILE_SIZE):
            eye1 = (head.left + 8, head.top + 8)
            eye2 = (head.right - 8, head.top + 8)
        elif snake_dir == (0, TILE_SIZE):
            eye1 = (head.left + 8, head.bottom - 8)
            eye2 = (head.right - 8, head.bottom - 8)
        else: 
            eye1 = (head.left + 8, head.top + 8)
            eye2 = (head.right - 8, head.top + 8)
        
        pg.draw.circle(screen, 'black', eye1, eye_radius)
        pg.draw.circle(screen, 'black', eye2, eye_radius)
        pg.draw.circle(screen, 'white', eye1, 5)
        pg.draw.circle(screen, 'white', eye2, 5)
        
        # Движение змеи
        time_now = pg.time.get_ticks()
        if time_now - time > time_step:
            time = time_now
            snake.move_ip(snake_dir)
            segments.append(snake.copy())
            segments = segments[-length:]
            
        score_text = font.render(f'Score: {score}', True, 'white')
        screen.blit(score_text, (10, 10))
    
    pg.display.flip()
    clock.tick(60)
  
# Выход из игры  
pg.quit()