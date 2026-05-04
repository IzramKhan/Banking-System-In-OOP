import pytest
from Bank_ import Account, SavingsAccount, CurrentAccount, Bank

@pytest.fixture
def bank():
        return Bank()

@pytest.fixture
def user_1(bank):
        return bank.add_user(user_id=1234, name='Izram', email='izramk9@gmail.com')

@pytest.fixture
def user_2(bank):
        return bank.add_user(user_id=5678, name='Hassan', email='hassani9@gmail.com')

@pytest.fixture
def user_3(bank):
        return bank.add_user(user_id=9101, name='Asnad', email='asnandgay69@gmail.com')

@pytest.fixture
def acc_1(user_1):
        return Account(acc_id=1234, owner=user_1.name, balance=1000)

@pytest.fixture
def acc_2(user_2):
        return Account(acc_id=1234, owner=user_2.name)

@pytest.fixture
def acc_3(user_3):
        return Account(acc_id=1234, owner=user_3.name, balance=100, is_frozen=True)

@pytest.fixture
def sav_acc(user_2):
        return SavingsAccount(acc_id=1234, owner=user_2.name, balance=500)

@pytest.fixture
def fr_sav_acc(user_2):
        return SavingsAccount(acc_id=1234, owner=user_2.name, balance=500, is_frozen=True)

@pytest.fixture
def sav_acc_no_balance(user_2):
        return SavingsAccount(acc_id=1234, owner=user_2.name)

@pytest.fixture
def crr_acc(user_1):
        return CurrentAccount(acc_id=1234, owner=user_1.name, balance=500)

@pytest.fixture
def fr_crr_acc(user_2):
        return CurrentAccount(acc_id=1234, owner=user_2.name, balance=500, is_frozen=True)

@pytest.fixture
def crr_acc_no_balance(user_2):
        return CurrentAccount(acc_id=1234, owner=user_2.name)

def test_deposit(acc_1, acc_2, acc_3):
        assert acc_1.deposit(100) == True,  'Success'
        assert acc_2.deposit(100) == True,  'Success'
        assert acc_3.deposit(100) == False, 'Frozen'

def test_withdraw(acc_1, acc_2, acc_3):
        assert acc_1.withdraw(500) == True,   'Success'
        assert acc_2.withdraw(500) == False,  'No balance'
        assert acc_3.withdraw(500) == False,  'Frozen'


def test_transfer(acc_1, acc_2, acc_3):
        assert acc_1.transfer(target_acc=acc_2, amount=500) == True,  'Success'
        assert acc_2.transfer(target_acc=acc_1, amount=600) == False, 'No balance'
        assert acc_3.transfer(target_acc=acc_2, amount=100) == False, 'Receiver frozen'
        assert acc_1.transfer(target_acc=acc_3, amount=200) == False, 'Sender frozen'
        
def test_freeze_unfreeze(acc_1, acc_2, acc_3):
        assert acc_1.freeze() == True,   'Success'
        assert acc_2.unfreeze() == False, 'Aldreay unfrozen'
        assert acc_3.freeze() == False,    'Already frozen'
        assert acc_3.unfreeze() == True,  'Success'
        
def test_apply_interest(sav_acc, fr_sav_acc, sav_acc_no_balance):
        assert sav_acc.apply_interest() == 525,             'Success'
        assert fr_sav_acc.apply_interest() == False,        'Frozen'
        assert sav_acc_no_balance.apply_interest() == False, 'No balance'      
  
def test_withdraw_crr_acc(crr_acc, fr_crr_acc):
        assert crr_acc.withdraw(1500) == True,    'Success'
        assert crr_acc.withdraw(100) == False,    'No balance'
        assert fr_crr_acc.withdraw(200) == False, 'Frozen'

def test_add_user(bank, user_1):
        assert bank.add_user(6234, 'Izram', 'izramkhan@gmail.com') == False, 'Username already present'
        assert bank.add_user(5532, 'David', 'izramk9@gmail.com') == False,   'Email already exists'
        assert bank.add_user(2624, 'Labubu', 'labubudoll@aol.com') != False,  'Success'
         
def test_create_account(bank, user_1, user_2, user_3):
        assert bank.create_account(acc_id=1121, owner=user_1.name) == True,                     'regular'
        assert bank.create_account(acc_id=3141, owner=user_2.name, acc_type='current') == True, 'current'
        assert bank.create_account(acc_id=5161, owner=user_3.name, acc_type='savings') == True, 'savings'

def test_close_account(bank, acc_1, sav_acc_no_balance):
        bank.accounts.append(acc_1)
        bank.accounts.append(sav_acc_no_balance)
        assert bank.close_account(acc_1) == False,      'Balance not zero'
        assert bank.close_account(sav_acc_no_balance) == True, 'Success'
