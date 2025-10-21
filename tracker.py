import datetime

print("-----------------------")
print("        Welcome to the Daily Calorie Tracker        ")
print("------------------------")
print("This tool helps you record your meals and calories,")
print("compare against your daily calorie limit, and save logs.")
print("-------------------------\n")

meals = []
calories = []

num_meals = int(input("How many meals did you have today? "))

for i in range(num_meals):
    meal_name = input(f"\nEnter the name of meal #{i+1}: ")
    cal_value = float(input(f"Enter calories for {meal_name}: "))
    meals.append(meal_name)
    calories.append(cal_value)

total_calories = sum(calories)
average_calories = total_calories / len(calories)
limit = float(input("\nEnter your daily calorie limit: "))

if total_calories > limit:
    status_message = " You have exceeded your daily calorie limit!"
else:
    status_message = "Great job! You are within your daily calorie limit."

print("\n---- Daily Calorie Summary ----")
print(f"{'Meal Name':<15}{'Calories':>10}")
print("-" * 30)

for meal, cal in zip(meals, calories):
    print(f"{meal:<15}{cal:>10.2f}")

print("-" * 30)
print(f"{'Total:':<15}{total_calories:>10.2f}")
print(f"{'Average:':<15}{average_calories:>10.2f}")
print("-" * 30)
print(status_message)
print("-----------------------------------\n")

save = input("Do you want to save this session report? (yes/no): ").lower()

if save == "yes":
    filename = "calorie_log.txt"
    with open(filename, "w") as file:
        file.write("Daily Calorie Tracker Log\n")
        file.write(f"Date & Time: {datetime.datetime.now()}\n")
        file.write("-" * 40 + "\n")
        for meal, cal in zip(meals, calories):
            file.write(f"{meal:<15}{cal:>10.2f}\n")
        file.write("-" * 40 + "\n")
        file.write(f"Total: {total_calories:.2f}\n")
        file.write(f"Average: {average_calories:.2f}\n")
        file.write(f"Daily Limit: {limit:.2f}\n")
        file.write(status_message + "\n")
    print(f"\nSession saved to {filename}")
else:
    print("\nReport not saved. Goodbye!")

print("---------------------------")
print("Thank you for using the Daily Calorie Tracker!")
print("---------------------------")
