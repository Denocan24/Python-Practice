number1 = int(input("Please print a number: "))
number2 = int(input("Please print a number: "))
number3 = int(input("Please print a number: "))
guessAddition = number1 + number2 + number3
guessExtraction = number1 - number2 - number3
guessMultiplication = number1 * number2 * number3
guessDivision = number1 / number2 / number3
print(number1, " + ", number2, " + ", number3, " = ", guessAddition)
print(number1, " - ", number2, " - ", number3, " = ", guessExtraction)
print(number1, " x ", number2, " x ", number3, " = ", guessMultiplication)
print(number1, " % ", number2, " % ", number3, " = ", guessDivision)

if number2 != 0 and number3 != 0:
    divisionResult = number1 / number2 / number3
    print(f"{number1} / {number2} / {number3} = {divisionResult}")
else:
    print("Division is not possible because a number is zero.")