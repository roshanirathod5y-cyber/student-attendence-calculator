import math

#working days and attended
a =(int(input("enter your total days of working:")))
b =(int(input("enter days you attended:")))
c = a - b
print("Total absent days:", c)

# calculatig total percentage
total_attendence =(b/a)*100
# print total attendence
print("Total Attendence is:",total_attendence,"%")

if total_attendence>=75:
    print("you are eligible for exam.")
    additional_absent_days =( b/0.75)-a
    print("you can be absent for the days are:",additional_absent_days,"days")

elif total_attendence<75:
    required_days= ( 0.75 * a-b ) /0.25
    required_days = math.ceil(required_days)
    # print required days to complete 75% attendence
    print("required days to complete 75% attendence are:",required_days)
