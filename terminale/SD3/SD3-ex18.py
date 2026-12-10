class Pile:
    def __init__(self, haut, reste=None):
        self.h = haut
        self.r = reste

    def __str__(self):
        #return "\n".join(map(str, [e for e in [self.h,Pile.__str__(self.r) if self.r is not None else None]if e is not None]))
        return f"{self.h}\n{self.r}" if self.r is not None else str(self.h)

    def __len__(self):
        return 0 if self.est_vide() else 1 + (len(self.r) if self.r is not None else 0)

    def __iter__(self):
        pile = self
        while pile is not None and not pile.est_vide():
            yield pile
            pile = pile.r


    def est_vide(self):
        return self.h is None

    def empiler(self, valeur):
        self.r,self.h = Pile(self.h,self.r), valeur

    def depiler(self):
        if self.h is None:
            haut,self.h = self.h,None
            return haut
        else:
            haut,self.h,self.r = self.h,self.r.h,self.r.r
            return haut

    def depil2(self):
        temp,self.r = self.r,self.r.r if self.r.r is not None else None
        return temp

def insere(pile, elt):
    pile.r = Pile(elt,pile.r)

def acces(pile, pos):
    return [self.h for n,self in enumerate(pile, start=1) if n == pos][0]

P = Pile("bob",Pile(3,Pile("nsi",Pile(5,Pile("vacances",Pile(6))))))
F = Pile(0)
if __name__ == "__main__":
    print(P)
    P.depil2()
    insere(P,4)
    print(P)
    print(acces(P,3))
