import pygame
import sys

pygame.init()

screen = pygame.display.set_mode((500, 350))
pygame.display.set_caption("Interest Calculator")

font = pygame.font.Font(None, 36)

input_text = ""
step = 1
p = r = t = 0
result = ""

running = True
while running:
    screen.fill((255, 255, 255))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_BACKSPACE:
                input_text = input_text[:-1]

            elif event.key == pygame.K_RETURN:
                try:
                    if step == 1:
                        p = float(input_text)
                        input_text = ""
                        step = 2
                    elif step == 2:
                        r = float(input_text)
                        input_text = ""
                        step = 3
                    elif step == 3:
                        t = float(input_text)
                        si = (p * r * t) / 100
                        result = f"Simple Interest: {si}"
                except:
                    result = "Invalid input"

            else:
                input_text += event.unicode

    # Instructions
    if step == 1:
        msg = "Enter Principal:"
    elif step == 2:
        msg = "Enter Rate (%):"
    else:
        msg = "Enter Time:"

    text1 = font.render(msg, True, (0, 0, 0))
    text2 = font.render(input_text, True, (0, 0, 255))
    text3 = font.render(result, True, (0, 128, 0))

    screen.blit(text1, (50, 50))
    screen.blit(text2, (50, 100))
    screen.blit(text3, (50, 180))

    pygame.display.update()

pygame.quit()
sys.exit()