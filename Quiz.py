score = 0
ans1 =input("Who won the world cup in 2010?").strip().lower()

if ans1 == "spain":
     print("Correct!")
     score += 1
else :
     print("Wrong!")

ans2 = input("Which country won the most amount of worldcup ?").strip().lower()

if ans2 == "brazil":
    print("Correct!")
    score += 1
else:
    print("Wrong!")

ans3 = float(input("49/2="))
if ans3 ==24.5:
    print("Correct!")
    score += 1
else:
    print("Wrong!")

ans4 = input("60/2=")
if ans4 == "30":
    print("Correct!")
    score += 1
else:
    print("Wrong!")

ans5 = input("x^2+5x^2=")
if ans5 == "6x^2":
    print("Correct!")
    score += 1
else:
    print("Wrong!")

if score ==5:
    print("5/5 Great work!")
else:
    print(f"{score}/5 Better luck next time!")

