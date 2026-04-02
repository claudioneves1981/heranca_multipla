class Animal:
    def __init__(self,nro_patas):
        self.nro_patas = nro_patas
    
    def __str__(self):
        return f"{self.__class__.__name__}:{', '.join(f'{key}={value}' for key, value in self.__dict__.items())}"
    
class Mamifero(Animal):
    def __init__(self,cor_pelo, **kw):
        super().__init__(**kw)
        self.cor_pelo = cor_pelo
    
   
    

class Ave(Animal):
    def __init__(self,cor_bico,**kw):
        super().__init__(**kw)
        self.cor_bico = cor_bico

   

class Gato(Mamifero):
    pass

class FalarMixin:
    def falar(self):
        return "O animal está falando"

class Ornintorrinco(Mamifero,Ave,FalarMixin):
    def __init__(self, cor_bico, cor_pelo, nro_patas):
        print(Ornintorrinco.__mro__)
        super().__init__(cor_bico=cor_bico, cor_pelo=cor_pelo, nro_patas=nro_patas)

    


gato = Gato(nro_patas=4,cor_pelo="preto")
print(gato)

ornintorrinco = Ornintorrinco(nro_patas=4, cor_pelo="marrom", cor_bico="preto")
print(ornintorrinco)
print(ornintorrinco.falar())