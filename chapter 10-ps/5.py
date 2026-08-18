class Train:
    @staticmethod
    def get_status():
        print("There are 3 trains available:\n1.Janashatabdhi\n2.txpExpress\n3.Grandtrunk")
        choose=int(input("Select your train : "))
        print(f"You have selected train no {choose}")
        if(choose == 1):
                print("There are total 234 booked seats from 500\n212 are in waiting list\n54 seats are available which are 2A")
        elif(choose == 2):
                print("There are total 373 booked seats from 800\n400 are in waiting list\n23 seats are avaliable in first class")
        else:
          print("There are total 150 booked seats from 650\n450 seats are in wailting list and 50 seats are avaibale")
    @staticmethod
    def ticketfare():
       print("In Janashatabdhi Seats cost starting from 250 and ends with 3000 Rupees!")
       print("In txp Express Seats cost starting form 458 and ends with 45000 Rupees!")
       print("In Grandtrunk Seats cost starting from 350 and ends with 2000 Rupees!")
    @staticmethod
    def ticket_booking():
        name=input("Enter your Name :")
        age=int(input("Enter your Age :"))
        phoneno=int(input("Enter your Phone no:"))
        choose2=int(input("select your train once again :"))
        if(choose2 == 1):
            print(f"You have selected Janashatabdhi\nEnter your details:\nName:{name}\nAge:{age}\nPhoneNO:{phoneno}")
        elif(choose2 == 2):
            print(f"You have selected txpExpress\nEnter your details:\nName:{name}\nAge:{age}\nPhoneNO:{phoneno}")
        else:
            print(f"You have selected Grandtrunk\nEnter your details:\nName:{name}\nAge:{age}\nPhoneNO:{phoneno}")
        payment=int(input("Enter the amount :"))
        pin=int(input("Enter your UPI Pin:"))
        print(f"You choose train no :{choose2} , paid {payment} rupees!\nEnter your pin to proceed {pin}")
        print("Payment has been Suceesfull and your seat no is 45-upper ")
  
a=Train()
a.get_status()
a.ticketfare()
a.ticket_booking()

