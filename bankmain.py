import bank1, bank2, bank3, bank4

class Account:
    def __init__(self, acc_id, balance, name):
        self._acc_id = acc_id
        self._balance = balance
        self._name = name

    def get_acc_id(self):
        return self._acc_id

    def deposit(self, money):
        self._balance += money

    def withdraw(self, money):
        if self._balance < money:
            return 0
        self._balance -= money
        return money

    def show_info(self):
        print(f"계좌ID: {self._acc_id}")
        print(f"이름: {self._name}")
        print(f"잔액: {self._balance}\n")

test = []

def show_menu():
    print("-----Menu-----")
    print("1. 계좌개설")
    print("2. 입금")
    print("3. 출금")
    print("4. 계좌번호 전체 출력")
    print("5. 프로그램 종료")

def main():
    MAKE, DEPOSIT, WITHDRAW, INQUIRE, EXIT = 1, 2, 3, 4, 5
    while True:
        try:
            show_menu()
            choice = int(input("선택(1~5까지의 숫자만 입력) : "))
        except ValueError:
            print("\n잘못된 선택\n")
            continue
        print()

        if choice == MAKE:
            data = bank1.make_account()

            if data:
                new_acc = Account(data[0], data[1], data[2])
                test.append(new_acc)

        elif choice == DEPOSIT:
            bank2.deposit_money(test)

        elif choice == WITHDRAW:
            bank3.withdraw_money(test)

        elif choice == INQUIRE:
            bank4.show_all_acc_info(test)

        elif choice == EXIT:
            break

        else:
            print("잘못된 선택\n")

if __name__ == "__main__":
    main()