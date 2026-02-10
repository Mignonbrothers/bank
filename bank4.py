import bankmain
import bank1

def show_all_acc_info(acc_list):
    if not acc_list:
        print("개설된 계좌가 없습니다.")
        return

    for acc in acc_list:
        acc.show_info()
