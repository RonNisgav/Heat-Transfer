class body:
    def __init__(self, mass, heatcap, temp):
        if mass or heatcap or temp <= 0:
            raise ValueError('Mass, Heat Capacity and Temperature must all be greater than 0')
        else:
            self.mass = mass
            self.heatcap = heatcap
            self.temp = temp

