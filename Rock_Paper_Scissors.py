import random
dic = {'r':'Rock' , 'p' :'Paper' , 's':'Scissors'}
choices = ('r' , 'p' ,'s')

play_choice = input("Do you wanna play Rock Paper and Scissor against the computer? ").lower()
if play_choice == 'yes' :
    while True :
        user_choice = input("rock , Paper or Scissors (r/p/s)? ")
        if user_choice not in choices :
            print("You chose an invalid option")
        else:
            pc_choice = str(random.choice(choices))
            print(f"you chose {dic[user_choice]} and computer chose {dic[pc_choice]}")
            if user_choice == pc_choice :
                print("Tie!")
            elif ((user_choice=='r' and pc_choice=='s')or
                  (user_choice=='p' and pc_choice=='r')or
                  (user_choice=='s' and pc_choice=='p')) :
                print('you won!')
            else:
                print('you lost')
            cont = input("you wanna play again ? ").lower()
            if cont == 'no' :
                break
print("OK then goodbye")