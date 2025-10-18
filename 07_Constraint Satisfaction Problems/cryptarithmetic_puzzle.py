#----------------------------------------------------------
# Lab #5: Cryptarithmetic with CSP
# General cryptarithmetic puzzle solver.
#
# Date: 17-Oct-2025
# Authors:
#           A01747352 Diego Carreón Aguirre
#           A01800593 Emilio de León Vives
#----------------------------------------------------------
from csp import Constraint, CSP
from typing import Dict, List, Optional

def solve_cryptarithmetic_puzzle(
        addends: list[str],
        answer: str) -> dict[str, int] | None:
     # Estas 3 líneas de arriba, nos las proporcionó el profesor Ariel Ortiz
    up_addends = [a.upper() for a in addends]
    up_answer = answer.upper()
    letters = sorted( list( set( "".join( up_addends) + up_answer)))
    possible_digits: dict[str, list[int]] = {
        letter: list( range( 10)) for letter in letters
    }
    csp: CSP[str, int] = CSP(letters, possible_digits)
    csp.add_constraint( CryptarithmeticConstraint( up_addends, up_answer))
    res: Optional[Dict[str, int]] = csp.backtracking_search()
    return res

class CryptarithmeticConstraint(Constraint[str, int]):

    def __init__( self, addends: list[str], answer: str) -> None:
        letters = sorted( list( set( "".join( addends) + answer)))
        super().__init__( letters)
        self.addends = addends
        self.answer = answer

    def satisfied( self, assignment: Dict[str, int]) -> bool:
        if len( set( assignment.values())) < len( assignment):
            return False
        if len( assignment) == len( self.variables):
            def word_to_int( word: str) -> int | None:
                num_val = 0
                for letter in word:
                    num_val = num_val * 10 + assignment[letter]
                return num_val
            addends_sum = sum( word_to_int( word) for word in self.addends)
            answer_val = word_to_int( self.answer)
            return addends_sum == answer_val
        return True


