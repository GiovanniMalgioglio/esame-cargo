from typing import Callable, Optional
from elements import Good, Ship
from exceptions import CargoException

class CargoManager:

    def __init__(self):
        self._diz_goods = {}
        self._diz_porti = {}

        self._diz_route = {}
        self._port_demand = {}

        self._diz_navi = {}

    # R1: Merci e porti
    def add_good(self, name: str, base_price: float, cooling_need: int, quality: int) -> Good:
        self._diz_goods[name] = Good(name,base_price,cooling_need,quality)
        return self._diz_goods[name]
    
    def add_port(self, name: str, value_fnc: Callable[[Good, float], float]) -> None:
        if name in self._diz_porti:
           raise CargoException
        else:
            self._diz_porti[name] = Ship(name,value_fnc)

    def get_ports(self) -> list[str]:
        return list(sorted(self._diz_porti))

    # R2: Rotte marittimepass
    def add_route(self, port1: str, port2: str, delta_t: float) -> None:
        if  port1 not in self._diz_route:
            self._diz_route[port1] = []

        self._diz_route[port1].append((port2,delta_t)) #lista di tuple ,chiave port1= (port2, temperatura)

    def get_reachable(self, port: str) -> list[str]:
        lista_porti = []
        
        if port not in self._diz_route:
            return []
        
        rotta = self._diz_route[port]
        rotta_ordinata = sorted(rotta, key = lambda x:x[1]) #ordinate in base alla temperatura (port2,temperatura=x[1])
        for porto, temperatura in rotta_ordinata:
            lista_porti.append(porto)
        
        return lista_porti

    def add_port_demand(self, port: str, *goods: Good) -> int:
        port_demand = 0
        if port not in self._port_demand:
            self._port_demand[port] = set()
        
        richieste = self._port_demand[port]
        for merce in goods:
            if merce not in richieste:
                richieste.add(merce)
                port_demand +=1

        return port_demand

       

    # R3: Navi cargo
    def add_ship(self, ship_id: int, capacity: int, *goods: Good) -> None:
        self._diz_navi[ship_id] = Ship(ship_id,capacity,*goods)

    def get_ships_for_ports(self) -> dict[str, list[int]]:
        risultato = {}
        for porto,richieste in self._port_demand.items():
            if len(richieste) == 0:
                continue
            
            navi_valide = []
            for ship_id , nave in self._diz_navi.items():
                for merce in nave.goods:
                    if merce in richieste:
                        navi_valide.append(ship_id)
                        break
            
            if len(navi_valide) >0:
                navi_valide.sort()
                risultato[porto] = navi_valide
        return risultato

    # R4: Temperatura
    def get_temp_increase(self, start_port: str, end_port: str) -> Optional[float]:
        if start_port not in self._diz_route:
            return None
        
        for destinazione, delta_t in self._diz_route[start_port]:
            if destinazione == end_port:
                return delta_t

    # R5: Valutazione del carico
    def get_ship_value(self, ship_id: int, port: str, start_port: str = None) -> float:
        pass

    def get_best_deal(self, ship_id: int) -> float:
        pass

