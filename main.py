#3-m
class Transport:
    def __init__(self, model):
        self.model = model
        
    def harakat(self):
        print(f"Harakatlanmoqda")
        
    
class Mashina(Transport):
    def harakat(self):
        super().harakat()
        print(f"Mashina Yurmoqda")
        
u1 = Transport("Cobalt")
u1.harakat()
