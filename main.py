#Trotro Fare Estimator 
#INPUT
distance=float(input("Ask for distance "))
peak=input("When is the peak time? :")
student=input("Are you a student? :")
#PROCESS
if distance <0 or distance >100:
   print("INVALID ")
else:
 if distance <=5: 
    base_fare= 5
elif distance <=15:
  base_fare = 8
else:
   base_fare= 15

 if peak =="yes":
 if distance >15:
  final_fare= base_fare * 1.5+2
else:
  final_fare= base_fare * 1.5
elif student =="yes" and peak =="no":
  final_fare = base_fare * 0.8
else:
  final_fare = base_fare 

#OUTPUT
print("Your final fare is GHc", final_fare)

