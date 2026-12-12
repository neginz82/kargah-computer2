class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner          # ویژگی عمومی
        self.balance = balance      # از طریق setter اعتبارسنجی می‌شود

    @property
    def balance(self):
        return self._balance

    @balance.setter
    def balance(self, value):
        if value < 0:
            raise ValueError("موجودی نمی‌تواند منفی باشد")
        self._balance = value

    def deposit(self, amount):
        """واریز"""
        if amount <= 0:
            raise ValueError("مبلغ واریز باید مثبت باشد")
        self.balance += amount

    def withdraw(self, amount):
        """برداشت"""
        if amount <= 0:
            raise ValueError("مبلغ برداشت باید مثبت باشد")
        if amount > self.balance:
            raise ValueError("موجودی کافی نیست")
        self.balance -= amount
