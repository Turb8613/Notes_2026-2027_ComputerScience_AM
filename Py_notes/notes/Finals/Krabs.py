#import

#global variable
masterOrderList=[]
entireOrderTotal=0
orderagain="y"
order=0
#functions
#replace all input() with new version to check for correct answers
def userInput(q,a):
    answer = input(q)
    while(not(answer in a)):
        answer = input(q)
    return answer

def orderItem3Option(item,sizes,prices):
    #ask the user if they want that item y/n
    ui = userInput(f"Would you like a {item} (y/n)",["y","n"])
    if ui == "y":
        #totally swap the f"" for f'''   ''''   to make a nicer menu
        ui = userInput(f"What size {item} do you want? {sizes}",sizes)
        indexOfChoice = sizes.index(ui)
        return sizes[indexOfChoice],prices[indexOfChoice]
    #return the orderChoice and price
    return "n",0

#print(orderItem3Option("popcorn",["s","m","l"],[1,2,3]))
#choice,price = orderItem3Option("drink",["s","m","l"],[1,2,3])
#print(choice,price)

def checkout(order):
    #show the order
    #show tax
    #show total
    return 

def checkForDiscount(order):
    #are you a senior?
    #are you a veteran?
    return

#mainloop
orderagain="y"
while(orderagain=="y"):
    #iteration 1 - popcorn
    subtotal=0
    order=[]                            #order will store the user's order

    choice,price = orderItem3Option("popcorn",["s","m","l"],[6,7,8])
    subtotal+=price
    order.append(choice)               #appending or adding to the order their popcorn order
    print(f"subtotal: ${subtotal}")

    #iteration 2 - soda pop
    choice,price = orderItem3Option("drink",["s","m","l"],[3,4,5])
    subtotal+=price
    order.append(choice)               #appending or adding to the order their popcorn order
    print(f"subtotal: ${subtotal:.2f}")    #:.2f means 2 floating points

#Burgers
    Pattys=""
    burger = userInput("Do you want a burger? (y/n)", ["y", "n"])
    if burger == "y":
        burger = input('''
    What type of burger would you like?
    Krabby Patty        - 1.25 (S)
    Double Krabby Patty - 2.00 (D)
    Triple Krabby Patty - 3.00 (T)
    ''')
    if burger == "S":
        Subtotal += 1.25
        Pattys = "Krabby Patty"


    elif burger == "D":
        Subtotal += 2.00
        Pattys = "Double Krabby Patty"


    elif burger == "T":
        Subtotal += 3.00
        Pattys = "Triple Krabby Patty"

cheese = userInput("would you like to add cheese to your burger? (y/n)", ["y", "n"])
if cheese == "y":  
    subtotal += 0.25



    #iteration 4 - butter
    butter = input("How many butters " )   #input is ALWAYS a string
    subtotal += int(butter)*.25           #convert the string to an int
    order.append(butter)
    print(f"subtotal: ${subtotal:.2f}")    #:.2f means 2 floating points  

    print(order)    #this is for testing, need to delete out later....  
    #iteration 5 - checkout screen
    discount="NA"
    if not("n" in order):
        print("Here's a dollar off discount ;")
        subtotal -= 1
        discount=True
    print("\n"*50)    #clears the screen, but a better method is out there
    print(f'''
        
        Your Order:
            popcorn  = {order[0]}
            drink    = {order[1]}
            candy    = {order[2]}
            butter # = {order[3]}
        
            discount = {discount}

            subtotal = {subtotal:.2f}
            tax      = {(subtotal * .07):.2f}
            total    = {(subtotal * 1.07):.2f}
    ''')
    orderagain=input("Need another order? (y/n)")
    order+=1