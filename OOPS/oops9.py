
# #BANK ACCOUNT(W/O Getter & Setter)

# class BankAccount:
#     def __init__(self, bal):
#         self.bal = bal

#     def display(self):
#         print(self.bal)


# bal = 20000
# BA = BankAccount(bal)
# BA.display()

# #Can be changed Easily/ Directly
# BA.bal = -5000
# BA.display()



#BANK ACCOUNT(With Getter & Setter)

class BankAccount:
    def __init__(self, bal):
        self.__bal = bal

    def get_bal(self):
        return self.__bal

    def set_bal(self, new_bal):
        if new_bal > 0:
            self.__bal = new_bal  
            print("New Bal:",self.__bal)
        else:
            print("Cant be negative")


bal = int(input("Enter new Balance:"))
BA = BankAccount(bal)

print(BA.get_bal())

# #Cannot be changed Easily/ Directly
# BA.set_bal (-5000)

new_bal = int(input("Enter updat bal: "))
BA.set_bal(new_bal)
print(BA.get_bal())