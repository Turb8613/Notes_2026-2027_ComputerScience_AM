
#import

#global variables
masterOrderList=[]
tax=.07
discountRate=.10

#menu
MENU = {
    "M": {
        "name": "Meals",
        "items": {
            "KM": ["Krabby Meal",3.50],
            "DKM": ["Double Krabby Meal",3.75],
            "TKM": ["Triple Krabby Meal",4.00],
            "SUR": ["Sailor's Surprise",3.00]
        }
    },
    "B": {
        "name": "Burgers",
        "items": {
            "KP": ["Krabby Patty",1.25],
            "KPC": ["Krabby Patty with Sea Cheese",1.50],
            "DKP": ["Double Krabby Patty",2.00],
            "DKPC": ["Double Krabby Patty with Sea Cheese",2.25],
            "TKP": ["Triple Krabby Patty",3.00],
            "TKPC": ["Triple Krabby Patty with Sea Cheese",3.25],
            "SSD": ["Salty Sea Dog",1.25],
            "FL": ["Footlong",2.00]
        }
    },
    "F": {
        "name": "Fries and Sides",
        "items": {
            "CBS": ["Small Coral Bits",1.00],
            "CBM": ["Medium Coral Bits",1.25],
            "CBL": ["Large Coral Bits",1.50],
            "KR": ["Kelp Rings",1.50],
            "SS": ["Salty Sauce",.50],
            "GL": ["Golden Loaf",2.00],
            "GLS": ["Golden Loaf with Sauce",2.50]
        }
    },
    "D": {
        "name": "Drinks",
        "items": {
            "KS": ["Kelp Shake",2.00],
            "SFS": ["Small Seafoam Soda",1.00],
            "SFM": ["Medium Seafoam Soda",1.25],
            "SFL": ["Large Seafoam Soda",1.50]
        }
    }
}

#combo discount items
sandwiches=["KP","KPC","DKP","DKPC","FL"]
coralBits=["CBS","CBL"]
seafoamSoda=["SFS","SFL"]


#functions

#find the item and price
def findItem(code):
    for category in MENU:
        if code in MENU[category]["items"]:
            return MENU[category]["items"][code]
    return ["",0]


#static method to check for correct answers
class InputSentry:

    @staticmethod
    def userInput(q,a):
        answer=input(q).upper()
        while(not(answer in a)):
            print("Invalid answer. Try again.")
            answer=input(q).upper()
        return answer


#order class
class Order:

    def __init__(self):
        self.items=[]

    def addItem(self,item):
        self.items.append(item)

    def removeItem(self,item):
        self.items.pop(item)

    def subtotal(self):
        subtotal=0
        for item in self.items:
            subtotal+=findItem(item)[1]
        return subtotal

    def hasDiscount(self):
        sandwich=False
        coral=False
        soda=False

        for item in self.items:
            if item in sandwiches:
                sandwich=True
            if item in coralBits:
                coral=True
            if item in seafoamSoda:
                soda=True

        return sandwich and coral and soda

    def discount(self):
        if self.hasDiscount():
            return round(self.subtotal()*discountRate,2)
        return 0

    def total(self):
        return self.subtotal()-self.discount()


#display the menu categories
def displayCategories():
    print("""
    Welcome to the Krusty Krab!

    What would you like to order?

    M - Meals
    B - Burgers
    F - Fries and Sides
    D - Drinks

    X - Done ordering
    """)


#add items to an order
def addItems(order):

    while(True):
        displayCategories()

        category=InputSentry.userInput(
            "Choose a category: ",["M","B","F","D","X"]
        )

        if category=="X":
            break

        print("\n"+MENU[category]["name"])

        choices=[]

        #show the items in that category
        for code in MENU[category]["items"]:
            item=MENU[category]["items"][code]
            print(f"{code} - {item[0]} - ${item[1]:.2f}")
            choices.append(code)

        choices.append("BACK")

        #let them choose items
        while(True):
            choice=InputSentry.userInput(
                "What would you like? (BACK to go back): ",choices
            )

            if choice=="BACK":
                break

            order.addItem(choice)
            print(findItem(choice)[0]+" added!")


#create a new order
def createOrder():
    order=Order()

    while(len(order.items)==0):
        addItems(order)

        if len(order.items)==0:
            print("You need to order something!")

    return order


#show all orders
def showOrders():
    print("\nYour current orders:")

    orderNumber=1

    for order in masterOrderList:
        print(f"\nOrder #{orderNumber}")

        for item in order.items:
            print(" - "+findItem(item)[0])

        print(f"Subtotal: ${order.subtotal():.2f}")
        print(f"Total: ${order.total():.2f}")

        orderNumber+=1


#choose which order to edit or remove
def selectOrder():
    showOrders()

    choices=[]

    for i in range(len(masterOrderList)):
        choices.append(str(i+1))

    selected=InputSentry.userInput(
        "Which order would you like? ",choices
    )

    return int(selected)-1


#edit an order
def editOrder(order):

    while(True):
        print("\nYour order:")

        for i in range(len(order.items)):
            print(f"{i+1}. {findItem(order.items[i])[0]}")

        print("\nA - Add an item")
        print("R - Remove an item")
        print("D - Done editing")

        choice=InputSentry.userInput(
            "What would you like to do? ",["A","R","D"]
        )

        if choice=="A":
            addItems(order)

        elif choice=="R":

            if len(order.items)==1:
                print("You cannot remove the last item.")
                continue

            choices=[]

            for i in range(len(order.items)):
                choices.append(str(i+1))

            remove=InputSentry.userInput(
                "Which item would you like to remove? ",choices
            )

            removedItem=order.items[int(remove)-1]
            order.removeItem(int(remove)-1)

            print(findItem(removedItem)[0]+" removed!")

        elif choice=="D":
            break


#checkout
def checkout():

    subtotal=0
    totalDiscount=0

    print("\n"*3)

    print("""
    Welcome to the Krusty Krab!

        Your Order:
    """)

    #show every order
    orderNumber=1

    for order in masterOrderList:

        print(f"\nOrder #{orderNumber}")

        for item in order.items:
            print(f"{findItem(item)[0]} - ${findItem(item)[1]:.2f}")

        orderSubtotal=order.subtotal()
        orderDiscount=order.discount()

        subtotal+=orderSubtotal
        totalDiscount+=orderDiscount

        print(f"Subtotal: ${orderSubtotal:.2f}")

        if order.hasDiscount():
            print("Krabs Combo Discount Applied!")
            print(f"Discount: -${orderDiscount:.2f}")
        else:
            print("Krabs Combo Discount: Not Applied")

        print(f"Order Total: ${order.total():.2f}")

        orderNumber+=1

    #calculate final total
    subtotalAfterDiscount=subtotal-totalDiscount
    taxAmount=round(subtotalAfterDiscount*tax,2)
    finalTotal=subtotalAfterDiscount+taxAmount

    print("""
    ----------------------------
          FINAL TOTALS
    ----------------------------
    """)

    print(f"Subtotal: ${subtotal:.2f}")
    print(f"Discount: -${totalDiscount:.2f}")
    print(f"After Discount: ${subtotalAfterDiscount:.2f}")
    print(f"Tax (7%): ${taxAmount:.2f}")

    print("----------------------------")
    print(f"FINAL AMOUNT DUE: ${finalTotal:.2f}")
    print("----------------------------")


#mainloop
while(True):

    print("""
    Welcome to the Krusty Krab!

    A - Add Order
    E - Edit Order
    S - Scrap Order
    P - Pay
    """)

    choice=InputSentry.userInput(
        "What would you like to do? ",["A","E","S","P"]
    )

    #add order
    if choice=="A":
        order=createOrder()
        masterOrderList.append(order)
        print("Order added!")

    #edit order
    elif choice=="E":

        if len(masterOrderList)==0:
            print("You don't have any orders!")
            continue

        selected=selectOrder()
        editOrder(masterOrderList[selected])

    #scrap order
    elif choice=="S":

        if len(masterOrderList)==0:
            print("You don't have any orders!")
            continue

        selected=selectOrder()
        masterOrderList.pop(selected)

        print("Order removed!")

    #checkout
    elif choice=="P":

        if len(masterOrderList)==0:
            print("You need to add an order first!")

        else:
            checkout()
            break
