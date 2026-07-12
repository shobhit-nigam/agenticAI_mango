score = 75
category = "B" 

if score < 35:
    print("failed")
elif score == 75:
    print("75 it is") 
elif score > 35 and score <= 50:
    print("barely passed")
elif score > 50 and score <= 80:
    if category == "A" or category == "B":
        print("scholarship")
    elif category == "C":
        print("partial scholarship") 
    else:
        print("good job")
elif score > 80:
    print("scholarship") 



print("last statement")