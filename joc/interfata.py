# Desenarea fundalului și a textelor (scor, meniu, sfârșit)

import pygame
from joc import setari as s


def scrie(ecran, text, marime, centru, culoare=s.ALB):
    font = pygame.font.SysFont("arial", marime, bold=True)
    imagine = font.render(text, True, culoare)
    ecran.blit(imagine, imagine.get_rect(center=centru))


def deseneaza_fundal(ecran):
    ecran.fill(s.CER)
    pygame.draw.rect(ecran, s.IARBA, (0, s.INALTIME - 30, s.LATIME, 30))
    pygame.draw.circle(ecran, s.ALB, (680, 90), 40)   # luna


def deseneaza_bara(ecran, scor, vieti, record):
    scrie(ecran, f"Scor: {scor}", 26, (90, 25))
    scrie(ecran, f"Record: {record}", 26, (s.LATIME // 2, 25), s.GALBEN)
    scrie(ecran, f"Vieți: {vieti}", 26, (s.LATIME - 90, 25), s.ROSU)


def deseneaza_meniu(ecran, record):
    scrie(ecran, s.TITLU, 60, (s.LATIME // 2, 200), s.GALBEN)
    scrie(ecran, "Prinde stelele, ferește-te de bombe!", 26, (s.LATIME // 2, 280))
    scrie(ecran, "← → sau A / D pentru mișcare", 22, (s.LATIME // 2, 330))
    scrie(ecran, "ENTER - start     ESC - ieșire", 22, (s.LATIME // 2, 370))
    scrie(ecran, f"Record: {record}", 26, (s.LATIME // 2, 440), s.GALBEN)


def deseneaza_sfarsit(ecran, scor, record_nou):
    umbra = pygame.Surface((s.LATIME, s.INALTIME), pygame.SRCALPHA)   # suprafață transparentă
    umbra.fill((0, 0, 0, 170))                                          # negru, 170 din 255 opacitate
    ecran.blit(umbra, (0, 0))
    scrie(ecran, "JOC TERMINAT", 60, (s.LATIME // 2, 220), s.ROSU)
    scrie(ecran, f"Scorul tău: {scor}", 32, (s.LATIME // 2, 300))
    if record_nou:
        scrie(ecran, "RECORD NOU!", 32, (s.LATIME // 2, 350), s.GALBEN)
    scrie(ecran, "ENTER - joc nou     ESC - ieșire", 22, (s.LATIME // 2, 420))
