def welcome():
    print("     Welcome to the Daily Calorie Tracker App!     ")
    print("This tool helps you record your meals and calories,")
    print("and tells you if you're within your daily limit.")
    print("--------------------------\n")

def collect_data():
    meals = []
    calories = []
    n = int(input("How many meals did you have today? "))
    for i in range(n):
        print("\nMeal", i + 1)
        meal_name = input("Enter meal name: ")
        cal = float(input("Enter calories for this meal: "))
        meals.append(meal_name)
        calories.append(cal)
    return meals, calories

def calculate(meals, calories):
    total = sum(calories)
    average = total / len(calories)
    return total, average

def check_limit(total):
    limit = float(input("\nEnter your daily calorie limit: "))
    if total > limit:
        print("\nYou have exceeded your daily calorie limit!")
    else:
        print("\nYou are within your daily calorie limit. Great job!")

def show_summary(meals, calories, total, average):
    print("\n-------- Daily Summary -------")
    print("Meal Name\tCalories")
    for i in range(len(meals)):
        print(meals[i], "\t", calories[i])
    print("Total:\t\t", total)
    print("Average:\t", round(average, 2))


def main():
    welcome()
    meals, calories = collect_data()
    total, average = calculate(meals, calories)
    show_summary(meals, calories, total, average)
    check_limit(total)
    print("\nThank you for using the Daily Calorie Tracker!")

main()
