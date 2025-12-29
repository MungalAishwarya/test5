current_year=2025
year_of_birth=int(input("Enter year of birth:"))
age=current_year-year_of_birth
if(age>=18):
    print("adult")
else:
    print("minor")