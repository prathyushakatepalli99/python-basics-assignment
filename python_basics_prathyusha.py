#Task 1 : Variables and Data Types Create variables to store a person's name (string), age (integer), height in meters (float), and whether they are a student (boolean). Print all four values in a single print() statement.
name = "Prathyusha"
age = 24
height = 5.6
is_student = False

print(name , age , height , is_student)


#Task 2 : tring Formatting Using the variables from Task 1, print a sentence in the following format: Name: <name> | Age: <age> | Height: <height> | Student: <is_student>
print( "Name:",name ,"|","Age:",age , "|","Height:",height,"|","Student:",is_student)

#Task 3 :
# Arithmetic Operations Using the age variable, calculate and print:
# Age in months
# Age in days (assume 365 days/year)
# The remainder when age is divided by 7
# Age raised to the power of 2

age_in_months = age*12
print(age_in_months)
age_in_days = age_in_months*365
print(age_in_days)
remainder = age%7
print(remainder)
power_of_age = age**2
print(power_of_age)

