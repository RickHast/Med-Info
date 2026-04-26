from deep_translator import GoogleTranslator

def text_translator(sentence: str) -> str:
    
    if sentence == "" or sentence == "Non disponible":
        return "Non disponible"

    try:

        sentence = sentence[:4500]

        resultat = GoogleTranslator(source='en', target='fr').translate(sentence)
        return resultat
    
    except Exception:
        return sentence
    


