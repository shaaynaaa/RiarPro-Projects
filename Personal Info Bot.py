print("--- Personal Profile Builder ---")

first_name = input("Enter your first name: ")
last_name = input("Enter your last name: ")
birth_year_input = input("Enter your birth year (YYYY): ")
hobby = input("What is your absolute favorite hobby? ")

full_name = f"{first_name} {last_name}".title()

birth_year = int(birth_year_input)
current_year = 2026
calculated_age = current_year - birth_year


print("Schooling Tiers: 1 (Primary), 2 (Secondary), 3 (Higher Secondary), 4 (College)")
edu_tier = input("Enter the number for your current education level: ")


if edu_tier == "1":
    student_badge = " Junior Explorer (Primary School)"
    academic_focus = "Building core logic and foundational studies."
    
elif edu_tier == "2":
    student_badge = "Intermediate Scholar (Secondary School)"
    academic_focus = "Preparing for advanced boards and skill tracks."
    
elif edu_tier == "3":
    student_badge = " Senior Academic (Higher Secondary)"
    academic_focus = "Specializing in stream-specific disciplines."
    
elif edu_tier == "4":
    student_badge = " Higher Ed Learner (College / University)"
    academic_focus = "Professional research and career preparation."
    
else:
    # A fallback safety badge if they type a wrong number
    student_badge = "🚀 Lifelong Learner (Custom Education Track)"
    academic_focus = "Self-paced study and personal skill growth."

print(f"         USER PROFILE: {full_name.upper()} ")
print("*"*50)
print(f" Full Name:  {full_name}")
print(f" Current Age:   {calculated_age} years old (Estimated)")
print(f" Primary Hobby: {hobby.capitalize()}")
print(f" Student Status: {student_badge}")
print(f" Academic Focus: {academic_focus}")
print("*"*50)