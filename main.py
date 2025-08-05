users = ['Ozodbek', 'Obidov']
print(users[0])

"""-----------------------------------------------"""

def say_hello(name: str) -> str:
    return f"Assalomu aleykum {name}"
print(say_hello("Sardor"))

class Car:
    def __init__(self, brand: str, model: str, price: int, color: str):
        self.brand = brand
        self.model = model
        self.price = price
        self.color = color

    def to_dict(self) -> dict:
        return self.__dict__
    
print("bron nima")



    
    
