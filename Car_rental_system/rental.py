class Rental:
    def __init__(self, username, car_id, rent_days, rent_date, return_date=None, total_amount=0, penalty_applied=False):
        self.username = username
        self.car_id = car_id
        self.rent_days = rent_days
        self.rent_date = rent_date
        self.return_date = return_date
        self.total_amount = total_amount
        self.penalty_applied = penalty_applied

    def to_dict(self):
        return {
            "username": self.username,
            "car_id": self.car_id,
            "rent_days": self.rent_days,
            "rent_date": self.rent_date,
            "return_date": self.return_date,
            "total_amount": self.total_amount,
            "penalty_applied": self.penalty_applied
        }

    @staticmethod
    def from_dict(data):
        return Rental(
            username=data["username"],
            car_id=data["car_id"],
            rent_days=data["rent_days"],
            rent_date=data["rent_date"],
            return_date=data.get("return_date"),
            total_amount=data.get("total_amount", 0),
            penalty_applied=data.get("penalty_applied", False)
        )