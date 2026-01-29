correct_answers = ["A", "C", "B", "D"]

score = 0

for i in range(len(correct_answers)):
    ans = input("What is the answer? >> ")
    ans = ans.title()
    if ans == correct_answers[i]:
        print("Correct!")
        score += 1
    else:
        print("Wrong")
        score = score

print(f"You got {score} out of {len(correct_answers)}")