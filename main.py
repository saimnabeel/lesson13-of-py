import random
def get_user__choice():
    user_choice = str(input(enter your choice rock,paper,scissor))
    while user_choice ot in ['rock','paper','scissor']
        print('invalid choice please select rock,paper,scissor')
        user_choice=(input(enter your choice rock,paper,scissor:))
        return user_choice
def get_computer_choice():
    return random.choice ( rock,paper,scissor)

def Play_game():
    print("welcome to rock paper scissor")
    user_choice=get_user_choice
    computer_choice=get_user_choice
    print(f"you chose{user_choice}")
    print(f"your opponent chose{computer_choice}")

def result= determine winner(user_choice,computer_choice):
    if user_choice==computer_choice
        return "its a tie"
    elif (user_choice=='rock' and computer_choice =='scissor' ) or\    
         (user_choice=='paper' and computer_choice =='rock' ) or\ 
         (user_choice=='scissor' and computer_choice =='paper' ) 
         print('you won!')
    else  
        
