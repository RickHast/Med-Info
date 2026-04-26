import requests
from models.medicament import Medicament

base_url = "https://api.fda.gov/drug/label.json?search=openfda.generic_name:"

def get_medicament_data(name: str):
    name_clean = name.split()[0]

    url = f"{base_url}{name_clean}&limit=1"

    try:
        response = requests.get(url)
        if response.status_code == 200: 
            response_json = response.json()

            extract_info = response_json['results'][0]

            openfda_data = extract_info.get('openfda', {})
            med_name = openfda_data.get('brand_name', ["Non disponible"])[0]

            usage = extract_info.get('indications_and_usage', ["Non disponible"])[0]
            dosage = extract_info.get('dosage_and_administration', ["Non disponible"])[0]
            adverse_reactions = extract_info.get('adverse_reactions', ["Non disponible"])[0]
            warnings = extract_info.get('warnings', ["Non disponible"])[0]

            good_medicament_info = Medicament(med_name, usage, dosage, adverse_reactions, warnings)

            return good_medicament_info

        else :
            raise ValueError
        
    except Exception:
        return None

