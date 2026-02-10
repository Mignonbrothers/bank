


def make_account():

    print("[계좌개설]")
    try:
        acc_id = int(input("계좌ID:(숫자로 입력) "))
        name = input("이름: ")
        balance = int(input("입금액: "))
        print()
        return [acc_id, balance, name]
    except ValueError:
        print("\n입력 형식이 올바르지 않습니다.\n")
        return
