import pygame
from settings import *
from pieces import new_pieces
from field import new_field, can_place, place, clear_lines, any_move


def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Block Blast")
    clock = pygame.time.Clock()
    font = pygame.font.Font(None, 40)
    big_font = pygame.font.Font(None, 70)

    field = new_field()
    pieces = new_pieces()
    selected = None     
    score = 0
    best = 0
    game_over = False

    running = True
    while running:
        mx, my = pygame.mouse.get_pos()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.KEYDOWN and event.key == pygame.K_r:
                field = new_field()
                pieces = new_pieces()
                selected = None
                score = 0
                game_over = False

            if event.type == pygame.MOUSEBUTTONDOWN and not game_over:
                
                clicked_piece = False
                for i in range(3):
                    if pieces[i] is not None:
                        if abs(mx - SLOTS_X[i]) < 60 and abs(my - SLOTS_Y) < 60:
                            selected = i
                            clicked_piece = True

                
                if not clicked_piece and selected is not None:
                    cx = (mx - LEFT) // CELL
                    cy = (my - TOP) // CELL
                    piece = pieces[selected]
                    if can_place(field, piece["shape"], cx, cy):
                        score += place(field, piece, cx, cy)
                        lines = clear_lines(field)
                        score += lines * 10 * lines   
                        pieces[selected] = None
                        selected = None

                        
                        if pieces == [None, None, None]:
                            pieces = new_pieces()

                        if score > best:
                            best = score
                        if not any_move(field, pieces):
                            game_over = True

        
        screen.fill(BG_COLOR)

        text = font.render("Счёт: " + str(score), True, WHITE)
        screen.blit(text, (LEFT, 25))
        text = font.render("Рекорд: " + str(best), True, YELLOW)
        screen.blit(text, (270, 25))

        
        for y in range(SIZE):
            for x in range(SIZE):
                rect = pygame.Rect(LEFT + x * CELL, TOP + y * CELL, CELL - 2, CELL - 2)
                if field[y][x] == 0:
                    pygame.draw.rect(screen, EMPTY_COLOR, rect)
                else:
                    pygame.draw.rect(screen, field[y][x], rect)

       
        if selected is not None and not game_over:
            piece = pieces[selected]
            cx = (mx - LEFT) // CELL
            cy = (my - TOP) // CELL
            if can_place(field, piece["shape"], cx, cy):
                for y in range(len(piece["shape"])):
                    for x in range(len(piece["shape"][y])):
                        if piece["shape"][y][x] == 1:
                            rect = pygame.Rect(LEFT + (cx + x) * CELL, TOP + (cy + y) * CELL,
                                               CELL - 2, CELL - 2)
                            pygame.draw.rect(screen, GRAY, rect, 3)

        
        for i in range(3):
            piece = pieces[i]
            if piece is None:
                continue
            shape = piece["shape"]
            w = len(shape[0]) * SMALL
            h = len(shape) * SMALL
            start_x = SLOTS_X[i] - w // 2
            start_y = SLOTS_Y - h // 2
            for y in range(len(shape)):
                for x in range(len(shape[y])):
                    if shape[y][x] == 1:
                        rect = pygame.Rect(start_x + x * SMALL, start_y + y * SMALL,
                                           SMALL - 2, SMALL - 2)
                        pygame.draw.rect(screen, piece["color"], rect)
            if selected == i:
                frame = pygame.Rect(SLOTS_X[i] - 60, SLOTS_Y - 60, 120, 120)
                pygame.draw.rect(screen, WHITE, frame, 2)

        
        if game_over:
            dark = pygame.Surface((WIDTH, HEIGHT))
            dark.set_alpha(170)
            dark.fill((0, 0, 0))
            screen.blit(dark, (0, 0))
            text = big_font.render("GAME OVER", True, RED)
            screen.blit(text, (WIDTH // 2 - text.get_width() // 2, 280))
            text = font.render("Нажми R чтобы начать заново", True, WHITE)
            screen.blit(text, (WIDTH // 2 - text.get_width() // 2, 350))

        pygame.display.flip()
        clock.tick(FPS)

    pygame.quit()


if __name__ == "__main__":
    main()
