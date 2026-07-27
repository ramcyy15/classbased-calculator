"""
Mini Project: Simple Console Calculator (Beginner Friendly)

Features:
- Class based calculator
- Basic operations
- Loop for repeated use
- History stored in a list
- Save and load history using a text file
- Simple error handling
"""


HISTORY_FILE = "calc_history.txt"

class Calculator:
    def __init__(self):
        self.num1 = 0
        self.num2 = 0
        self.history = []

    def loadhistory(self):
          with open(HISTORY_FILE, "r") as file:
                content = file.read()
                print(content)

    def savehistory(self):
          with open(HISTORY_FILE, "a") as file:
                for data in self.history:
                      file.write(f"\n{data}")
                print("Saving History...")
                 

    def calculate(self,choice):
        if choice == "1":
            num1 = int(input("Input num1: "))
            num2 = int(input("Input num2: "))
            answer = num1 + num2
            self.history.append(f"Addition: num1: {num1} num2: {num2} answer: {answer}")
            print("The answer is", answer)
            print()
        elif choice == "2":
                    num1 = int(input("Input num1: "))
                    num2 = int(input("Input num2: "))
                    answer = num1 - num2
                    self.history.append(f"Subtract: num1: {num1} num2: {num2} answer: {answer}")
                    print("The answer is", answer)
                    print()
        elif choice == "3":
                    num1 = int(input("Input num1: "))
                    num2 = int(input("Input num2: "))
                    answer = num1 * num2
                    self.history.append(f"Multiplication: num1: {num1} num2: {num2} answer: {answer}")
                    print("The answer is", answer)
                    print()
        elif choice == "4":
                    num1 = int(input("Input num1: "))
                    num2 = int(input("Input num2: "))
                    answer = num1 / num2
                    self.history.append(f"Division: num1: {num1} num2: {num2} answer: {answer}")
                    print("The answer is", answer)
                    print()






def main():
    calc = Calculator()
    is_calculator_running = True
    while is_calculator_running:
        print("Simple Calculator")
        print("1. Add")
        print("2. Subtract")
        print("3. Multiplication")
        print("4. Divide")
        print("5. Show History")
        print("6. Exit")

        choice = input("Choose your option: ")

        if choice in ["1","2","3","4"]:
            calc.calculate(choice)
        elif choice == "5":
              print("\n \nHistory:")
              calc.loadhistory() 
              print("\n___________________")   
        elif choice == "6":
              calc.savehistory()
              is_calculator_running = False
        else:
              print("Invalid Choice!")

if __name__ == "__main__":
    main()