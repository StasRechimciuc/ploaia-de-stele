# Clasele sprite: jucătorul (coșul) și obiectele care cad (stele și bombe)

import random
import pygame
from joc import setari as s


class Jucator(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        # desenăm coșul pe o suprafață transparentă de 90 x 40
        self.image = pygame.Surface((90, 40), pygame.SRCALPHA)
        pygame.draw.rect(self.image, s.MARO, (0, 10, 90, 30), border_radius=8)   # coșul
        pygame.draw.rect(self.image, s.ALB, (0, 10, 90, 6))                       # marginea de sus
        self.rect = self.image.get_rect(midbottom=(s.LATIME // 2, s.INALTIME - 30))

    def update(self, taste):
        if taste[pygame.K_LEFT] or taste[pygame.K_a]:
            self.rect.x -= s.VITEZA_JUCATOR
        if taste[pygame.K_RIGHT] or taste[pygame.K_d]:
            self.rect.x += s.VITEZA_JUCATOR
        # nu lăsăm coșul să iasă din ecran
        if self.rect.left < 0:
            self.rect.left = 0
        if self.rect.right > s.LATIME:
            self.rect.right = s.LATIME


class ObiectCazator(pygame.sprite.Sprite):
    """Clasa de bază: un obiect care cade de sus în jos."""

    def __init__(self, viteza):
        super().__init__()
        self.image = pygame.Surface((36, 36), pygame.SRCALPHA)
        self.deseneaza()                         # fiecare clasă derivată se desenează altfel
        x = random.randint(20, s.LATIME - 20)    # poziție aleatorie pe orizontală
        self.rect = self.image.get_rect(midbottom=(x, 0))
        self.viteza = viteza

    def deseneaza(self):
        pass                                     # suprascrisă în Stea și Bomba

    def update(self):
        self.rect.y += self.viteza
        if self.rect.top > s.INALTIME:           # a ieșit din ecran -> îl ștergem
            self.kill()


class Stea(ObiectCazator):
    def deseneaza(self):
        # stea cu 4 colțuri, desenată ca poligon
        puncte = [(18, 0), (23, 13), (36, 18), (23, 23), (18, 36), (13, 23), (0, 18), (13, 13)]
        pygame.draw.polygon(self.image, s.GALBEN, puncte)


class Bomba(ObiectCazator):
    def deseneaza(self):
        pygame.draw.circle(self.image, s.NEGRU, (18, 20), 15)      # corpul bombei
        pygame.draw.line(self.image, s.ROSU, (18, 5), (26, 0), 3)  # fitilul
