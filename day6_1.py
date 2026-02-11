class Payment:
    def pay(self, amount):
        print(f"Processing payment of ₹{amount}...")


class GooglePay(Payment):
    def pay(self, amount):
        print(f"Payment of ₹{amount} completed using Google Pay.")


class PhonePe(Payment):
    def pay(self, amount):
        print(f"Payment of ₹{amount} completed using PhonePe.")


class CreditCard(Payment):
    def pay(self, amount):
        print(f"Payment of ₹{amount} completed using Credit Card.")

payment1 = GooglePay()
payment2 = PhonePe()
payment3 = CreditCard()

payment1.pay(1000)
payment2.pay(2000)
payment3.pay(5000)
