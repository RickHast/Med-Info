class Medicament:
    
    def __init__(self, name, usage, dosage, adverse_reactions, warnings):
        self.name = name
        self.usage = usage
        self.dosage = dosage
        self.adverse_reactions = adverse_reactions
        self.warnings = warnings
        

    def __str__(self):
        return f"\t\t\t {self.name}\n\nUsage: {self.usage}\n\nDosage: {self.dosage}\n\nAdverse Reactions: {self.adverse_reactions}\n\nWarnings: {self.warnings}\n\n"

    def __repr__(self):
        return f"Medicament(name='{self.name}', usage='{self.usage}', adverse_reactions='{self.adverse_reactions}', warnings='{self.warnings}', dosage='{self.dosage}')"

    def __eq__(self, other):
        return (self.name == other.name and self.dosage == other.dosage)
    
    