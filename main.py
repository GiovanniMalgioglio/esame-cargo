from cargo_manager import CargoManager
from elements import Good

def main():
    manager = CargoManager()

    print("=== R1: Merci e porti ===")
    # Aggiungo merci
    apple = manager.add_good("Apple", 2.0, 5, 8)   # 2€/kg, cooling=5, quality=8
    beef = manager.add_good("Beef", 10.0, 8, 9)
    fish = manager.add_good("Fish", 12.0, 9, 7)

    print(apple)   # Apple 2.0 5 8
    print(beef)    # Beef 10.0 8 9
    print(fish)    # Fish 12.0 9 7

    # Funzioni di valutazione del prezzo: base_price - perdita
    def value_port1(good: Good, deltaT: float) -> float:
        return max(0, good.base_price - 0.5 * deltaT)

    def value_port2(good: Good, deltaT: float) -> float:
        return max(0, good.base_price - 1.0 * deltaT)

    manager.add_port("Genoa", value_port1)
    manager.add_port("Naples", value_port2)

    print(manager.get_ports())  # ['Genoa', 'Naples']

    print("\n=== R2: Rotte marittime ===")
    # Rotta unidirezionale Genoa -> Naples
    manager.add_route("Genoa", "Naples", 5.0)

    print(manager.get_reachable("Genoa"))   # ['Naples']
    print(manager.get_reachable("Naples"))  # []

    # Domanda merci nei porti
    manager.add_port_demand("Genoa", apple, beef)
    manager.add_port_demand("Naples", beef, fish)

    # print("\n=== R3: Navi cargo ===")
    # # Navi con container
    # manager.add_ship(101, 100, apple, beef)   # 100 kg totali
    # manager.add_ship(102, 80, fish)

    # print(manager.get_ships_for_ports())
    # # Atteso: {'Genoa': [101], 'Naples': [101, 102]}

    print("\n=== R4: Temperatura ===")
    print(manager.get_temp_increase("Genoa", "Naples"))   # 5.0
    print(manager.get_temp_increase("Naples", "Genoa"))   # None
"""
    print("\n=== R5: Valutazione carico ===")
    # Valore di una nave per un porto
    value_101_genoa = manager.get_ship_value(101, "Genoa")
    print("Valore nave 101 a Genoa:", value_101_genoa)

    value_101_naples = manager.get_ship_value(101, "Naples", "Genoa")
    print("Valore nave 101 a Naples (partendo da Genoa):", value_101_naples)

    best_deal_101 = manager.get_best_deal(101)
    print("Miglior porto per nave 101:", best_deal_101)
"""



if __name__ == "__main__":
    main()
