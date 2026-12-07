class Element:
    def __init__(self, cle=None, pointeur=None):
        self.cle = cle
        self.pointeur = pointeur

    def __str__(self):
        """permet d'afficher un element """
        return f"({self.cle}|-->)." if self.pointeur else f"({self.cle}|NIL)."

    def est_vide(self)->bool:
        return not self.cle


def tests_est_vide():
    elt1 = Element(1)
    elt2 = Element()
    assert elt1.est_vide() == False
    assert elt2.est_vide() == True
    print("tests sur est_vide réussis")

if __name__ == "__main__":
    tests_est_vide()