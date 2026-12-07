class ClockTime:
    def __init__(self, hours, minutes):
        if not self.is_valid(hours, minutes):
            raise ValueError("Некорректное время")
        self.hours = hours
        self.minutes = minutes

    @staticmethod
    def is_valid(hours, minutes):
        return (type(hours) is int and type(minutes) is int and 0 <= hours <= 23 and 0 <= minutes <= 59)

    def add_minutes(self, amount):
        if type(amount) is not int or amount < 0: 
            raise ValueError("нельзя сдвигать время на отрицательное или нецелое число")
        else:
            hours = amount // 60
            minutes = amount % 60
            self.minutes += minutes
            if self.minutes > 59:
                self.minutes -= 60
                hours += 1
            self.hours = (self.hours + hours) % 24

    def to_string(self):
        return (f"{self.hours:02d}:{self.minutes:02d}")

    def __str__(self):
        return self.to_string()


print(ClockTime.is_valid(23, 50))
print(ClockTime.is_valid(24, 0))
time = ClockTime(23, 50)
time.add_minutes(25)
print(time.to_string())
        