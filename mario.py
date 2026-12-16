import pygame
pygame.init()
#largura da janela
tela = pygame.display.set_mode((800,400))
pygame.display.set_caption("Super Neco Bros")

#configurando timer - relogio
relogio = pygame.time.Clock()

#definindo Fontes
fonte = pygame.font.SysFont("Arial", 30)
fonte_game_over = pygame.font.SysFont("Arial",60, bold=True)
fonte_reiniciar = pygame.font.SysFont("Arial", 25)

#definindo as imagens
imagem_fundo = pygame.image.load("fundo.png").convert()
imagem_fundo = pygame.transform.scale(imagem_fundo, (800,400))

imagem_personagem = pygame.image.load("neco.png").convert_alpha()
imagem_personagem = pygame.transform.scale(imagem_personagem, (50,50))

imagem_inimigo = pygame.image.load("inimigo.png").convert_alpha()
imagem_inimigo = pygame.transform.scale(imagem_inimigo, (40,50))

# Função para reiniciar o jogo
def reiniciar_jogo():
    personagem = pygame.Rect(100, 300, 50, 50)
    obstaculo = pygame.Rect(800, 300, 40, 50)

    velocidade_pulo = 0
    gravidade = 1
    velocidade_obstaculo = 7
    pontuacao = 0
    pulando = False
    game_over = False

    return personagem, obstaculo, velocidade_pulo, gravidade, velocidade_obstaculo, pontuacao, pulando, game_over

# Iniciar variáveis
personagem, obstaculo, velocidade_pulo, gravidade, velocidade_obstaculo, pontuacao, pulando, game_over = reiniciar_jogo()

executando = True
while executando:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            executando = False
        if evento.type == pygame.KEYDOWN:
            #pular
            if evento.key == pygame.K_SPACE and not pulando and not game_over:
                velocidade_pulo = -18
                pulando = True
            #REINICIAR
            if evento.key == pygame.K_RETURN and game_over:
                personagem, obstaculo, velocidade_pulo, gravidade,
                velocidade_obstaculo, pontuacao, pulando, game_over = reiniciar_jogo()
    #atualizar o jogo - deixar em andamento
    if not game_over:
        #aplicar gravidade
        velocidade_pulo = velocidade_pulo + gravidade
        personagem.y += velocidade_pulo
        #movimentar obstaculos
        obstaculo.x -=velocidade_obstaculo
        #reiniciar obstaculo
        if obstaculo.right < 0:
            obstaculo.x = 800
            pontuacao +=1
        #colisao
        if personagem.colliderect(obstaculo):
            game_over = True
        if personagem.y >= 300:
            personagem.y = 300
            velocidade_pulo = 0
            pulando = False
    tela.blit(imagem_fundo, (0,0))
    pygame.draw.rect(tela, (0,180,0), (0, 350, 800, 50))
    if not game_over:
        tela.blit(imagem_personagem, personagem)
        tela.blit(imagem_inimigo, obstaculo)


    pygame.display.update()
    relogio.tick(60)
pygame.quit()