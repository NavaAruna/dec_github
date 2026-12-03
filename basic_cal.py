


print(30*"-","BASIC CALCULATOR",30*"-")

# create a string list of all basic calculation operations 

string='''
  1.additon
  2.substraction
  3.multiplication
  4.division
  5.modular division
  6.integer division

  '''


# create addition function 

def addition(a,b):

    print("Additon:",a+b) # add of a and b

# create substraction function

def substaction(a,b):

    print("Substaction:",a-b) #sub a and b

# create multiplication function

def multiplication(a,b):

    print("multiplication:",a*b) # multi of a and b

# create division function   

def division(a,b):

    print("Division:",a/b) # div of a and b
    
# create modular_division function

def mod_division(a,b):

     print("Modular division:",a%b) # modular of a and b 

# create integer_division function

def int_division(a,b):

    print("Integer_Division:",a//b) #
   

def output():
        print("If you want to prform operation choose one operarion from the string:")
        print(string)
        while True:
             option=input("enter a option:")
             x=int(input("Enter a value:"))
             y=int(input("Enter b value:"))
             if option=="1":       
                 addition(x,y)
             elif option=="2":
                  substaction(x,y)
             elif option=="3":
                  multiplication(x,y)
             elif option=="4":
                  division(x,y)
             elif option=="5":
                  mod_division(x,y)
             elif option=="6":
                  int_division(x,y) 
             else:
                  print(30*"-","EXIT",30*"-")                             
output()   
