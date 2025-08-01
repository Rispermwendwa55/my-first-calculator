def sum (x,y): 
      return x+y 
def sub (x,y) : 
      return x-y 
def mul (x,y) :
      return x*y 
def div (x,y) :
      if y ==0 : 
       return 'division by zero not possible'
      return x/y 
print( 'welcome to calculator program (for 2 numbers only)')
while True: 
      print ('enter 1 to add')
      print ('enter 2 to subtract')
      print ('enter 3 to multiply')
      print ('enter 4 to divide ')
      print ( 'enter 5 to exit from the calculator ')
      choice = int (input ('enter your choice =' ))
      numb1 = int (input ( 'enter first number = ' ))
      numb2 =int (input ('enter second number = '))
      if (choice ==1 ) :
            result =sum(numb1, numb2)
      elif (choice == 2 ) :
            result =sub (numb1, numb2)
      elif (choice == 3) :
             result =mul (numb1, numb2)
      elif (choice == 4) :
            result =div (numb1, numb2)                         
      elif (choice == 5) :
            break;
      else:
            print ('enter the valid input')
      print("your result is:",result);