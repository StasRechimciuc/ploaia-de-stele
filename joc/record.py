# Citirea și salvarea recordului într-un fișier text

from joc import setari as s


def citeste_record():
    try:
        with open(s.FISIER_RECORD, "r") as f:
            return int(f.read())
    except (FileNotFoundError, ValueError):   # fișierul nu există încă sau e stricat
        return 0


def salveaza_record(scor):
    with open(s.FISIER_RECORD, "w") as f:
        f.write(str(scor))
