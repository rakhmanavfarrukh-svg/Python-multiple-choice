q1="1.What is 12*8? \nA)84\nB)92\nC)96\nD)108\n Answer:"
q2="2.What is the square root of 144? \nA)10\nB)11\nC)12\nD)14 Answer:"
q3="3.What is 25% of 200? \nA)25\nB)50\nC)75\nD)100 Answer:"
q4="4.Solve:3**2+4**2 \nA)7\nB)13\nC)25\nD)49 Answer:"
q5="5.What is the value of π(approx) \nA)2.14\nB)3.14\nC)3.41\nD)4.13 Answer:"
q6="6.If x=5, what is the value of 2x+3 \nA)10\nB)11\nC)12\nD)13 Answer:"
q7="7.What is the perimeter of square with side length 6? \nA)12\nB)18\nC)24\nD)36 Answer:"
q8="8.What is 100/4? \nA)20\nB)25\nC)30\nD)40 Answer:"
q9="9.Which number is a prime number? \nA)9\nB)15\nC)21\nD)23 Answer:"
q10="10.What is the next number in sequence:2,4,8,16,...? \nA)18\nB)24\nC)30\nD)32 Answer:"
a = [q1,q2,q3,q4,q5,q6,q7,q8,q9,q10]
correct = ["C",'C','B','C','B','D','C','B','D','D']
score = 0
for x in range(len(a)):
    while True:
        answer = input(a[x]).upper()
        if answer in ['A','B','C','D']:
            break
        else:
            print("You can input only A,B,C or D!")
    if answer == correct[x]:
        score=score+1
print(f"You got {score}correct answers")














