class Car:
    def __init__(self, car_id, brand, model, price_per_day, is_available=True):
        self.car_id = car_id          # string, unique car identifier
        self.brand = brand            # string, e.g., "Toyota"
        self.model = model            # string, e.g., "Corolla"
        self.price_per_day = price_per_day  # int or float, rental price per day
        self.is_available = is_available      # bool, True if available

    def to_dict(self):
        return {
            "car_id": self.car_id,
            "brand": self.brand,
            "model": self.model,
            "price_per_day": self.price_per_day,
            "is_available": self.is_available
        }

    @staticmethod
    def from_dict(data):
        return Car(
            car_id=data.get("car_id"),
            brand=data.get("brand"),
            model=data.get("model"),
            price_per_day=data.get("price_per_day"),
            is_available=data.get("is_available", True)
        )
