from random import choice, randint

import pygame

# Константы для размеров поля и сетки:
SCREEN_WIDTH, SCREEN_HEIGHT = 640, 480
GRID_SIZE = 20
GRID_WIDTH = SCREEN_WIDTH // GRID_SIZE
GRID_HEIGHT = SCREEN_HEIGHT // GRID_SIZE
GRID_CENTER = (
    SCREEN_WIDTH // 2 // GRID_SIZE * GRID_SIZE,
    SCREEN_HEIGHT // 2 // GRID_SIZE * GRID_SIZE,
)
# Направления движения:
UP = (0, -1)
DOWN = (0, 1)
LEFT = (-1, 0)
RIGHT = (1, 0)

# Цвет фона - черный:
BOARD_BACKGROUND_COLOR = (0, 0, 0)

# Цвет границы ячейки
BORDER_COLOR = (93, 216, 228)

# Цвет яблока
APPLE_COLOR = (255, 0, 0)

# Цвет змейки
SNAKE_COLOR = (0, 255, 0)

# Скорость движения змейки:
SPEED = 20

# Настройка игрового окна:
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT), 0, 32)

# Заголовок окна игрового поля:
pygame.display.set_caption("Змейка")

# Настройка времени:
clock = pygame.time.Clock()


class GameObject:
    """Класс: GameObject - базовый класс для объектов игры (яблоко и змейка).
    Аргументы: position - позиция объекта на игровом поле,
    body_color - цвет объекта.
    """

    def __init__(self, position: tuple[int, int] = GRID_CENTER,
                 body_color: tuple[int, int, int] | None = None):
        self.position = position
        self.body_color = body_color

    def draw(self):
        """Метод для отрисовки объекта на игровом поле.
        (переопределяется в классах-наследниках Apple и Snake)
        """
        pass


class Apple(GameObject):
    """Класс: Apple - класс для яблока.
    Аргументы: position - позиция яблока на игровом поле,
    body_color - цвет яблока.
    """

    def __init__(self, position: tuple[int, int] | None = None,
                 body_color: tuple[int, int, int] = APPLE_COLOR):
        super().__init__(position, body_color)
        if position is None:
            self.randomize_position()

    def randomize_position(self) -> None:
        """Метод для случайного размещения яблока на игровом поле."""
        x = randint(0, GRID_WIDTH - 1) * GRID_SIZE
        y = randint(0, GRID_HEIGHT - 1) * GRID_SIZE
        self.position = (x, y)

    def draw(self) -> None:
        """Метод для отрисовки яблока на игровом поле."""
        rect = pygame.Rect(self.position, (GRID_SIZE, GRID_SIZE))
        pygame.draw.rect(screen, self.body_color, rect)
        pygame.draw.rect(screen, BORDER_COLOR, rect, 1)


class Snake(GameObject):
    """Класс: Snake - класс для змейки.
    Аргументы: length - длина змейки,
    positions - список позиций сегментов змейки на игровом поле,
    direction - текущее направление движения змейки,
    next_direction - следующее направление движения змейки,
    body_color - цвет змейки.
    """

    def __init__(
        self,
        length: int = 1,
        positions: tuple[int, int] = GRID_CENTER,
        direction: tuple[int, int] = RIGHT,
        next_direction: tuple[int, int] | None = None,
        body_color: tuple[int, int, int] = SNAKE_COLOR,
    ):
        super().__init__(positions, body_color)
        self.length = length
        self.positions = [positions]
        self.direction = direction
        self.next_direction = next_direction
        self.last = None

    def draw(self) -> None:
        """Метод для отрисовки змейки на игровом поле."""
        for position in self.positions[:-1]:
            rect = pygame.Rect(position, (GRID_SIZE, GRID_SIZE))
            pygame.draw.rect(screen, self.body_color, rect)
            pygame.draw.rect(screen, BORDER_COLOR, rect, 1)

        # Отрисовка головы змейки
        head_rect = pygame.Rect(self.positions[0], (GRID_SIZE, GRID_SIZE))
        pygame.draw.rect(screen, self.body_color, head_rect)
        pygame.draw.rect(screen, BORDER_COLOR, head_rect, 1)

        # Затирание последнего сегмента
        if self.last:
            last_rect = pygame.Rect(self.last, (GRID_SIZE, GRID_SIZE))
            pygame.draw.rect(screen, BOARD_BACKGROUND_COLOR, last_rect)

    def update_direction(self) -> None:
        """Метод для обновления направления движения змейки
        после нажатия на кнопку.
        """
        if self.next_direction:
            self.direction = self.next_direction
            self.next_direction = None

    def move(self) -> None:
        """Метод для перемещения змейки на игровом поле."""
        head = self.get_head_position
        new_head = (
            (head[0] + (self.direction[0] * GRID_SIZE)) % SCREEN_WIDTH,
            (head[1] + (self.direction[1] * GRID_SIZE)) % SCREEN_HEIGHT,
        )
        self.positions.insert(0, new_head)
        if len(self.positions) > self.length:
            self.last = self.positions.pop()
        else:
            self.last = None

    def reset(self) -> None:
        """Метод для сброса змейки в начальное состояние."""
        self.length = 1
        self.positions = [GRID_CENTER]
        self.direction = choice([UP, DOWN, LEFT, RIGHT])
        self.next_direction = None
        self.last = None

    @property
    def get_head_position(self) -> tuple[int, int]:
        """Метод для получения позиции головы змейки."""
        return self.positions[0]


def handle_keys(game_object: Snake) -> None:
    """Функция для обработки действий пользователя (нажатия на кнопки)."""
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            raise SystemExit
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP and game_object.direction != DOWN:
                game_object.next_direction = UP
            elif event.key == pygame.K_DOWN and game_object.direction != UP:
                game_object.next_direction = DOWN
            elif event.key == pygame.K_LEFT and game_object.direction != RIGHT:
                game_object.next_direction = LEFT
            elif event.key == pygame.K_RIGHT and game_object.direction != LEFT:
                game_object.next_direction = RIGHT


def main():
    """Основной цикл игры."""
    # Инициализация PyGame:
    pygame.init()
    snake = Snake()
    apple = Apple()
    while True:
        clock.tick(SPEED)
        handle_keys(snake)
        snake.update_direction()
        snake.move()
        if snake.get_head_position == apple.position:
            snake.length += 1
            apple.randomize_position()
        if snake.get_head_position in snake.positions[1:]:
            screen.fill(BOARD_BACKGROUND_COLOR)
            snake.reset()
            apple.randomize_position()
        snake.draw()
        apple.draw()
        pygame.display.update()


if __name__ == "__main__":
    main()
