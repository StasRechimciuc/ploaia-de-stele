# Lucrul individual - jocul „Ploaia de stele”
# Prinde stelele cu coșul (+1 punct), ferește-te de bombe (-1 viață).

import random
import pygame
from joc import setari as s
from joc import interfata
from joc.sprite_uri import Jucator, Stea, Bomba
from joc.record import citeste_record, salveaza_record

pygame.init()
ecran = pygame.display.set_mode((s.LATIME, s.INALTIME))
pygame.display.set_caption(s.TITLU)
ceas = pygame.time.Clock()

# sunetele
sunet_stea = pygame.mixer.Sound("sunete/stea.wav")
sunet_bomba = pygame.mixer.Sound("sunete/bomba.wav")
sunet_sfarsit = pygame.mixer.Sound("sunete/sfarsit.wav")

record = citeste_record()
stare = "meniu"          # stările jocului: "meniu", "joc", "sfarsit"


def joc_nou():
    """Pregătește toate variabilele pentru o partidă nouă."""
    global jucator, obiecte, toate, scor, vieti, cadre, record_nou
    jucator = Jucator()
    obiecte = pygame.sprite.Group()          # stelele și bombele care cad
    toate = pygame.sprite.Group(jucator)     # tot ce se desenează
    scor = 0
    vieti = s.VIETI
    cadre = 0                                # numără cadrele, pentru apariția obiectelor
    record_nou = False


joc_nou()
ruleaza = True

while ruleaza:
    # 1. EVENIMENTE
    for eveniment in pygame.event.get():
        if eveniment.type == pygame.QUIT:
            ruleaza = False
        elif eveniment.type == pygame.KEYDOWN:
            if eveniment.key == pygame.K_ESCAPE:
                ruleaza = False
            elif eveniment.key == pygame.K_RETURN and stare != "joc":
                joc_nou()
                stare = "joc"

    # 2. LOGICA (doar în timpul jocului)
    if stare == "joc":
        jucator.update(pygame.key.get_pressed())

        # un obiect nou la fiecare INTERVAL_APARITIE cadre
        cadre += 1
        if cadre % s.INTERVAL_APARITIE == 0:
            viteza = s.VITEZA_START + (scor // 5) * s.CRESTERE_VITEZA   # tot mai repede
            if random.random() < s.SANSA_BOMBA:
                obiect = Bomba(viteza)
            else:
                obiect = Stea(viteza)
            obiecte.add(obiect)
            toate.add(obiect)

        obiecte.update()

        # COLIZIUNI: ce obiecte a atins coșul (True = le șterge)
        for obiect in pygame.sprite.spritecollide(jucator, obiecte, True):
            if isinstance(obiect, Stea):
                scor += 1
                sunet_stea.play()
            else:
                vieti -= 1
                sunet_bomba.play()

        # sfârșitul jocului
        if vieti <= 0:
            sunet_sfarsit.play()
            if scor > record:
                record = scor
                record_nou = True
                salveaza_record(record)
            stare = "sfarsit"

    # 3. DESENAREA
    interfata.deseneaza_fundal(ecran)
    if stare == "meniu":
        interfata.deseneaza_meniu(ecran, record)
    else:
        toate.draw(ecran)
        interfata.deseneaza_bara(ecran, scor, vieti, record)
        if stare == "sfarsit":
            interfata.deseneaza_sfarsit(ecran, scor, record_nou)

    pygame.display.flip()
    ceas.tick(s.FPS)

pygame.quit()
