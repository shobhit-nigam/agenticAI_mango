score = 75
category = "B" 

if score < 35:
    print("failed")
elif score > 35 and score <= 50:
    print("barely passed")
elif score > 50 and score <= 80:
    if category == "A":
        print("scholarship")
    elif category == "B":
        print("partial scholarship") 
    else:
        print("good job")
elif score > 80:
    print("scholarship") 


print("last statement")