class Atm:
  # constructor -> special function 
  def __init__(self):
    self.pin = ""
    self.balance = 0
    self.menu()
  
  def menu(self):
    user_input = input("Hi Welcome to the Atm "
                      "Press 1 to create the pin "
                      "Press 2 to change the pin "
                      "Press 3 to check the balance "
                      "Press 4 to withdraw the amount")

    if user_input == '1':
      # create pin
      self.create_pin()

    elif user_input == '2':
      # change the pin
      self.change_pin()

    elif user_input == '3':
      # check the balance

      self.check_balance()

    elif user_input == '4':
      self.withdrawl()

    else:
      exit()

  def create_pin(self):
    user_pin = input("Enter your pin: ")
    self.pin = user_pin

    user_balance = int(input('Enter the balance: '))
    self.balance = user_balance

    print("Pin created successfully ")
    self.menu()

  def change_pin(self):
    exsisting_pin = int(input("Enter the exsisting pin"))
    if exsisting_pin == self.pin:
      
      new_pin = int(input("Entee the new pin"))
      self.pin = new_pin
      print("pin changed")
      self.menu()
  
  def check_balance(self):
    user_pin = input("Enter the pin")
    if user_pin == self.pin:
      print("Your Balance is " , self.balance)
    else:
      print('See your details again')
    self.menu()

  def withdrawl(self):
    user_pin = int(input("Enter the pin"))
    if user_pin == self.pin:
      #allow to withdraw 
      amount = int(input("Enter the amount"))
      if amount<= self.balance:
        self.balance = self.balance - amount
        print("Withdral succesful and the remaining balance is", self.balance)
    else:
      print("See your details again")

    self.menu()
    



  
obj = Atm()
print(type(obj))
