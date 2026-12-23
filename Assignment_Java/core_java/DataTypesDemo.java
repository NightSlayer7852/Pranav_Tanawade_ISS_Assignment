class BankAccount {
    //static variables
    static int totalAccounts = 0;
    //constants
    public static final String BANK_NAME = "SBI";
    //instance variables
    private String accountHolder;
    private double balance;
    private final long accountNumber;
    private boolean active;
    
    //constructor
    public BankAccount(String accountHolder, long accountNumber, double balance){
        this.accountHolder = accountHolder;
        this.accountNumber = accountNumber;
        this.balance = balance;
        this.active = true;
        totalAccounts++;
    }

    public void deposit(double amount){
        balance += amount;
    }

    public void displayDetails(){
        System.out.println("Bank: " + BANK_NAME);
        System.out.println("Holder: " + accountHolder);
        System.out.println("Account Number: " + accountNumber);
        System.out.println("Balance: " + balance);
        System.out.println("Active: " + active);
    }
}


public class DataTypesDemo{
    public static void main(String[] args){
        //primitive datatyes
        byte age = 21;
        short year = 2026;
        int salary = 50000;
        long population = 140000000L;
        float interestRate = 6.5f;
        double amount = 6.5f;
        char grade = 'A';
        boolean employed = true;
        
        System.out.println("Age: " + age);
        System.out.println("Year: " + year);
        System.out.println("Salary: " + salary);
        System.out.println("Population: " + population);
        System.out.println("Interest Rate: " + interestRate);
        System.out.println("Amount: " + amount);
        System.out.println("Grade: " + grade);
        System.out.println("Employed: " + employed);

        //non primitive datatypes
        String name = "Pranav";
        int[] scores = {85, 90,95};

        System.out.println("Name: " + name);
        System.out.println("First Score: " + scores[0]);

        BankAccount account1 = new BankAccount("Pranav", 10000L, 5000.0);
        BankAccount account2 = new BankAccount("Nitesh", 10000L, 5000.0);
    
        account1.deposit(2500);
        account1.displayDetails();
        account2.displayDetails();

        System.out.println("Total Accounts: " + BankAccount.totalAccounts);

    }
}