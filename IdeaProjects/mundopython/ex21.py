import pygame
pygame.init()
pygame.mixer.music.load('luan.mp3')
pygame.mixer.music.play()
pygame.event.wait()

input('Pressione ENTER para sair')
pygame.quit()





