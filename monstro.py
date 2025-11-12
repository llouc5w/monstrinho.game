import pygame
import random
import sys
import time

pygame.init()

pygame.mixer.music.load("sons/musica.mp3") 
pygame.mixer.music.play(-1)
pygame.mixer.music.set_volume(0.5)

som_comer = pygame.mixer.Sound("sons/comer.mp3")
som_comer.set_volume(0.2)

LARGURA = 600
ALTURA = 400
TELA = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Drop ’n’ Eat - Monstrinho")

BRANCO = (255, 255, 255)
VERMELHO = (200, 30, 30)
PRETO = (0, 0, 0)

fonte = pygame.font.SysFont("arial", 24)
clock = pygame.time.Clock()
FPS = 60

fundo = pygame.image.load("imagens/floresta.png").convert()
fundo = pygame.transform.scale(fundo, (LARGURA, ALTURA))

monstrinho_img = pygame.image.load("imagens/monstrinho.png").convert_alpha()
monstrinho_img = pygame.transform.scale(monstrinho_img, (90, 90))

comida_img = pygame.image.load("imagens/cogumelo.png").convert_alpha()
comida_img = pygame.transform.scale(comida_img, (100, 100))

coracao_img = pygame.image.load("imagens/coracao.png").convert_alpha()
coracao_img = pygame.transform.scale(coracao_img, (100, 100))

monstrinho = pygame.Rect(LARGURA // 2 - 25, ALTURA - 90, 50, 50)
velocidade_monstrinho = 7

comidas = []
velocidade_comida = 4
nova_comida_evento = pygame.USEREVENT + 1
pygame.time.set_timer(nova_comida_evento, 800)

pontos = 0
vidas = 3
game_over = False

def tremer_tela():
    for _ in range(10):
        deslocamento_x = random.randint(-5, 5)
        deslocamento_y = random.randint(-5, 5)
        TELA.blit(fundo, (deslocamento_x, deslocamento_y))
        pygame.display.flip()
        pygame.time.delay(20)

while True:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if not game_over and evento.type == nova_comida_evento:
            x = random.randint(0, LARGURA - 90)
            comidas.append(pygame.Rect(x, 0, 90, 90))

    if not game_over:
        teclas = pygame.key.get_pressed()
        if teclas[pygame.K_LEFT] and monstrinho.left > 0:
            monstrinho.x -= velocidade_monstrinho
        if teclas[pygame.K_RIGHT] and monstrinho.right < LARGURA:
            monstrinho.x += velocidade_monstrinho

        for comida in comidas[:]:
            comida.y += velocidade_comida
            if comida.colliderect(monstrinho):
                comidas.remove(comida)
                pontos += 1
                som_comer.play()
            elif comida.y > ALTURA:
                comidas.remove(comida)
                vidas -= 1
                tremer_tela()
                if vidas <= 0:
                    game_over = True

    if not game_over:
        TELA.blit(fundo, (0, 0))
        TELA.blit(monstrinho_img, monstrinho)
        for comida in comidas:
            TELA.blit(comida_img, comida)
        for i in range(vidas):
            TELA.blit(coracao_img, (LARGURA - 85 - (i * 40), 10))
        texto_pontos = fonte.render(f"Pontos: {pontos}", True, BRANCO)
        TELA.blit(texto_pontos, (10, 10))
    else:
        TELA.fill(PRETO)
        texto_gameover = fonte.render("O MONSTRO MORREU!", True, VERMELHO)
        texto_restart = fonte.render("Pressione R para reiniciar", True, BRANCO)
        texto_pontos_final = fonte.render(f"Pontos: {pontos}", True, BRANCO)
        rect_gameover = texto_gameover.get_rect(center=(LARGURA//2, ALTURA//2 - 40))
        rect_pontos = texto_pontos_final.get_rect(center=(LARGURA//2, ALTURA//2))
        rect_restart = texto_restart.get_rect(center=(LARGURA//2, ALTURA//2 + 40))
        TELA.blit(texto_gameover, rect_gameover)
        TELA.blit(texto_pontos_final, rect_pontos)
        TELA.blit(texto_restart, rect_restart)
        teclas = pygame.key.get_pressed()
        if teclas[pygame.K_r]:
            pontos = 0
            vidas = 3
            comidas.clear()
            monstrinho.x = LARGURA // 2 - 25
            game_over = False

    pygame.display.flip()
    clock.tick(FPS)
