from SD3_ex8 import *
class ListeSpChainee:
    """définition de l’objet liste simplement chaînée comme juxtaposition d'éléments de la classe Element"""

    def __init__(self, debut=None):
        """création d'une liste simplement chaînée vide par défaut
        sauf si debut est une instance non vide de la classe Element"""
        if debut is None or not isinstance(debut, Element):
            print("Le paramètre donné au constructeur doit être None ou une instance de la classe Element")
            print("Par défaut, il y a création d'une liste simplement chaînée vide")
            self.tete = Element(None)
        else:
            if debut.cle is not None:
                self.tete = debut
            else:
                self.tete = Element(None)

    def __str__(self):
        return "".join(
            f"({element.cle}|-->) ==> "
            if element.pointeur is not None
            else f"({element.cle}|NIL)."
            for element in self
        )

    def __iter__(self):
        lecteur = self.tete
        while lecteur is not None:
            yield lecteur
            lecteur = lecteur.pointeur

    def lst_vide(self):
        return self.tete.est_vide()

    def ajouter_en_fin(self,elt):
        last = None
        for element in self:
            if element.pointeur is None: last = element
        last.pointeur = Element(elt)



def tests_lst_vide():
    elt1 = Element(1)
    elt2 = Element()
    ch1 = ListeSpChainee(elt1)
    ch2 = ListeSpChainee()
    assert ch1.lst_vide() == False
    assert ch2.lst_vide() == True
    print("tests sur lst_vide réussis")

def tests_ajouter_en_fin():
    elt1 = Element(1)
    ch = ListeSpChainee(elt1)
    ch.ajouter_en_fin(3)
    ch.ajouter_en_fin(5)
    ch.ajouter_en_fin(4)
    print("tete   :", ch.tete)
    print("chaîne :", ch)

if __name__ == "__main__":
    tests_lst_vide()
    tests_ajouter_en_fin()