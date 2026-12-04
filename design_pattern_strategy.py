from abc import ABC, abstractmethod

class Payment(ABC):
    @abstractmethod
    def pay(self):
        pass

class CreditCardPayment(Payment):
    def __init__(self, card_number, amount):
        self.card_number = card_number
        self.amount = amount

    def pay(self):
        print(f"\n============Paid with Credit Card============\nCard Number = {self.card_number} \
                \nAmount = {self.amount}")

class UPIPayment(Payment):        
    def __init__(self, upi_id, amount):
        self.upi_id = upi_id
        self.amount = amount

    def pay(self):
        print(f"\n============Paid with UPI============\nUPI ID = {self.upi_id} \
                \nAmount = {self.amount}")
        
class CartCheckout:
    payment_methods = {
        "1" : CreditCardPayment,
        "2" : UPIPayment
    }

    def __init__(self, payment_option, payment_id, amount):
        self.payment_strategy = self.payment_methods[payment_option]
        self.payment_id = payment_id
        self.amount = amount

    def complete_payment(self):
        payment_obj = self.payment_strategy(self.payment_id, self.amount)
        payment_obj.pay()

if __name__ == "__main__":
    choice = input("Enter 1 for Credit Card, Enter 2 for UPI : ")
    if choice == "1":
        payment_id = input("Enter Credit Card Number : ")
    elif choice == "2":
        payment_id = input("Enter UPI ID : ")
    amount = input("Enter amount : ")
    payment_obj = CartCheckout(choice, payment_id, amount)
    payment_obj.complete_payment()
