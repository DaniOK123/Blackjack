import random 
import time

class Dealer:
    def __init__(self, name):
        self.name = name



class Player:
    def __init__(self, name):
        self.name = name



dealer = Dealer('Jack')
player = Player('Player') 



def menu():

    print(f'Benvenuto in questa nuova partita di Blackjack!!!\n Mentre sei davanti al tuo dealer stai attento alle carte che scegli!')



def main():

    while True:
        
        try:

            inizio = int(input('Vuoi iniziare una nuova partita?\n Yes => 1\n No => 2\n Risposta => '))

        except ValueError:
             
            print("Scegli un numero tra 1 e 2!!!\n-----------------")
            continue
            

        if inizio == 2:
            print("Ci vediamo alla prossima partita!\n-----------------")
            break

        elif inizio == 1:
            partita()
            break
        


def partita():
    
    tot_carte = 0
    tot_carteD = 0

    #carte mie
    print("-----------------")
    print(f"{dealer.name} ti da due carte")
    time.sleep(2)

    carta1 = random.randint(1,10)
    carta2 = random.randint(1,10)
    print(carta1)
    time.sleep(2)
    print(carta2)
    tot_carte += carta1 + carta2 
    time.sleep(2)
    print(f"Il tuo totale numero di carte è {tot_carte}\n-----------------")
    time.sleep(2)

    #carte del dealer        
    print(f"Ora il {dealer.name} prende due carte")

    cartaD1 = random.randint(1,10)
    cartaD2 = random.randint(1,10)
    time.sleep(2)
    print(cartaD1)
    time.sleep(2)
    print(f"La seconda carta del {dealer.name} è nascosta")
    tot_carteD += cartaD1
    time.sleep(2)
    print(f"Il numero totale di carte del {dealer.name} è {tot_carteD} + ?\n-----------------")
    time.sleep(2)

    while True:
        
        try:
            ripesco = input("Vuoi pescare un'altra carta?\n Yes => 1\n No => 2\n Scelta => ")

        except ValueError:
            print("Deve essere un numero tra 1 e 2")
            continue

        if ripesco == 2:
            fine_partita()

        elif ripesco == 1:
            ripescare()


def ripescare():

    pass


def ripesco_dealer(cartaD2, tot_carteD):
    
    print(f"{dealer.name} mostra la sua seconda carta\n {cartaD2}")
    time.sleep(2)
    print(f"{dealer.name} ha un numero totale di carte di {tot_carteD}")

    while tot_carteD < 17:

        nuova = random.randint(1,10)
        print(f"{dealer.name} pesca: {nuova}")
        time.sleep(2)

        tot_carteD += nuova
        print(f"Il totale di carte di {dealer.name} è {tot_carteD}")
        return tot_carteD


def fine_partita(tot_carteD):
    
    print("Eccoci al fine partita, pronti a svelare le carte?")






def comando():
    menu()
    main()




if __name__ == '__main__':
    comando()