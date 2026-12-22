# Today we gonna code simple quiz game

# list of questions
questions = [
    {
        "text": "Q1. 12 + 15 = ?",                     
        "options": [25, 27, 29, 31],         
        "answer": 27
    },
    {
        "text": "Q2. 9 x 8 = ?",                       
        "options": [81, 64, 78, 72],         
        "answer": 72
    },
    {
        "text": "Q3. 144 / 12 = ?",                    
        "options": [10, 11, 12, 14],         
        "answer": 12
    },
    {
        "text": "Q4. Square root of 169 = ?", 
        "options": [14, 13, 12, 15],         
        "answer": 13
    },
    {
        "text": "Q5. 2 ki power 5 (2^5) = ?",          
        "options": [64, 32, 25, 10],         
        "answer": 32
    },
    {
        "text": "Q6. 200 ka 25% = ?",                  
        "options": [100, 75, 25, 50],        
        "answer": 50
    },
    {
        "text": "Q7. 7.5 + 2.5 = ?",                   
        "options": [10.5, 9.0, 11.0, 10.0],  
        "answer": 10.0
    },
    {
        "text": "Q8. 15 / 4 = ?",                      
        "options": [3.25, 3.5, 3.75, 4.0],   
        "answer": 3.75
    },
    {
        "text": "Q9. Rectangle ka area (6 x 7) = ?",   
        "options": [42, 36, 48, 13],         
        "answer": 42
    },
    {
        "text": "Q10. 3 x 2.5 = ?",                     
        "options": [7.5, 6.5, 7.0, 8.0],     
        "answer": 7.5
    },
]


# questions list wahi rakho jo aap ke paas hai (text, options, answer)

def get_number(prompt):
    """Number legi. Ghalat input par khud ko dobara call karti hai (recursion)."""
    text = input(prompt)
    try:
        return float(text)
    except ValueError:
        print("Number likho, jaise 27 ya 3.75\n")
        return get_number(prompt)


def ask_question(question, points=2):
    """Ek sawal poochti hai. Sahi par points, ghalat par 0 return karti hai."""
    print(question["text"])
    print("Options:", *question["options"], sep="   ")
    ans = get_number("Enter your answer: ")

    if ans == question["answer"]:
        print(f"Correct! +{points}\n")
        return points
    print(f"Wrong! Sahi jawab: {question['answer']}\n")
    return 0


def get_grade(score):
    if score >= 16:
        return "A - Very Good"
    elif score >= 10:
        return "B - Nice try"
    elif score >= 6:
        return "C - Keep working"
    return "Fail - Improvement chahiye"


def play(questions, points=2):
    score = 0
    for question in questions:
        score += ask_question(question, points)
    return score


def main():
    print("----W E L C O M E----\n")
    points = 2
    max_score = len(questions) * points

    score = play(questions, points)

    print("--R E S U L T--")
    print(f"Total score = {score} / {max_score}")
    print("Grade:", get_grade(score))
    print()


main()