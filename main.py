from services.recherche import search_medicament
from utils.formatage import display_medicament_informations

def get_medicament_name():
    while True:
        try:
            medicament_name = input("\nEnter a medicament name: ")
            if medicament_name == "":
                raise ValueError
            
        except ValueError:
            print("Erreur: Veuillez entrer nom de médicament valid !!\n")
            continue

        else:
            break

    return medicament_name


def print_all_informations(final_info):
    while True:
        try:
            user_choice = input("Voulez-vous afficher toutes les informations de ce médicament? (o/n): ")

            if user_choice != "o" and user_choice != "n":
                raise ValueError

            if user_choice == "o":
                display_medicament_informations(final_info, False)

            if user_choice == "n":
                pass

            return
        
        except ValueError:
            print("Erreur: Veuillez enter oui(o) ou non(n) !!")
            continue


def ask_continue() -> bool:
    while True:
        try:
            choix = input("Chercher un autre médicament ? (o/n): ")
            if choix not in ["o", "n"]:
                raise ValueError
            return choix == "o"
        except ValueError:
            print("Erreur: Veuillez entrer o ou n")


def main():
        
    while True:
    
        med_name = get_medicament_name()
        final_info = search_medicament(med_name)
        if final_info is None:
            print(f"\n\nErreur de Réponse: Nous n'arrivons pas à trouver les données de ce médicament({med_name})  !!\nVérifiez le nom de médicament et recommencez !!\n\n")
            continue
                
        display_medicament_informations(final_info)

        print_all_informations(final_info)

        if ask_continue():
            continue
        else:
            break


if __name__ == '__main__':
    main()
