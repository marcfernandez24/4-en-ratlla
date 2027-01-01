import sys
import tauler as t
import random


# Valors per defecte del joc
FITXES = 4
FILES = 6
COLUMNES = 7



def llegeix_arguments():
    """Llegeix i comprova els arguments de la línia de comandes.

    Paràmetres: cap.
    Retorna: el nom, les fitxes en ratlla, les files i les columnes.
    Si els arguments són incorrectes, retorna None.
    """

    # Si només s'introdueix el nom, utilitzem els valors per defecte
    if len(sys.argv) == 2:
        nom = sys.argv[1]
        n = FITXES
        files = FILES
        columnes = COLUMNES

        # Retornem les dades de la partida
        return nom, n, files, columnes

    # Si s'introdueix el nom i els tres valors personalitzats
    elif len(sys.argv) == 5:
        nom = sys.argv[1]

        # Comprovem que els tres arguments siguin numèrics
        if sys.argv[2].isdigit() and sys.argv[3].isdigit() and sys.argv[4].isdigit():

            # Convertim els arguments de string a enter
            n = int(sys.argv[2])
            files = int(sys.argv[3])
            columnes = int(sys.argv[4])

            # Comprovem que hi hagi almenys 4 fitxes en ratlla i que el tauler sigui prou gran
            if n >= 4 and files >= n and columnes >= n:

                # Retornem les dades de la partida personalitzada
                return nom, n, files, columnes

    # Si els arguments són incorrectes, mostrem com executar el programa
    print("Ús: python quatre.py nom [fitxes files columnes]")
    return None    # Retornem None perquè els arguments no són vàlids



def demana_columna(tauler):
    """Demana al jugador una columna fins que sigui vàlida.

    Paràmetres: tauler, llista de llistes amb les fitxes.
    Retorna: el número de la columna escollida.
    """

    # Inicialment la columna no és vàlida
    valida = False

    # Repetim mentre la columna no sigui vàlida
    while valida == False:

        # Demanem una columna al jugador
        columna = input("Introdueix una columna: ")

        # Comprovem que sigui un número
        if columna.isdigit():

            # Convertim la columna a enter
            columna = int(columna)

            # Comprovem que la columna existeixi i no estigui plena
            if t.columna_valida(tauler, columna) == True:
                valida = True
            else:
                print("Columna no vàlida.")
        
        else:
            print("Has d'introduir un número.")

    # Retornem la columna vàlida
    return columna



def columna_ordinador(tauler):
    """Escull una columna vàlida per a l'ordinador.

    Paràmetres: tauler, llista de llistes amb les fitxes.
    Retorna: el número de la columna escollida.
    """

    # Creem una llista buida per guardar les columnes vàlides
    columnes_valides = []

    # Recorrem totes les columnes del tauler
    for columna in range(len(tauler[0])):

        # Comprovem si la columna és vàlida
        if t.columna_valida(tauler, columna) == True:

            # Afegim la columna vàlida a la llista
            columnes_valides.append(columna)

    # Escollim una columna aleatòria de les columnes vàlides
    columna = random.choice(columnes_valides)

    # Retornem la columna escollida
    return columna









