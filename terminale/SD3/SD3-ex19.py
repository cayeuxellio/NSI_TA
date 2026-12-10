class Element:
    def __init__(self,x):
        self.val = x
        self.precedent = None
        self.suivant = None

    def __str__(self):
        return f"{self.val}-{self.suivant}" if self.suivant is not None else f"{self.val}"

    def __len__(self):
        return 1 + (len(self.suivant) if self.suivant is not None else 0)

class File:
    def __init__(self):
        self.tete = None
        self.queue = None

    def __str__(self):
        return f"{self.tete}"

    def __iter__(self):
        lecteur = self.tete
        while lecteur is not None:
            yield lecteur
            lecteur = lecteur.suivant

    def __len__(self):
        return 0 if self.file_vide() else len(self.tete)

    def file_vide(self):
        return self.tete is None

    def enfile(self,x):
        e = Element(x)
        if self.tete is None:self.tete = e
        else:
            e.precedent = self.queue
            self.queue.suivant = e
        self.queue = e

    def defile(self):
        if not self.file_vide():
            temp = self.tete
            if temp.suivant is None: self.tete,self.queue = None,None
            else: self.tete,self.tete.precedent = temp.suivant,None
            return temp.val
        return f"la file est vide"

    def affiche_coeur(self):
        return " ".join(map(str, [e.val for e in self if e is not self.queue and e is not self.tete]))



F = File()
f = [5, "vacances", "Bob", 7, "nsi", 12, 11115]
for elt in f:
    F.enfile(elt)

if __name__ == "__main__":
    print(F)
    print(len(F))
    print(F.affiche_coeur())