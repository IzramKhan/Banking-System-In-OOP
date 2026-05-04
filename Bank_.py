import random
import string
import time
  
class User:
    def __init__(self, user_id, name, email):
        self.user_id = user_id
        self.name = name
        self.email = email

    def __repr__(self):
        return f'ID: {self.user_id}. Name: {self.name.title():<13}. Email: {self.email}'
    
class Account:
    def __init__(self, acc_id, owner, balance=0, transactions=None, is_frozen=False, acc_type='regular'):
        self.acc_id = acc_id
        self.owner = owner
        self.balance = balance
        self.is_frozen = is_frozen
        self.acc_type = acc_type
        self.transactions = transactions if transactions else []

    def deposit(self, amount):
        if self.is_frozen:
            print(Messages.acc_is_frozen)
            return False
        self.balance += amount
        transaction = Transaction('deposit', amount)
        self.transactions.append(transaction)
        print(Messages.deposit_success)
        return True

    def withdraw(self, amount):
        if self.is_frozen:
            print(Messages.acc_is_frozen)
            return False
        if amount > self.balance:
            print(Messages.less_balance)
            return False
        self.balance -= amount
        transaction = Transaction('withdraw', amount)
        self.transactions.append(transaction)
        print(Messages.wd_succes)
        return True

    def transfer(self, target_acc, amount):
        if self.is_frozen:
            print(Messages.acc_is_frozen)
            return False
        if target_acc.is_frozen:
            print(Messages.rev_acc_is_frozen)
            return False
        if amount > self.balance:
            print(Messages.less_balance)
            return False
        self.balance -= amount
        target_acc.balance += amount
        transaction = Transaction('transfer', amount, target_acc.owner.title())
        rec_transaction = Transaction('received', amount, self.owner.title())
        target_acc.transactions.append(rec_transaction)
        self.transactions.append(transaction)
        print(Messages.trans_success)
        return True

    def freeze(self):
        if self.is_frozen:
            print(Messages.already_frozen)
            return False
        self.is_frozen = True
        print(Messages.acc_frozen)
        return True

    def unfreeze(self):
        if not self.is_frozen:
            print(Messages.already_unfrozen)
            return False
        self.is_frozen = False
        print(Messages.acc_unfrozen)
        return True
    
    def show_transaction_history(self):
        for transaction in self.transactions:
            print(transaction)

    def get_balance(self):
        return f'\nBALNACE: ${self.balance}'
    
    def __repr__(self):
        return f'ID: {self.acc_id}. Owner: {self.owner.title():<14}. Type: {self.acc_type.title()}. Balance: ${self.balance}. Frozen: {self.is_frozen}'

class SavingsAccount(Account):
    def __init__(self, acc_id, owner, is_frozen=False, balance=0, type_='savings', interest=5):
        super().__init__(acc_id, owner, is_frozen=is_frozen, balance=balance,)
        self.type_ = type_
        self.interest = interest

    def apply_interest(self):
        if self.is_frozen:
            print(Messages.acc_is_frozen)
            return False
        if self.balance == 0:
            print(Messages.zero_balance)
            return False
        self.balance += self.balance * (self.interest / 100)
        print(Messages.interest_applied)
        return self.balance
    
    def __repr__(self):
        return f'ID: {self.acc_id}. Owner: {self.owner.title():<14}. Type: {self.type_.title()}. Balance: ${self.balance}. Frozen: {self.is_frozen}'
    
class CurrentAccount(Account):
    def __init__(self, acc_id, owner, is_frozen=False, balance=0, overdraft_lim=1000, type_='current'):
        super().__init__(acc_id, owner, balance=balance, is_frozen=is_frozen)  # ✅
        self.overdraft_lim = overdraft_lim
        self.type_ = type_

    def withdraw(self, amount):
        if self.is_frozen:
            print(Messages.acc_is_frozen)
            return False
        if self.balance - amount < -self.overdraft_lim:
            print(Messages.zero_balance)
            return False
        self.balance -= amount
        print(Messages.wd_succes)
        return True

    def __repr__(self):
        return f'ID: {self.acc_id}. Owner: {self.owner.title():<14}. Type: {self.type_.title()}. Balance: ${self.balance}. Frozen {self.is_frozen}'

class Transaction:
    def __init__(self, type, amount, to=None, from_=None):
        self.type = type
        self.amount = amount
        self.to = to
        self.from_ = from_ 

    def __str__(self):
        label = {'received': '| From:', 'transfer': '| To:'}.get(self.type, '')
        name = self.to or self.from_ or ''
        return f'| Type: {self.type:<8} | Amount: ${self.amount:<6} {label:<8} {name}'

class Bank:
    def __init__(self, users=None, accounts=None):
        self.users = users if users else []
        self.accounts = accounts if accounts else []

    def add_user(self, user_id, name, email):
        
        for user in self.users:
            if user.name == name:
                print(Messages.name_exists)
                return False
            elif user.email == email:
                print(Messages.email_exists)
                return False
        
        user = User(user_id, name, email)
        self.users.append(user)
        print(Messages.user_added)
        return user
    
    def create_account(self, acc_id, owner, acc_type='regular'):
        if not self.users:
            print(Messages.no_users)
            return False
        if acc_type == 'savings':
            account = SavingsAccount(acc_id, owner)
        elif acc_type == 'current':
            account = CurrentAccount(acc_id, owner)
        else:
            account = Account(acc_id, owner)
        self.accounts.append(account)
        print(Messages.acc_created)
        return True
        
            
    def find_account(self, acc_id):
        for account in self.accounts:
            if account.acc_id == acc_id:
                return account
            
    def close_account(self, account):
        if not self.accounts:
            print(Messages.no_accounts)
            return False
        if account.balance != 0:
            print(Messages.not_closed)
            return False
        if account.is_frozen:
            print(Messages.acc_frozen)
            return False
        self.accounts.remove(account)
        print(Messages.acc_closed)
        return True

    def show_bank(self):
        if not self.users:
            print(Messages.no_users)
            return False
        print('\n|------------------- USERS -------------------|\n')
        for user in self.users:
            print(user)
        if not self.accounts:
            print(Messages.no_accounts)
            return False
        print('\n|------------------- ACCOUNTS -------------------|\n')
        for account in self.accounts:
            print(account)

class Messages:
    user_added = '\n✅ User added successfully!'
    acc_created = '\n✅ Account created successfully!'
    deposit_success = '\n✅ Amount deposited successfully!'
    wd_succes = '\n✅ Amount withdrawed successfully!'
    trans_success = '\n✅ Amount transfered successfully!'
    interest_applied = '\n✅ Interest applied successfully!'
    acc_frozen = '\n✅ Account FROZEN!'
    acc_unfrozen = '\n✅ Account UNFROZEN!'
    acc_closed = '\n✅ Account closed successfully!'
    action_stoped = '\n✅ Action was stopped!'
    
    name_exists = '\n❌ User with same name already exists!'
    email_exists = '\n❌ User with same email already exists!'
    not_exists = '\n❌ Account with provided ID does not exists!'
    less_balance = '\n❌ Provided amount is more than current balance!'
    acc_is_frozen = '\n❌ Account is FROZEN!'
    rev_acc_is_frozen = '\n❌ Receiver account is FROZEN!'
    already_frozen = '\n❌ Account is already FROZEN!'
    already_unfrozen = '\n❌ Account is already UNFROZEN!'
    invalid_name = '\n❌ Invalid name! Valid range -> (2 - 12)!'
    invalid_email = '\n❌ Provided email is invalid!'
    invalid_amount = '\n❌ Invalid amount. Enter an integer or float!'
    not_savings = '\n❌ Not a savings account!'
    not_current = '\n❌ Not a current account!'
    not_closed = '\n❌ Account not closed! Balance should be zero!'
    acc_type_err = '\n❌ Enter (1/2/3) for account type!'
    no_users = '\n❌ No users added yet!'
    no_accounts = '\n❌ No accounts created yet!'
    main_err = '\n❌ Enter (1 - 13) or 0 to exit!'
    zero_balance = '\n❌ Balance is zero!'

def get_username():
    while True:
        username = input('\nEnter username: ').lower().strip()
        if 2 <= len(username) <= 12:
            return username
        print(Messages.invalid_name)
    
def get_email():
    valid_domains = ['gmail', 'yahoo', 'outlook', 'hotmail', 'icloud', 'protonmail', 'aol']
    while True:
        email = input('\nEnter email: ').strip()
        if any(email.endswith('@' + domain + '.com') for domain in valid_domains):
            if not email.startswith('@'):
                return email
        print(Messages.invalid_email)

def get_amount(type_):
    while True:
        try:
            user_input = int(input(f'\nEnter {type_} amount: '))
            return user_input
        except ValueError:
            print(Messages.invalid_amount)

def get_account_type():
    while True:
        match input('\nAccount Type: 1 -> Regular. 2 -> Savings. 3 -> Current: ').strip():
            case '1':
                return 'regular'
            case '2':
                return 'savings'
            case '3':
                return 'current'
            case _:
                print(Messages.acc_type_err)
    
def stop_process(inpt):
    if inpt == '0':
        print(Messages.action_stoped)
        return True
    
def generate_id():
    return ''.join(random.sample(string.digits, 4))
    
def animation(text):
    for char in text:
        print(char, end='', flush=True)
        time.sleep(0.03)
    time.sleep(0.5)
    
def intro():
    print('\n')
    animation('|| ** | * WELCOME TO BANKING SYSTEM * | ** ||')

def outro():
    animation('|| ** | * HOPE YOU LIKED IT * | ** ||')


def description():
    print('''\n
|------------------------------------- DESCRIPTION ----------------------------------------|
1. CREATE USER:                    Add a fresh user
2. CREATE ACCOUNT:                 Create a fresh account using user
3. DEPOSIT AMOUNT:                 Depost amount by providing ID
4. WITHDRAW AMOUNT:                Withdraw amount by providing ID
5. WITHDRAW FROM CURRENT ACCOUNT:  Withdraw amount by providing ID. (Overdraf limit: $1000)
6. TRANSFER AMOUNT:                Transer amount by providing sender and receiver ID
7. APPLY INTEREST:                 Apply interest on Savings account (Interest: 5%)
8. VIEW BALANCE:                   View balance by providing ID
9. VIEW TRANSACTION HISTORY:       View transaction history by providing ID
10 VIEW ALL USERS AND ACCOUNTS:    View whole bank
11 UNFREEZE ACCOUNT:               Unfreeze a freezed account
12 FREEZE ACCOUNT:                 Freeze an unfreezed account
13 CLOSE ACCOUNT:                  Close an existing account
-------------------------------------------------------------------------------------------
 NOTE: You can stop any following action by entering 0
-------------------------------------------------------------------------------------------
 Created by: Izram Khan
 Date completed: 30-April-2026
|------------------------------------------------------------------------------------------|
''')

def main():
    intro()
    description()

    BANK = Bank()

    while True:
        match input('\nEnter (1-13) or 0 to exit: '):
            
            case '0':
                outro()
                break
            
            case '1':
                id = generate_id()
                name = get_username()
                email = get_email()
                user = BANK.add_user(id, name, email)
                if user:
                    print('\n',user)
                
            case '2':
                if not BANK.users:
                    print(Messages.no_users)
                    continue
                acc_type = get_account_type()
                id = generate_id()
                owner_id = input('\nEnter owner\'s ID: ')
                if stop_process(owner_id):
                    continue
                else:
                    for user in BANK.users:
                        if owner_id == user.user_id:
                            BANK.create_account(id, user.name, acc_type)
                            break
                        
            case '3':
                if not BANK.accounts:
                    print(Messages.no_accounts)
                    continue
                acc_id = input('\nEnter account ID to deposit: ')
                if stop_process(acc_id):
                        continue
                account = BANK.find_account(acc_id)
                if account:
                    dp_amount = get_amount('deposit')
                    account.deposit(dp_amount)
                else:
                    print(Messages.not_exists)
                    
            case '4':
                if not BANK.accounts:
                    print(Messages.no_accounts)
                    continue
                acc_id = input('\nEnter account ID to withdraw: ')
                if stop_process(acc_id):
                        continue
                account = BANK.find_account(acc_id)
                if account:
                    wd_amount = get_amount('withdraw')
                    account.withdraw(wd_amount)
                else:
                    print(Messages.not_exists) 
                               
            case '5':
                if not BANK.accounts:
                    print(Messages.no_accounts)
                    continue
                cr_acc_id = input('\nEnter Current account ID to withdraw: ')
                if stop_process(cr_acc_id):
                        continue
                account = BANK.find_account(cr_acc_id)
                if isinstance(account, CurrentAccount):
                    wd_amount = get_amount('withdraw')
                    account.withdraw(wd_amount)
                else:
                    print(Messages.not_current)
                    
            case '6':
                if not BANK.accounts:
                    print(Messages.no_accounts)
                    continue
            
                sd_acc_id = input('\nEnter sender ID: ')
                
                if stop_process(sd_acc_id):
                    continue
            
                account = BANK.find_account(sd_acc_id)
                
                if account:
                    trgt_acc_id = BANK.find_account(input('\nEnter receiver ID: '))
                    if trgt_acc_id:
                        amount = get_amount('transfer')
                        account.transfer(trgt_acc_id, amount)
                    else:
                        print(Messages.not_exists)
                else:
                    print(Messages.not_exists)
                    
            case '7':
                
                if not BANK.accounts:
                    print(Messages.no_accounts)
                    continue
                
                sv_acc_id = input('\nEnter Savings account ID to apply interest: ')
                if stop_process(sv_acc_id):
                    continue
                account = BANK.find_account(sv_acc_id)
                
                if isinstance(account, SavingsAccount):
                    account.apply_interest()
                else:
                    print(Messages.not_savings)
                    
            case '8':
                if not BANK.accounts:
                    print(Messages.no_accounts)
                    continue
                
                acc_id = input('\nEnter account ID to view balance: ')
                if stop_process(acc_id):
                    continue
                account = BANK.find_account(acc_id)
                if account:
                    account.get_balance()
                else:
                    print(Messages.not_exists)
                    
            case '9':
                if not BANK.accounts:
                    print(Messages.no_accounts)
                    continue
                else:
                    acc_id = input('\nEnter account id for transaction history: ')
                    
                    if stop_process(acc_id):
                        continue
                    
                    for account in BANK.accounts:
                        if acc_id == account.acc_id:
                            account.show_transaction_history()
                            
            case '10':
                BANK.show_bank()
                
            case '11':
                if not BANK.accounts:
                    print(Messages.no_accounts)
                    continue
            
                acc_id = input('\nEnter account ID to unfreeze: ')
                if stop_process(acc_id):
                    continue
                account = BANK.find_account(acc_id)

                if account:
                    account.unfreeze()
                else:
                    print(Messages.not_exists)
                        
            
            case '12':
                if not BANK.accounts:
                    print(Messages.no_accounts)
                    continue
            
                acc_id = input('\nEnter account ID to freeze: ')
                if stop_process(acc_id):
                    continue
                account = BANK.find_account(acc_id)

                if account:
                    account.freeze()
                else:
                    print(Messages.not_exists)

            case '13':
                if not BANK.accounts:
                    print(Messages.no_accounts)
                    continue
    
                acc_id = input('\nEnter account ID to Close: ')
                if stop_process(acc_id):
                    continue
                account = BANK.find_account(acc_id)
            
                if account:
                    BANK.close_account(account)
                else:
                    print(Messages.not_exists)
            case _:
                print(Messages.main_err)

if __name__ == '__main__':
    main()