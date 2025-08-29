from typing import Callable


#classe Merce
class Good:
    def __init__(self,  name: str, base_price: float, cooling_need: int, quality: int):
        self._name = name 
        self._base_price = base_price
        self._cooling_need = cooling_need
        self._quality = quality


    @property
    def name(self) -> str:
        return self._name

    @property
    def base_price(self) -> float:
        return self._base_price

    @property
    def cooling_need(self) -> int:
        return self._cooling_need

    @property
    def quality(self) -> int:
        return self._quality

    def __repr__(self) -> str:
        return f"{self._name} {self._base_price} {self._cooling_need} {self._quality}"



class Ship:
    def __init__(self,name,value_fnc):
        self._name = name
        self._value_fnc = value_fnc

    @property
    def name(self):
        return self._name
    
    @property
    def value_fnc(self):
        return self._value_fnc
