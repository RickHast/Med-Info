def truncate_text(text: str, limit = 300):
    
    if len(text) <= limit:
        return text
    
    return text[:limit] + "..."


def display_tuncate_informations( final_informations):
    print(f"\n\t\t{final_informations.name}")
    print(f"\nUsage: {truncate_text(final_informations.usage)}")
    print(f"\nDosage: {truncate_text(final_informations.dosage)}")
    print(f"\nAdverse Reactions: {truncate_text(final_informations.adverse_reactions)}")
    print(f"\nWarnings: {truncate_text(final_informations.warnings)} \n\n")


def display_full_informations(final_informations):
    print(f"\n\t\t{final_informations.name}")
    print(f"\nUsage: {final_informations.usage}")
    print(f"\nDosage: {final_informations.dosage}")
    print(f"\nAdverse Reactions: {final_informations.adverse_reactions}")
    print(f"\nWarnings: {final_informations.warnings} \n\n")


def display_medicament_informations(final_informations, truncate = True):
    print("\n" + "="*80)
    print("Les Informations ci-dessous sont les informations de votre médicament !!")
    print("\n" + "="*80)
    print("\n\n")

    if truncate :
        display_tuncate_informations(final_informations)
        return

    display_full_informations(final_informations)
