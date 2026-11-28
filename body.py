class Body:
    def __init__(self, mass, heatcap, temp):
        if mass <= 0 or heatcap <=0  or temp < 0:
            raise ValueError('Mass, Heat Capacity and Temperature must all be greater than 0')
        else:
            self.mass = mass
            self.heatcap = heatcap
            self.temp = temp

    def add_heat(self, heat):
        dT = heat/ (self.mass * self.heatcap)
        self.temp = self.temp + dT
        return self.temp





if __name__ == '__main__':
    body = Body(100,0.15,200)
    print(body.add_heat(20))
    print(body.add_heat(-40))