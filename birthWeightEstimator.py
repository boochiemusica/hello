import math
print("Welccome to the birth weight estimation calculator. You must be in your third trimester to calculate.")
gestWeeks = int(input("Input WEEKS pregnant (days on top of this later): "))
gestDays = int(input("Input extra days pregnant: "))
gestAge = (gestWeeks*7)+gestDays
sex = str(input("Enter M for male, F for female, U for unsure: "))
sex = sex.lower
if sex == "m":
    sexNum = 1
elif sex == "f":
    sexNum = -1
else:
    sexNum = 0
feet = int(input("Input your height in feet (enter inches on top of this later): "))
inches = int(input("Enter number of inches on top of feet: "))
cm = ((feet*12)+inches)*2.54
twentySix = (int(input("Enter how much you weighed at or around 26 weeks in pounds: ")))/2.2
thirdWeight = int(input("Enter how many pounds you have gained in the third trimester: "))
thirdDays = gestAge-196
thirdRate = thirdWeight/thirdDays
births = (int(input("Enter how many times you have already given birth: "))+1)
grams = gestAge*(9.38+(.264*sexNum)+(.000233*cm*twentySix)+(4.62*thirdRate*births))
lbs = math.floor(grams/453)
oz = round(grams%453/16)
print("Your baby's estimated birth weight is:")
total = str(lbs) + " lbs " + str(oz) + " oz"
print(total)
print("Congrats on your new family!")
