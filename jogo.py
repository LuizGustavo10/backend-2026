import pygame
import random
pygame.mixer.init

#inicializar pygame
pygame.init()
#definindo o tamanho da tela
tela = pygame.display.set_mode((900,500))
#definir titulo que aparece na janela
pygame.display.set_caption("Corrida de cavalos")

#configurando cores do jogo
VERDE = (40,120,60)
BRANCO = (255,255,255)
PRETO = (0,0,0)
MARROM = (180, 130, 80)

#configuração de fontes
fonte = pygame.font.SysFont("Arial",25)
fonte_nome = pygame.font.SysFont("Arial", 16)
fonte_emoji = pygame.font.SysFont("Segoe UI Emoji", 45)

#Posição inicial dos cinco cavalos
posicoes = [30,30,30,30,30]

#Nomes para cada cavalo
nomes = [
    "Pé de pano",
    "Spirit",
    "Pegasus",
    "Zorro",
    "Potro"
]
#Posição da linha de chegada
chegada = 820
vencedor = None
correndo = False
relogio = pygame.time.Clock()   #controla a velocidade do jogo
executando = True               #controla a execução do programa
#loop de execução do jogo
while executando:
    #vamos capturar os eventos do usuário
    for evento in pygame.event.get():
        #verificar se o usuario fechou a janela
        if evento.type == pygame.QUIT:
            executando = False
        #verifica se uma tecla foi pressionada
        if evento.type == pygame.KEYDOWN:
            #inicia ou reinicia a corrida
            if evento.key == pygame.K_SPACE:
                posicoes = [30,30,30,30,30]
                vencedor = None
                correndo = True
                tiro = pygame.mixer.Sound("tiro.mp3")
                tiro.play()
                correndo = pygame.mixer.Sound("correndo2.mp3")
                correndo.play(maxtime=5000)
                
    #preencher com fundo verde
    tela.fill(VERDE)
    #exibir titulo
    titulo = fonte.render("CORRIDA DE CAVALOS", True, BRANCO)
    tela.blit(titulo, (300,15))

    #criar 5 pistas
    for pista in range(5):
        #calcula posição vertical
        y = 60 + pista * 75
        #desenhar pista
        pygame.draw.rect(tela, MARROM, (10, y, 880, 70))

        #movimentar cavalos
        if correndo and vencedor is None:
            #sorteia um numero entre 1 a 5 de distancia para cada cavalo
            posicoes[pista] = posicoes[pista] + random.randint(1,9)
            
           
            #verifica se o cavalo venceu
            if posicoes[pista] + 50 >= chegada:
                vencedor = nomes[pista]
                correndo = False
                ganhou = pygame.mixer.Sound("ganhou.mp3")
                ganhou.play()
                
        cavalo = fonte_emoji.render("🏇", True, PRETO)     #criar o cavalo
        cavalo = pygame.transform.flip(cavalo, True, False) #inverter cavalo
        tela.blit(cavalo, (posicoes[pista], y))             #coloca o cavalo em cada pista 
        #exibir o nome do cavalo em cada pista
        nome = fonte_nome.render(nomes[pista], True, PRETO)
        tela.blit(nome, (posicoes[pista], y + 48))

        #fazer a linha de chegada
        for i in range(19):
            for j in range(2):
                #alternar entre branco e preto #par = cor preta#impar = cor branca
                if(i+j) % 2 == 0:
                    cor = BRANCO
                else:
                    cor = PRETO
                #                            posição chegada   posição Y-largura altura
                pygame.draw.rect(tela, cor, (chegada + j * 20, 60 + i * 19.5, 20, 20))
        
        #mensagem do jogo
        if vencedor is not None:
            mensagem = f"{vencedor} Venceu! pressione espaço para reiniciar."
        elif correndo:
            mensagem = "Corrida em andamento..."
        else:
            mensagem = "Pressione ESPAÇO para iniciar!"
        #exibir mensagem na tela
        texto = fonte.render(mensagem, True, BRANCO)
        tela.blit(texto, (30,450))



    #atualizar a tela sempre e a gerar 30 FPS
    pygame.display.flip()
    relogio.tick(30)





