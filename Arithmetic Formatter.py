#** start of main.py **

def arithmetic_arranger(problems, show_answers=False):
   
    #No more than 5 problems
    if len(problems) > 5:
        return "Error: Too many problems."

    tops = []
    bottoms = []
    dashes = []
    answers = []

    for problem in problems:
        parts = problem.split() 

        #Each problem must have 3 parts: operand1 operator operand2
        if len(parts) != 3:
            return "Error: Invalid format."

        first, operator, second = parts

        #Operator must be '+' or '-'
        if operator not in ['+', '-']:
            return "Error: Operator must be '+' or '-'."

        #Numbers must only contain digits
        if not (first.isdigit() and second.isdigit()):
            return "Error: Numbers must only contain digits."

        #Numbers cannot be more than four digits
        if len(first) > 4 or len(second) > 4:
            return "Error: Numbers cannot be more than four digits."

        #Determine the width of each line
        width = max(len(first), len(second)) + 2
        top = first.rjust(width)
        bottom = operator + second.rjust(width - 1)
        dash = "-" * width
        #Format the lines
        tops.append(top)
        bottoms.append(bottom)
        dashes.append(dash)

        #If we want to display the answers
        if show_answers:
            if operator == "+":
                result = str(int(first) + int(second))
            else:
                result = str(int(first) - int(second))
            answers.append(result.rjust(width))

    #Arrange the problems to have 4 spaces between them
    arranged_problems = '    '.join(tops) + '\n' + '    '.join(bottoms) + '\n' + '    '.join(dashes)
    if show_answers:
        arranged_problems += '\n' + '    '.join(answers)
    return arranged_problems


print(f'\n{arithmetic_arranger(["32 - 698", "1 - 3801", "45 + 43", "123 + 49", "988 + 40"], True)}')

#** end of main.py **

