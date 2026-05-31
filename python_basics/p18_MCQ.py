from question import question 
question_prompt = [
     "what color are apples? \n(a)red b)yellow c)orange d)purple\n",
     "what color are banana? \n(a)red b)yellow c)orange d)purple\n",
     "what color are strawberries? \n (a)red b)yellow c)orange d)purple\n"
]
questions = [
    question(question_prompt[0],"a"),
    question(question_prompt[1],"b"),
    question(question_prompt[2],"a"),
]
def run_test(question):
    score = 0
    for question in questions:
        answer = input(question.prompt)
        if answer == question.answer:
            score +=1
    print(f"you got {score} for {len(questions)}")
run_test(questions)