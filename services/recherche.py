from api import fda_client, rxnorm_client, translator
from models.medicament import Medicament
from database.db import get_cache_medicament, sauvegarder_cache_medicament
import logging

def search_medicament(medicament_name: str):
    """
    Recherche un médicament :
    1. Vérifie le cache DB d'abord
    2. Si absent appelle les APIs
    3. Sauvegarde dans le cache DB
    """

    # ÉTAPE 1 : Vérifier le cache DB
    cache = get_cache_medicament(medicament_name)
    if cache:
        logging.info(f"Cache DB hit : {medicament_name}")
        return Medicament(
            cache["nom"],
            cache["usage"],
            cache["dosage"],
            cache["adverse_reactions"],
            cache["warnings"]
        )
    
    # ÉTAPE 2 : Appeler les APIs
    try:
        normalized_name = rxnorm_client.get_normalized_name(medicament_name)
        good_medicament_info = fda_client.get_medicament_data(normalized_name)
        if good_medicament_info is None:
            raise ValueError
        
        name_fr = translator.text_translator(good_medicament_info.name)
        usage_fr = translator.text_translator(good_medicament_info.usage)
        dosage_fr = translator.text_translator(good_medicament_info.dosage)
        adverse_reactions_fr = translator.text_translator(good_medicament_info.adverse_reactions)
        warnings_fr = translator.text_translator(good_medicament_info.warnings)

        medicament_fr = Medicament(name_fr, usage_fr, dosage_fr, adverse_reactions_fr, warnings_fr)

        # ÉTAPE 3 : Sauvegarder dans le cache DB
        sauvegarder_cache_medicament(medicament_name, medicament_fr)

        return medicament_fr
    
    except ValueError:
        return None