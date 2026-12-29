# კლასი Cart ინახავს პროდუქტებს და ითვლის ჯამს
class Cart:

    def __init__(self):
        # ცარიელი ლექსიკონი: სახელი -> ფასი
        self.items = {}

    # ამატებს პროდუქტს კალათაში
    def add(self, name, price):
        self.items[name] = price

    # აბრუნებს ყველა ფასის ჯამს
    def total(self):
        return sum(self.items.values())


# კლასი Delivery პასუხისმგებელია მიწოდებაზე
class Delivery:
    # მიწოდების ფასი, საერთოა ყველა შეკვეთისთვის
    price = 5

    def __init__(self, address):
        # ინახავს, სად უნდა გაიგზავნოს შეკვეთა
        self.address = address

    # ბეჭდავს შეტყობინებას გაგზავნის შესახებ
    def deliver(self):
        print(f"შეკვეთა გაიგზავნება მისამართზე: {self.address}")


# კლასი Order აერთიანებს კალათასა და მიწოდებას
class Order:
    def __init__(self, address):
        # კომპოზიცია 1: შეკვეთა თავად ქმნის თავის კალათას
        self.cart = Cart()
        # კომპოზიცია 2: შეკვეთა თავად ქმნის თავის მიწოდებას
        self.delivery = Delivery(address)

    # შეკვეთის გაფორმება
    def checkout(self):
        # თუ კალათა ცარიელია, შეკვეთა არ ფორმდება
        if not self.cart.items:
            print("კალათა ცარიელია")
            return

        # საბოლოო თანხა = პროდუქტების ჯამი + მიწოდების ფასი
        amount = self.cart.total() + self.delivery.price
        print(f"გადასახდელია: {amount} ლარი")

        # Order მიწოდების საქმეს Delivery ობიექტს გადასცემს
        self.delivery.deliver()


order = Order("თბილისი, რუსთაველის 1")
# ვამატებთ პროდუქტებს
order.cart.add("წიგნი", 20)
order.cart.add("რვეული", 3)
# ვაფორმებთ შეკვეთას
order.checkout()