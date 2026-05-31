import json
import random
import time

SECRET_KEY = 0x42

def xor_encrypt_decrypt(data, key=SECRET_KEY):
    return ''.join(chr(ord(c) ^ key) for c in data)

class AsanPardakht:
    def __init__(self, data_file='accounts.json'):
        self.data_file = data_file
        self.accounts = {}
        self.dynamic_passwords = {}  # Stores dynamic passwords and their expiration times
        self.load_accounts()

    def load_accounts(self):
        try:
            with open(self.data_file, 'r') as file:
                self.accounts = json.load(file)
        except FileNotFoundError:
            self.accounts = {}

    def save_accounts(self):
        with open(self.data_file, 'w') as file:
            json.dump(self.accounts, file, indent=4)

    def generate_dynamic_password(self, card_number):
        """Generates a dynamic password."""
        if card_number in self.accounts:
            dynamic_password = ''.join(random.choices('0123456789', k=6))
            self.dynamic_passwords[card_number] = (dynamic_password, time.time() + 120)  # Passwort valid for 2 Minutes
            print(f"Dynamic Password for {card_number}: {dynamic_password} (valid for 2 Minutes)")
        else:
            print("Bankcardnnumber not found.")

    def validate_dynamic_password(self, card_number, dynamic_password):
        """Validates the dynamic password."""
        if (card_number in self.dynamic_passwords and
            self.dynamic_passwords[card_number][0] == dynamic_password and
            time.time() < self.dynamic_passwords[card_number][1]):
            return True
        else:
            print("Invalid or expired dynamic password.")
            return False

    def register_card(self):
        name = input("Name: ")
        card_number = input("Bankcardnnumber: ")
        pin = input("PIN: ")
        encrypted_pin = xor_encrypt_decrypt(pin)
        phone_number = input("phonenumber: ")
        if card_number in self.accounts:
            print("Card already registered.")
            return
        self.accounts[card_number] = {
            "name": name,
            "pin": encrypted_pin,
            "phone_number": phone_number,
            "balance": 100000,
            "charge_balance": 0
        }
        self.save_accounts()
        print("Bank card registered successfully.")

    def charge_account(self):
        card_number = input("Bankcardnnumber: ")
        dynamic_password = input("Dynamic Password: ")
        if self.validate_dynamic_password(card_number, dynamic_password):
            amount = int(input("Top-up amount: "))
            if card_number in self.accounts:
                self.accounts[card_number]["balance"] += amount
                self.save_accounts()
                print(f"{amount} IRR charged successfully.")
            else:
                print("Account not found.")

    def show_balance(self):
        card_number = input("Bankcardnnumber: ")
        dynamic_password = input("Dynamic Password: ")
        if self.validate_dynamic_password(card_number, dynamic_password):
            if card_number in self.accounts:
                print(f"credit {self.accounts[card_number]['balance']} IRR")
            else:
                print("Account not found.")

    def transfer_money(self):
        sender_card = input("your Bankcardnnumber: ")
        dynamic_password = input("Dynamic Password: ")
        if self.validate_dynamic_password(sender_card, dynamic_password):
            receiver_card = input("bank card number of the recipient: ")
            if receiver_card in self.accounts and sender_card in self.accounts:
                amount = int(input("Transfer amount: "))
                if self.accounts[sender_card]["balance"] >= amount:
                    self.accounts[sender_card]["balance"] -= amount
                    self.accounts[receiver_card]["balance"] += amount
                    self.save_accounts()
                    print(f"{amount} IRR successfully transferred.")
                else:
                    print("Not enough credit.")
            else:
                print("Recipient account not found.")

    def main_menu(self):
        while True:
            try:
                print("\nAsan Pardakht main menu:")
                choice = input("1. Registration of a bank card\n"
                                "2. Top up credit\n"
                                "3. View account balance\n"
                                "4. Cash transfer\n"
                                "5. Generate a dynamic password\n"
                                "6. Exit\n"
                                "Choose an action: ")
                if choice == '1':
                    self.register_card()
                elif choice == '2':
                    self.charge_account()
                elif choice == '3':
                    self.show_balance()
                elif choice == '4':
                    self.transfer_money()
                elif choice == '5':
                    card_number = input("Bankcardnumber: ")
                    self.generate_dynamic_password(card_number)
                elif choice == '6':
                    print("Application is terminated.")
                    break
                else:
                    print("Invalid entry, try again.")
            except KeyboardInterrupt:
                print("\nProgram was stopped by the user.")
                break


if __name__ == "__main__":
    app = AsanPardakht()
    app.main_menu()
