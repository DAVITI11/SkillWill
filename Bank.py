from abc import ABC, abstractmethod

class HistoryMixin:   # HistoryMixin-ის საშუალებით ოპერაციების ისტორიას ვინახავთ
    def log(self, text):
        self.history.append(text)

class FreezeMixin:    # FreezeMixin-ის საშუალებით იბლოკება ანგარიში
    frozen = False

    def freeze(self):
        self.frozen = True
        self.history.append("ანგარიში დაიბლოკა")

""" 
 ენკაფსულაცია: __balance დამალულია გარედან მხოლოდ იკითხება
 იცვლება მხოლოდ მეთოდებით, რომლებიც წესებს ამოწმებენ.
 მრავლობითი მემკვიდრეობა: Account იღებს ორი მიქსინის შესაძლებლობებს.
 რატომ: ისტორია და დაბლოკვა დამოუკიდებელი ფუნქციებია და სხვა კლასშიც გამოდგება.
"""
class Account(HistoryMixin, FreezeMixin, ABC):

    def __init__(self, owner, balance=0):
        self.owner = owner
        self.__balance = balance
        self.history = []

    @property
    def balance(self):
        return self.__balance

    def check(self, amount):
        if self.frozen:  # ვამოწმებთ ანგარიში დაბლოკილი ხომ არ არის
            raise ValueError("ანგარიში დაბლოკილია")
        if amount <= 0:
            raise ValueError("თანხა უნდა იყოს დადებითი")

    def deposit(self, amount):
        self.check(amount)  # ვამოწმებთ ანგარიში დაბლოკილია თუ თანხა არ არის დადებითი
        self.__balance += amount
        self.log(f"თანხის შეტანა: {amount}")

    def withdraw(self, amount):
        self.check(amount)  # ვამოწმებთ ანგარიში დაბლოკილია თუ თანხა არ არის დადებითი
        if self.__balance - amount < self.min_balance():  # საკმარისია თუ არა თანხა
            raise ValueError("არასაკმარისი თანხა ანგარიშზე")
        self.__balance -= amount
        self.log(f"თანხის გატანა: {amount}")

    def transfer(self, other, amount):
        other.check(amount)  # ჯერ მიმღებს ვამოწმებთ
        self.withdraw(amount)
        other.deposit(amount)

    @abstractmethod
    def min_balance(self):  # min_balance-ის აღწერა ევალებათ შვილობილ კლასებს
        pass

# იერარქიული მემკვიდრეობა: ორი შვილი ერთი მშობლისგან.
# რატომ: საერთო ლოგიკა ერთხელ იწერება განსხვავდება მხოლოდ მინიმალური ნაშთი.
class SavingsAccount(Account):
    def min_balance(self):
        return 100

class CheckingAccount(Account):
    def min_balance(self):
        return -100

# ტესტები
def fails(func, *args):
    try:
        func(*args)
    except ValueError:
        return True
    return False

nino = SavingsAccount("ნინო", 1000)
gio = CheckingAccount("გიორგი", 200)

nino.transfer(gio, 300)
assert (nino.balance, gio.balance) == (700, 500)
assert fails(nino.withdraw, 601)     # მინიმალური ნაშთი
assert fails(gio.withdraw, 1001)     # ოვერდრაფტის ლიმიტი
assert fails(gio.deposit, -5)        # უარყოფითი თანხა
nino.transfer(gio, 100)
nino.deposit(100)

ana = SavingsAccount("ანა", 200)
ana.withdraw(100)                    # ზუსტად მინიმუმამდე გატანა შეიძლება
assert ana.balance == 100

gio.freeze()
assert fails(gio.deposit, 10)        # დაბლოკილ ანგარიშზე შეტანა
assert fails(nino.transfer, gio, 10) and nino.balance == 700

print("nino's history:", nino.history)
print("gio's history:", gio.history)
print("ana's history:", ana.history)
"""
შედეგი :

nino's history: ['თანხის გატანა: 300', 'თანხის გატანა: 100', 'თანხის შეტანა: 100']
gio's history: ['თანხის შეტანა: 300', 'თანხის შეტანა: 100', 'ანგარიში დაიბლოკა']
ana's history: ['თანხის გატანა: 100']

"""