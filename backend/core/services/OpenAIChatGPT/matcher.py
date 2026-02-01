class MatcherTool:
    # it will return the character pattern with the min quantity
    def get_pattern_caracter(self, text, charac, min_quanti):
        final_string = charac
        quanti = self.get_match_caracter_quantity(text, charac, min_quanti)
        
        if quanti >= 0:
            for i in range(quanti):
                final_string += charac
        else:
          raise ValueError("No matches found")
        return final_string
    
    def get_match_caracter_quantity(self, text, charac, min_quanti):
        # Buscamos todas las secuencias de caracteres repetidos
        matches = re.finditer(r'(.)\1+', text)

        for match in matches:
            caracter = match.group(1)
            cantidad = len(match.group(0))
            
            if cantidad >= min_quanti:
                return cantidad
        return 0
           