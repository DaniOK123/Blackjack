import random 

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

    print(f"il {dealer.name} ti da due carte")

    carta1 = random.randint(1,10)
    carta2 = random.randint(1,10)
    print(carta1)
    print(carta2)
    tot_carte += carta1 + carta2 
    print(f"Il tuo totale numero di carte è {tot_carte}")
        
    print(f"Ora il {dealer.name} prende due carte")

    cartaD1 = random.randint(1,10)
    cartaD2 = random.randint(1,10)
    print(cartaD1)
    tot_carteD += cartaD1
    print(f"Il numero totale di carte del {dealer.name} è {tot_carteD}")


def comando():
    menu()
    main()




if __name__ == '__main__':
    comando()