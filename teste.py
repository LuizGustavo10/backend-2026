import pygame
pygame.init()
tela = pygame.display.set_mode((800, 600))
relogio = pygame.time.Clock()
x = 400
rodando = True
while rodando:
    for evento in pygame.event.get():  # 1
        if evento.type == pygame.QUIT:
            rodando = False
    if pygame.key.get_pressed()[pygame.K_RIGHT]:
        x += 5  # 2
    tela.fill((11, 31, 58))  # 3
    pygame.draw.circle(tela, (255, 212, 59), (x, 300), 30)
    pygame.display.flip()
    relogio.tick(60)  # 60 quadros por segundo
pygame.quit()
