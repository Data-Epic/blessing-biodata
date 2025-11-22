user_info = {}
count =0
END_PROGRAM = "STOP"
LIMIT = 10

while (count < LIMIT):
  
  print("Enter 'STOP' in any of the fields to end the program")
  
  name = input("Please enter your name: ")

  if name.upper() == END_PROGRAM:   #test if user wants to end the program
    break
  
  age = input("Enter your age: ")
  
  if age.upper() == END_PROGRAM: #test if user wants to end the program
    break
  else:
    age = int(age)
  
  gender = input("Enter your gender (M/Male or F/Female): ")
  
  if gender.upper() == END_PROGRAM: #test if user wants to end the program
    break
  elif gender.upper() == 'M' or gender.upper() == 'MALE':
    gender = "Male"
  elif gender.upper() == 'F' or gender.upper() == 'FEMALE':
    gender = "Female"
  else:
    gender = "Not Inputted"
    print("Invalid gender input for", name,". Default value set as 'Not inputted'")
  
  

  if age >3 and age <= 12:
    age_category = "Child"
  elif age >13 and age <= 19:
    age_category = "Teenager"
  elif age >20 and age <= 39:
    age_category = "Young Adult"
  elif age >40 and age <= 64:
    age_category = "Middle Aged"
  elif age >65:
    age_category = "Senior"
  else:
    age_category = "Invalid Age"

  user_info[name] = [age, age_category, gender]
  print ("User Information added \n=====================================")

  count += 1
  if (count == LIMIT): ##if user has entered up to the limit, the program confirms if he wants to enter more, if not, ends the program
    print("You have entered", LIMIT, "user information")
    willContinue = input("Do you want to enter more information? Yes/No: ")
    
    if willContinue.upper() == "YES":
      LIMIT = LIMIT+5
    else:
      break

print(user_info)