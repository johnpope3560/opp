class smartphone:
    def _init__(self, brand, model, price):
        self, brand = brand
        self, model = model
        self,battery_level = battery_level
        def charge(self, amount):
            self, battery_level = min(100, self, battery_level + amount)
            return f"{self,brand}{self,model}is now at{self,battery_level}% battery."
        def call(self, contact):
            if self.battery_level <10:
                self.battery_level -= 10
                return f"calling{contact}from{self,brand}{self,model}"
            return "battery too low to make a call."
        phone1 = smartphone("Apple", "iphone 15", 50)
        phone2 = smartphone("samsung", "galaxy s25", 45)
        print(phone1.charge(30))
        print(phone2.call("Alice"))