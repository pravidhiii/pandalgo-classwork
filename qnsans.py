# marks = 50
# if marks>= 40:
#     print("pass")
# else:
#     print("fail")



# result = 'pass' if marks>=40 else 'fail'
# print(result)





# choose = input('enter your choice')
# if choice == 'momo':
#             print('your price is 150')
#             elif choice == 'chowmein'
#             print('your price is 120')
#             elif choice == 'pizza'
#             print('ypur price is 450')
#             else:
#             print('item not found')



items = input("choose the items:")
match items:
    case "momo":
     price = 150
    case "chowmein":
      price = 120
    case "pizza":
      price = 450
    case _: 
     price = 0
     print('invalid input')
match price:

    case m if price > 0:
     print('the amouount is ', price)
     print(' payment opt : esewa, khalti, or cash. ')
     payment = input('choose a payment method.')
     match payment:
        case 'esewa':
         print('order confiemed')
        case 'khalti':
          print('order confiemed')
        case 'cash':
          print('order confiemed')


# when using if
                           







# choic = int(input('enter ur choice'))
# if choic == 1 or 2:
#     print('A')
# elif choic == 2 or 5:
#     print('A')

  #alternative way usinf matchcase


# number = int(input('enter your choice'))
# match number:
#     case 2|3 : print('A')
#     case 4 | 5: print('B')
#     case 6 |7: print('C')
#     case _: print('invalid input')

# marks = float(input("enter students marks (0-100):"))
# if marks < 0 or marks > 100:
#     print("invalid marks! please enter a value between 0 and 100.")
# elif marks >= 90:
#     print("grade: A+ (distinction)")
# elif marks >= 80:
#     print("grade: A")
# elif marks >= 60:
#     print("grade: B")
# elif marks >= 40:
#     print("grade: C")
# else:
#     print("fail")




#usingg matchhcaseeee


# marks = float(input('enter student marks'))
# match marks:
#     case m if marks >= 80:
#         print("grade: A+ (distinction)")

#     case m if marks >= 70:
#         print("grade: A+ (distinction)")
#     case m if marks >= 60:
#         print("grade: A+ (distinction)")
#     case m if marks >= 50:
#         print("grade: A+ (distinction)")









# 11
# student_type = input('enter student type').lower()
# service = input('service u want to access').lower()
# match (student_type, service):
#   case ('regular' , 'library'):
#     print('library access granted')
#   case ('regular', 'lab'):
#     print('computer lab access granted')
#   case ('scholarship', 'library'): 
#     print('scholarship student library')
#   case ('scholarship', 'lab'):
#     print('scholarship student lab access granted')
#   case _:
#     print('service not available') 




#12
# choice = int(input('enter your choice'))
# match choice:
#   case 1:
#     print("item: burger | price: 200")
#   case 2:
#     print("item: red bull | price: 150")
#   case 3:
#     print("item: pizza | price: 450")
#   case 4:
#     print("item: sausage | price: 55")
#   case _:
#     print('invalid input')    



#1 if else use garera

# username = 'giri raj rawat'
# password = "coolteacher@123"
# username1 = input('enter ur username')
# password1= input('enter ur password')
# if username == username1:
#   if password1 == password:
#     print(' successful verification')
#   else:
#     print('incorrect password')
# else:
#   print('incorrect details') 


   #using match case

# username = input('eter ur username')
# match username:
#   case 'karan':
#     password1= input('enter ur password')
#     match password1:
#       case 1234:
#         print('success')
#       case _:
#         print('invalid password')
#   case _:
#     print('invalid username')



   #2

# age = int(input("Enter applicant's age: "))

# if age >= 18:
#     passed_written = input("Did the applicant pass the written test? (yes/no): ").strip().lower() == "yes"
    
#     if passed_written:
#         passed_practical = input("Did the applicant pass the practical test? (yes/no): ").strip().lower() == "yes"
        
#         if passed_practical:
#             print("License issued.")
#         else:
#             print("License not issued: Failed the practical test.")
#     else:
#         print("License not issued: Failed the written test.")
# else:
#     print("License not issued: Applicant must be at least 18 years old.")





# #3
# # Ask if the passenger is a student
# is_student = input("Are you a student? (yes/no): ").strip().lower()

# # Check conditions and determine the ticket fare
# if is_student == "yes":
#     age = int(input("Please enter your age: "))
    
#     if age < 18:
#         print("Ticket Fare: Rs. 70")
#     else:
#         print("Ticket Fare: Rs. 85")
# else:
#     print("Ticket Fare: Rs. 100")
