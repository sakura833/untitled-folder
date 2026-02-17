mport random
rand_number = random.randint(1,10)  
count = 0  
while(count <=6 ):  
    user_input = int(input("Guess a Number between 1 to 10: "))  
    if user_input == rand_number:  
        print("User Wins")  
        break  
    else:  
        print("Try it Again")  
        count = count + 1  
else:  
    print("The Number was",rand_number)  
    print("Computer Wins")
