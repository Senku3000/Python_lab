class item_not_available(Exception): 
    pass
class insufficient_stock(Exception): 
    pass
class below_reorder_level(Exception): 
    pass

class GroceryStore:
    items = {}
    def __init__(self, id, name, rate, stock, reorder):
        self.id = id
        self.name = name
        self.rate = rate
        self.stock = stock
        self.reorder = reorder

    @classmethod
    def sellItem(cls, name, qty):
        if name not in cls.items:
            raise item_not_available("Item is not available")
        item = cls.items[name]
        if item.stock < qty:
            raise insufficient_stock("Insufficient stock")
        item.stock -= qty
        if item.stock < item.reorder:
            item.stock += int(item.stock * 0.5)
            raise below_reorder_level("Item  below reorder level")
    @classmethod
    def showDetails(cls, name=None):
        #overload type thingy, python doesn't have overloading support
        if name:
            if name in cls.items:
                cls.items[name].show()
        else:
            for item in cls.items.values():
                item.show()

class StationeryItems(GroceryStore):
    def __init__(self, id, name, rate, stock, reorder, brand):
        super().__init__(id, name, rate, stock, reorder)
        self.brand = brand

    @classmethod
    def addNewItem(cls, id, name, rate, stock, reorder, brand):
        if rate >= 0 and stock > reorder:
            cls.items[name] = cls(id, name, rate, stock, reorder, brand)

    def show(self):
        print(f"{self.id}, {self.name}, {self.rate}, {self.stock}, {self.reorder}, {self.brand}")

class SoftDrinks(GroceryStore):
    def __init__(self, id, name, rate, stock, reorder, manufacturer):
        super().__init__(id, name, rate, stock, reorder)
        self.manufacturer = manufacturer

    @classmethod
    def addNewItem(cls, id, name, rate, stock, reorder, manufacturer):
        if rate >= 0 and stock > reorder:
            cls.items[name] = cls(id, name, rate, stock, reorder, manufacturer)

    def show(self):
        print(f"{self.id}, {self.name}, {self.rate}, {self.stock}, {self.reorder}, {self.manufacturer}")


while True:
    print("\n1. Add stationery \n2. Add drink \n3. Sell \n4. Show all \n5. Show one \n6. Exit")
    opt = input("Choice: ")
    if opt == '1':
        id = input("ID: ")
        name = input("Name: ")
        rate =  float(input("Rate: "))
        stock = int(input("Stock: "))
        reorder = int(input("Reorder: "))
        brand = input("Brand: ")
        StationeryItems.addNewItem(id, name, rate, stock, reorder, brand)
    elif opt == '2':
        id = input("ID: ")
        name = input("Name: ")
        rate =  float(input("Rate: "))
        stock = int(input("Stock: "))
        reorder = int(input("Reorder: "))
        manufacturer = input("manufacturer: ")
        SoftDrinks.addNewItem(id, name, rate, stock, reorder, manufacturer)
    elif opt == '3':
        try:
            GroceryStore.sellItem(input("Name: "), int(input("Qty: ")))
        except Exception as e:
            print(e)
    elif opt == '4':
        GroceryStore.showDetails()
    elif opt == '5':
        GroceryStore.showDetails(input("Name: "))
    elif opt == '6':
        break