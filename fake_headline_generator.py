#1-import the random module
import random

#2-creates subjects
subjects = [
    "Shahrukh Khan",
    "Salman Khan",
    "Akshay Kumar",
    "Amir Khan",
    "Ranbir Kapoor",
    "Shahid Kapoor",
    "Ranveer Singh",
    "Varun Dhawan",
    "Sidharth Malhotra",
    "Ayushmann Khurrana",
    "Vicky Kaushal",
]

actions = [
    "hanged",
    "shot",
    "stabbed",
    "beheaded",
    "executed",
    "killed",
    "murdered",
    "assassinated",
    "defeated",
    "captured",
]

places_or_things = [
    "prison",
    "hospital",
    "school",
    "university",
    "office",
    "home",
    "mall",
    "park",
    "gym",
    "restaurant",
]

#3 start the headline generation loop
while True:
    subject = random.choice(subjects)
    action = random.choice(actions)
    place_or_thing = random.choice(places_or_things)
    headline = f"Breaking News: {subject} {action} {place_or_thing}"
    print("\n" + headline)
    
    user_input = input("\nDo you want another headline? (y/n): ").strip() 

    if user_input.lower() != "y":
        print("\nGoodbye! Thank you for using the Fake Headline Generator! Have a fantastic day!")
        break

    
   

    
   