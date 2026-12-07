class Item:
    def __init__(self, item_id, name, weight):
        if weight <= 0: raise ValueError("вес не может быть неположительным")
        self.item_id = item_id
        self.name = name
        self.weight = weight

class Inventory:
    def __init__(self, capacity):
        if capacity <= 0: raise ValueError("вместимость не может быть неположительной")
        self._capacity = capacity
        self.items = []
        self._total_weight = 0

    @property
    def capacity(self):
        return self._capacity

    @property
    def total_weight(self):
        return self._total_weight

    def add(self, item):
        for thing in self.items:
            if thing.item_id == item.item_id:
                raise ValueError("этот предмет уже в рюкзаке")
        if self.capacity < self.total_weight + item.weight:
            raise ValueError("не вмещается")
        self.items.append(item)
        self._total_weight += item.weight
    
    def remove(self, item_id):
        for thing in self.items:
            if thing.item_id == item_id:
                self.items.remove(thing)
                self._total_weight -= thing.weight
                return thing
        raise ValueError("такого предмета в рюкзаке нет")

class Hero:
    def __init__(self, name, capacity):
        self.name = name
        self.inventory = Inventory(capacity)

    def pick_up(self, item):
        self.inventory.add(item)

    def drop(self, item_id):
        return self.inventory.remove(item_id)

hero = Hero("Следопыт", 10)
rope = Item("I1", "Верёвка", 3)
hero.pick_up(rope)
print(hero.inventory.total_weight)
dropped_item = hero.drop("I1") # возвращает объект класса Item
print(hero.inventory.total_weight)
    