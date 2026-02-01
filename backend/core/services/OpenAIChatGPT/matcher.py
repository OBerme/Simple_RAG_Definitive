class MatcherTool:
    # it will return the character pattern with the min quantity
    def find_best_pattern(self,text, charac, current_quanti, min_quanti):
        # Base: Si bajamos del mínimo, no hemos encontrado nada
        if current_quanti < min_quanti:
            raise ""
        
        pattern = f"{charac * current_quanti}"
        
        if pattern in text:
            return pattern
        
        # Recursión: Intentamos con uno menos
        return self.find_best_pattern(text, charac, current_quanti - 1, min_quanti)
           