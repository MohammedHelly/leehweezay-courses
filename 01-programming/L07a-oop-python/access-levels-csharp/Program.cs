// كورس 01 · درس 07 · مستويات الوصول
// C01 · L07 · access levels · .NET 10 · 2026
class Account
{
    public int balance = 100;

    public void Deposit(int amount)
    {
        balance = balance + amount;
    }
}

class SavingsAccount : Account
{
    public void AddProfit()
    {
        balance += 5;
    }
}

class Bank
{
    static void Main()
    {
        SavingsAccount acc = new SavingsAccount();
        acc.balance = 0;
    }
}
