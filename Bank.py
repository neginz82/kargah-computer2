class BankAccount:

    def __init__(self, owner, balance):
        self.owner = owner
        self.is_active = True
        self._balance = 0
        self.balance = balance
        self._history = []

    # مدیریت موجودی حساب
    @property
    def balance(self):
        return self._balance

    @balance.setter
    def balance(self, value):
        if not self.is_active:
            raise ValueError("حساب مسدود است")

        if value < 0:
            raise ValueError("موجودی نمی‌تواند منفی باشد")

        self._balance = value

    # تاریخچه تراکنش‌ها
    @property
    def history(self):
        return self._history.copy()

    # واریز وجه
    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("مبلغ واریزی باید مثبت باشد")

        self.balance = self.balance + amount
        self._history.append(f"Deposit: {amount}")

    # برداشت وجه
    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("مبلغ برداشت باید مثبت باشد")

        if amount > self.balance:
            raise ValueError("موجودی کافی نیست")

        self.balance = self.balance - amount
        self._history.append(f"Withdraw: {amount}")

    # تعداد تراکنش‌ها
    def __len__(self):
        return len(self._history)

    # دسترسی به تراکنش‌ها با ایندکس
    def __getitem__(self, index):
        return self._history[index]

    # نمایش اطلاعات حساب
    def __str__(self):
        return f"حساب {self.owner} | موجودی: {self.balance} تومان"

    def __repr__(self):
        return f"BankAccount('{self.owner}', {self.balance})"

    # مقایسه حساب‌ها
    def __eq__(self, other):
        if not isinstance(other, BankAccount):
            return NotImplemented
        return self.balance == other.balance

    def __lt__(self, other):
        if not isinstance(other, BankAccount):
            return NotImplemented
        return self.balance < other.balance

    # جمع دو حساب
    def __add__(self, other):
        if not isinstance(other, BankAccount):
            return NotImplemented

        new_owner = self.owner + " & " + other.owner
        new_balance = self.balance + other.balance

        return BankAccount(new_owner, new_balance)

    # افزایش موجودی با عملگر +=
    def __iadd__(self, amount):
        self.deposit(amount)
        return self

    # غیرفعال کردن حساب
    def close_account(self):
        self.is_active = False

    # تبدیل موجودی به float
    def __float__(self):
        return float(self.balance)

    # بررسی وضعیت منطقی حساب
    def __bool__(self):
        return self.is_active and self.balance > 0


# تابع اصلی برای آزمایش پروژه
def main():

    print("----- ساخت حساب اول -----")

    account = BankAccount("Ali", 5000)
    print(account)

    print("\n----- عملیات واریز و برداشت -----")

    account.deposit(2000)
    account.withdraw(1000)

    print("موجودی فعلی:", account.balance)
    print("تاریخچه تراکنش‌ها:", account.history)
    print("تعداد تراکنش‌ها:", len(account))

    print("\n----- دسترسی به تاریخچه -----")

    print("اولین تراکنش:", account[0])

    print("\n----- تست تغییر موجودی نامعتبر -----")

    try:
        account.balance = -500
    except ValueError as error:
        print("خطا:", error)

    print("\n----- تست عملگر += -----")

    account += 1000
    print("موجودی بعد از افزایش:", account.balance)

    print("\n----- ساخت حساب دوم -----")

    acc2 = BankAccount("Reza", 3000)
    print(acc2)

    print("\n----- مقایسه حساب‌ها -----")

    print("آیا موجودی دو حساب برابر است؟", account == acc2)
    print("آیا موجودی حساب اول بیشتر است؟", account > acc2)

    print("\n----- جمع دو حساب -----")

    acc3 = account + acc2
    print(acc3)
    print("نمایش با repr:", repr(acc3))

    print("\n----- غیرفعال کردن حساب -----")

    account.close_account()

    try:
        account.deposit(500)
    except ValueError as error:
        print("خطا:", error)

    print("\n----- تست تبدیل نوع -----")

    print("موجودی به صورت float:", float(account))

    print("\n----- تست وضعیت منطقی -----")

    if account:
        print("حساب فعال و دارای موجودی است.")
    else:
        print("حساب غیرفعال است یا موجودی ندارد.")
if __name__ == "__main__":
    main()