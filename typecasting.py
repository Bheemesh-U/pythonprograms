# #implicity typecasting means it no lose the memory is called as implicity type casting
# a= 12
# b=float(a)
# print(a)
# print(b)

# #Explicity type casting means it loses the memory is called as explicity typecasting

# c=23.98
# d=int(c)
# print(d)



#taskes 5: write a compound intrest(chakra vaddi) and simple interst(baru vaddi) program in python
# p=float(input("enter your principal:"))
# t= float(input("enter your time:"))
# r= float(input("enter your rate:"))
# # SI=(p*t*r)/100
# # print(SI)
# # A=p+SI
# # print(A)

# #compound intrest 
# CI= p((1 + r/100),t)
# print(CI)



# p = float(input("Enter your principal: "))
# t = float(input("Enter your time (in years): "))
# r = float(input("Enter your rate (annual %): "))

# # Simple Interest (optional)
# # SI = (p * t * r) / 100
# # print("Simple Interest:", SI)
# # A = p + SI
# # print("Total Amount with SI:", A)

# # Compound Interest
# A = p * (1 + r / 100) ** t
# CI = A - p
# print("Compound Interest:", CI)
# print("Total Amount with CI:", A)



# a=1 
# b=2 
# power=(a+b)**2
# print(power)


# if statement write a program for mobile charigin is full its displaies the charging full or not full dont plog out rhe charge 


# while True:
#      charge=int(input("enter charging number:"))
#      if charge==100:
#           print("charge is full ,plz disconnect the plug")
#           break
#      elif(charge ==90) and (99):
#          print("almost charging is full wait some time")
#      else:
#         print("charge is not full,plz dont disccont the plug")

#nested if statement
 #blood relations
# data={  'father':'somanna',
#         'mother':'someawaramma',
#         'dauters':'saraswathi',
#         'son':'bheemesh'
#       }
# print(data)
# father=str(input("father name is:"))
# mother=str(input("mother name is:"))
# daugters=str(input("daughter name is:"))
# son=str(input("son name is:"))              

# if father == 'somanna':
#     print("yes somanna as a father of saraswathi,laxmi and bheemesh.")
#     if son == 'bheemesh':
#         print("yes, bheemesh is son of somanna.")
#     else:
#         print("no,is not a son of somanna")
# else:
#     print("no")


# firstletter=father.startswith('s')
# if firstletter:
#       print("yes")



#short -HAnd if
# if 2>1:print("its correct")
# a=1 
# b=2 
# print("this is if") if a<b else print("this is else")


# age=int(input("enter your name:"))
# print("your are eligible for vote ")if age>=18 else print("your not aligible for vote")

#FUNCTIONS


#- Write a function is_even(n) that returns True if a number is even, otherwise False


# def is_even(n):
#     if n%2==0:
#         print(True)
#     else:
#         print(False)
# is_even(3)
        
        
# 2- Create a function factorial(n) using recursion.
# 3- Define a function greet(name, msg="Hello") that prints a greeting. Show how default arguments work.
# 4- Write a function sum_list(numbers) that takes a list and returns the sum without using sum().
# 5- Explain the difference between positional arguments, keyword arguments, and arbitrary arguments (*args, **kwargs) with examples


# def factorial(n):
#     if n==0:
#         return 1
#     else:
#         return n * factorial(n-1)

# print(factorial(4))  # This will print 24

# def greet(name, meg="hello"):
#     print(meg,"hi",name)
# greet("bheem")



# def sum_list(number):
#     total=0
#     for i in number:  
#         total+=i     
#     return total
# print(sum_list([2,3,4,5,6]))
    
# 5- Explain the difference between positional arguments, keyword arguments, and arbitrary arguments (*args, **kwargs) with examples

#positional arguments
# def name_student(a,b):
#     print(a,b)
# name_student("bheem,","kumar")


#keyword  positional arguments
# def name(name,age):
#     print(f"name of student {name} and age is {age} ")
# name(age=21,name="bheem")


# Arbitary arguments(*args, **kwargs)

# def list(*numbers):
#     i=sum(numbers)
#     print(f"sum{i}")
# list(1,2,3,4,5)

# Arbitary keyword arguments

# def dist(**stu):
#     for i,j in stu.items():
#         print(F"{i}:{j}")
# dist(name="bheem",age=21,branch="cai")
    


# print("--------------BANK STATEMENTS---------------")
# def bank(name,bankno):
#     return f"holder name:{name} bankno:{bankno}"
# print(bank(name="bheem",bankno=23455667))
# while True: 
#     money=int(input("enter your money:"))  
#     def creadt(money,addmoney):
#         return money+addmoney
#     print(creadt(money,1300))
#     def debite(money,submoney):
#         return money-submoney
#     print(debite(money,1000))



# class Transaction:
#     def __init__(self, date, particulars, debit=0.0, credit=0.0):
#         self.date = date
#         self.particulars = particulars
#         self.debit = debit
#         self.credit = credit

# class BankAccount:
#     def __init__(self, account_number, holder_name, opening_balance):
#         self.account_number = account_number
#         self.holder_name = holder_name
#         self.balance = opening_balance
#         self.transactions = [Transaction("April 1", "Balance b/f", 0.0, 0.0)]

#     def add_transaction(self, date, particulars, debit=0.0, credit=0.0):
#         self.balance += credit - debit
#         self.transactions.append(Transaction(date, particulars, debit, credit))

#     def print_statement(self):
#         print(f"ABC Bank\nJohn D Doe\nStatement of Account\nDate: 30 April 2007")
#         print(f"Account No. {self.account_number}\n")
#         print(f"{'Date':<12}{'Particulars':<25}{'Debit':>10}{'Credit':>10}{'Balance':>15}")
#         print("-" * 72)
#         current_balance = 800.50
#         for t in self.transactions:
#             current_balance += t.credit - t.debit
#             print(f"{t.date:<12}{t.particulars:<25}{t.debit:>10.2f}{t.credit:>10.2f}{current_balance:>15.2f} Cr")

# # Initialize account
# account = BankAccount(account_number="654321", holder_name="John D Doe", opening_balance=800.50)

# # Add transactions from the statement
# account.add_transaction("April 3", "Cash deposit", credit=7000.00)
# account.add_transaction("April 4", "Transfer from branch", credit=2500.00)
# account.add_transaction("April 6", "Cheque book", debit=5.00)
# account.add_transaction("April 8", "70010", debit=550.00)
# account.add_transaction("April 10", "70011", debit=700.00)
# account.add_transaction("April 12", "70012", debit=430.00)
# account.add_transaction("April 15", "Bank GIRO Credit", credit=645.00)
# account.add_transaction("April 20", "Direct Debit", debit=574.00)
# account.add_transaction("April 25", "Interest", credit=166.70)
# account.add_transaction("April 28", "Bank Charges", debit=10.00)

# # Print the statement
# account.print_statement()







# # Create a transaction as a dictionary
# def create_transaction(date, particulars, debit=0.0, credit=0.0):
#     return {
#         "date": date,
#         "particulars": particulars,
#         "debit": debit,
#         "credit": credit
#     }

# # Add a transaction to the list and update balance
# def add_transaction(transactions, date, particulars, debit=0.0, credit=0.0):
#     transactions.append(create_transaction(date, particulars, debit, credit))

# # Print the bank statement
# def print_statement(account_number, holder_name, opening_balance, transactions):
#     print(f"ABC Bank\n{holder_name}\nStatement of Account\nDate: 30 April 2007")
#     print(f"Account No. {account_number}\n")
#     print(f"{'Date':<12}{'Particulars':<25}{'Debit':>10}{'Credit':>10}{'Balance':>15}")
#     print("-" * 72)
#     balance = opening_balance
#     for t in transactions:
#         balance += t["credit"] - t["debit"]
#         print(f"{t['date']:<12}{t['particulars']:<25}{t['debit']:>10.2f}{t['credit']:>10.2f}{balance:>15.2f} Cr")

# # Initialize account data
# account_number = "654321"
# holder_name = "John D Doe"
# opening_balance = 800.50
# transactions = [create_transaction("April 1", "Balance b/f")]

# # Add transactions
# add_transaction(transactions, "April 3", "Cash deposit", credit=7000.00)
# add_transaction(transactions, "April 4", "Transfer from branch", credit=2500.00)
# add_transaction(transactions, "April 6", "Cheque book", debit=5.00)
# add_transaction(transactions, "April 8", "70010", debit=550.00)
# add_transaction(transactions, "April 10", "70011", debit=700.00)
# add_transaction(transactions, "April 12", "70012", debit=430.00)
# add_transaction(transactions, "April 15", "Bank GIRO Credit", credit=645.00)
# add_transaction(transactions, "April 20", "Direct Debit", debit=574.00)
# add_transaction(transactions, "April 25", "Interest", credit=166.70)
# add_transaction(transactions, "April 28", "Bank Charges", debit=10.00)

# # Print the statement
# print_statement(account_number, holder_name, opening_balance, transactions)









import datetime

# Function to display welcome message
def welcome(name, bank_no):
    print(f"\nWelcome {name}!")
    print(f"Bank Account Number: {bank_no}")
    print("Here is your mini statement:\n")

# Function to generate transactions (credits & debits)
def generate_transactions():
    # Sample transactions (amount, type)
    transactions = [
        (2000, "Credit"),
        (500, "Debit"),
        (1500, "Credit"),
        (700, "Debit"),
        (300, "Debit"),
        (1000, "Credit")
    ]
    return transactions

# Function to display mini statement with date range
def display_statement(transactions):
    today = datetime.date.today()
    last_week = today - datetime.timedelta(days=7)

    print(f"Statement Period: {last_week} to {today}\n")
    balance = 0

    for i, (amount, t_type) in enumerate(transactions, start=1):
        # Conditional logic for credit/debit
        if t_type == "Credit":
            balance += amount
            print(f"{i}. {t_type}: +{amount} | Balance: {balance}")
        elif t_type == "Debit":
            balance -= amount
            print(f"{i}. {t_type}: -{amount} | Balance: {balance}")
        else:
            print(f"{i}. Invalid transaction type!")

    print("\nFinal Balance:", balance)

# Main program
if __name__ == "__main__":
    # User input
    name = input("Enter your name: ")
    bank_no = input("Enter your bank account number: ")

    welcome(name, bank_no)
    transactions = generate_transactions()
    display_statement(transactions)