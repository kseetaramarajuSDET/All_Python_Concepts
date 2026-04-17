from All_UseCase_Problems.Smart_Bank_Account.BankAccount import BankAccount, InSufficientBalanceException


class MainClass:
    account = BankAccount(balance=100)

    def handle_transaction(self, account, transaction_type, amount=0):

        match transaction_type:
            case "deposit":
                account.deposit(amount)
            case "withdraw":
                try:
                    account.withdraw(amount)
                except InSufficientBalanceException as ex:
                    print(ex)
            case "viewBalance":
                account.ViewBalance()
            case _:
                print(f" Inavlid Transaction Type {transaction_type}")


main = MainClass()
# main.handle_transaction(account=main.account, transaction_type="deposit", amount=100)
# main.handle_transaction(account=main.account, transaction_type="withdraw", amount=100)
# main.handle_transaction(account=main.account, transaction_type="viewBalance")
# main.handle_transaction(account=main.account, transaction_type="deposit", amount=-20)
# main.handle_transaction(account=main.account, transaction_type="withdraw", amount=200000)
