# Custom Exception
class PhysicsConstraintError(Exception):
    pass


# RollingStock class
class RollingStock:
    def __init__(self, id_str, weight):
        self.id_str = id_str
        self.weight = weight


# Locomotive class
class Locomotive(RollingStock):
    def __init__(self, id_str, weight, pull_capacity, fuel_rate):
        super().__init__(id_str, weight)
        self.pull_capacity = pull_capacity
        self.fuel_rate = fuel_rate


# FreightCar class
class FreightCar(RollingStock):
    def __init__(self, id_str, empty_weight, cargo_weight, destination):
        super().__init__(id_str, empty_weight)
        self.cargo_weight = cargo_weight
        self.destination = destination

    @property
    def total_weight(self):
        return self.weight + self.cargo_weight


# Train class
class Train:
    def __init__(self):
        self.stock_list = []

    # couple
    def couple(self, stock):
        self.stock_list.append(stock)

    # uncouple
    def uncouple(self, stock_id):
        for stock in self.stock_list:
            if stock.id_str == stock_id:
                self.stock_list.remove(stock)
                return stock
        return None

    # get total weight
    def get_total_weight(self):
        total = 0
        for stock in self.stock_list:
            if isinstance(stock, FreightCar):
                total += stock.total_weight
            else:
                total += stock.weight
        return total
    
    # get total pull
    def get_total_pull(self):
        total = 0
        for stock in self.stock_list:
            if isinstance(stock, Locomotive):
                total += stock.pull_capacity
        return total
    
    # validate physics
    def validate_physics(self):
        if self.get_total_weight() > self.get_total_pull():
            raise PhysicsConstraintError(
                f"Total weight {self.get_total_weight()} exceeds "
                f"pull capacity {self.get_total_pull()}"
            )


# Railway Network class
class RailwayNetwork:
    def __init__(self):
        self.graph = {}

    # add link
    def add_link(self, station_A, station_B, distance):
        if station_A not in self.graph:
            self.graph[station_A] = {}
        if station_B not in self.graph:
            self.graph[station_B] = {}
        self.graph[station_A][station_B] = distance
        self.graph[station_B][station_A] = distance

    # get distance
    def get_distance(self, station_A, station_B):
        return self.graph[station_A][station_B]


# Simulation Engine
def run_delivery_schedule(train, network, route_list):
    total_fuel = 0.0

    for i in range(len(route_list) - 1):
        current_station = route_list[i]
        next_station = route_list[i + 1]

        # Uncouple freight cars destined for current station
        cars_to_uncouple = []
        for stock in train.stock_list:
            if isinstance(stock, FreightCar) and stock.destination == current_station:
                cars_to_uncouple.append(stock.id_str)
        for stock_id in cars_to_uncouple:
            train.uncouple(stock_id)

        # Validate physics before departing
        train.validate_physics()

        # Calculate average fuel rate of locomotives
        locomotives = [s for s in train.stock_list if isinstance(s, Locomotive)]
        avg_fuel_rate = sum(l.fuel_rate for l in locomotives) / len(locomotives)

        # Calculate fuel for this leg
        distance = network.get_distance(current_station, next_station)
        fuel = train.get_total_weight() * distance * avg_fuel_rate
        total_fuel += fuel

    # Uncouple at final station
    final_station = route_list[-1]
    cars_to_uncouple = []
    for stock in train.stock_list:
        if isinstance(stock, FreightCar) and stock.destination == final_station:
            cars_to_uncouple.append(stock.id_str)
    for stock_id in cars_to_uncouple:
        train.uncouple(stock_id)

    return total_fuel

# Testing
# net = RailwayNetwork ()
# net . add_link (" Delhi ", " Kanpur ", 400)
# net . add_link (" Kanpur ", " Prayagraj ", 200)
# train = Train ()
# train . couple ( Locomotive ("L1", weight =100 , pull_capacity =500 , fuel_rate =0.01)
# )
# train . couple ( FreightCar ("C1", empty_weight =20 , cargo_weight =80 , destination =
# " Kanpur ") )
# train . couple ( FreightCar ("C2", empty_weight =20 , cargo_weight =180 , destination
# =" Prayagraj ") )

# total_fuel = run_delivery_schedule ( train , net , [" Delhi ", " Kanpur ", " Prayagraj "])
# print ( total_fuel )