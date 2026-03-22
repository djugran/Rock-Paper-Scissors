import random as rnd
def run():
    p1_score=0
    p2_score=0
    print("-----------------------------------------------------")
    print("Welcome to Rock Paper Scissors!")
    round=int(input("How many rounds should there be? "))
    if round > 0:
        while round > 0:    
            p1=int(input("Choose an option: 1-rock, 2-paper, and 3-scissors "))
            p2=rnd.randint(1,3)
            print("-----------------------------------------------------")
            if p1 == 1 and p2 == 1:
                print("You both chose rock! You tied this round.")
                p1_score=p1_score+1
                p2_score=p2_score+1 
            elif p1 == 1 and p2 == 2:
                print("Computer chose paper! You lose this round.")
                p2_score=p2_score+1
            elif p1 == 1 and p2 == 3:
                print("Computer chose scissors! You win this round!")
                p1_score=p1_score+1
            elif p1 == 2 and p2 == 1:
                print("Computer chose rock! You win this round!")
                p1_score=p1_score+1
            elif p1 == 2 and p2 == 2:
                print("You both chose paper! You tied this round.")
                p1_score=p1_score+1
                p2_score=p2_score+1 
            elif p1 == 2 and p2 == 3:
                print("The computer chose scissors! You lose this round.")
                p2_score=p2_score+1
            elif p1 == 3 and p2 == 1:
                print("The computer chose rock! You lose this round.")
                p2_score=p2_score+1
            elif p1 == 3 and p2 == 2:
                print("Computer chose paper! You win this round!")
                p1_score=p1_score+1
            elif p1 == 3 and p2 == 3:
                print("You both chose scissors! You tied this round.")
                p1_score=p1_score+1
                p2_score=p2_score+1 
            else:
                print("You didn't chose one of the options. (1,2,or 3)")
                break  
            round=round-1
        print("-----------------------------------------------------")
        if p1_score > p2_score:
            print("You won, congratulations!")
            print(f"You had {p1_score} point(s) and the computer had {p2_score} point(s).")
            print(f"You beat the computer by {p1_score-p2_score}point(s).")
        if p1_score < p2_score:
            print("You lost, tough luck.")
            print(f"You had {p1_score} point(s) and the computer had {p2_score}point(s).")
            print(f"You lost to the computer by {p2_score-p1_score} point(s).")
        if p1_score == p2_score:
            print(f"You both tied with {p1_score} point(s) each.")
        print("-----------------------------------------------------")
        again=int(input("Do you want to play again?(1-yes 2-no) "))
        if again == 1:
            run()
        if again == 2:
            print("Have a good day!")
    else:
        print("You didn't put a non-zero integer.")


run()