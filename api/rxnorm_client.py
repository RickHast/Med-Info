import requests

def get_normalized_name(name: str) -> str:
    try:
        user_name_url = f"https://rxnav.nlm.nih.gov/REST/rxcui.json?name={name}&search=1"
        response = requests.get(user_name_url) 
        if response.status_code != 200:
            raise ValueError

        get_json = response.json()

        id_group = get_json.get("idGroup", {})
        if id_group == {}:
            raise ValueError

        rxnorm_id = id_group.get("rxnormId", [])
        if rxnorm_id == []:
            raise ValueError

        medicament_id = rxnorm_id[0]
        normalized_name = search_normalized_name(int(medicament_id))
        if normalized_name == "":
            raise ValueError
        
        return normalized_name

    except ValueError:
        return name



def search_normalized_name(medicament_id: int) -> str:
    try:

        normalized_name_url = f"https://rxnav.nlm.nih.gov/REST/rxcui/{medicament_id}/properties.json"
        normalized_name_response = requests.get(normalized_name_url)

        if normalized_name_response.status_code != 200:
            raise ValueError
        
        get_json = normalized_name_response.json()

        properties = get_json.get("properties", {})
        if properties == {}:
            raise ValueError
        
        normalized_name = properties.get("name", "")
        if normalized_name == "":
            raise ValueError
        
        return normalized_name
        
    except ValueError:
        return ""
