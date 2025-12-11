class vehicle:
    def __init__(self,cap):
        self.cap=cap
    def fare(self):
        self.cap*100
        return self.cap*100
class bus(vehicle):
    def __init__(self):
        super().__init__(cap=50)
    def fare(self):
        base_fare=super().fare()
        m_charge=base_fare*0.1
        final_fare=base_fare+m_charge
        return final_fare

my_bus=bus()
total_fare=my_bus.fare
print("capacity:",my_bus.cap)
print("the Fare is:",5500)