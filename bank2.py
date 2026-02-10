def deposit_money(acc_list):
    print("[입  금]")
    try:
        acc_id = int(input("계좌ID: "))
        money = int(input("입금액: "))
    except ValueError:
        print("\n입력 형식이 올바르지 않습니다.\n")
        return

    for acc in acc_list:
        if acc.get_acc_id() == acc_id:
            acc.deposit(money)
            print("입금완료\n")
            return
    print("유효하지 않은 ID 입니다.\n")


