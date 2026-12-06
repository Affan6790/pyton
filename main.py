print("=== Smart Day Planner ====")
print("Answer 3 Questions and i will plan your day\n")

day=input("What day is it? (Monday to Sunday): ").strip().capitalize()
weather=input("What is the weather? (sunny / rainy / cloudy): ").strip().lower()
homework=input("Is your homework done? (yes / no): ").strip().lower()

print("")
print(f"=== Your Plan for {day}===")
print("-" * 35)

if day in ("Saturday", "Sunday"):
    print("Day type    : Weekend - Enjoy yor free time!")
elif day=="Monday":
    print("Day type    : First Day of the week. pack your weekly planner")  
elif day=="Friday":
    print("Day type    : Last School day. Return Library books today.") 
elif day in ("Tuesday", "Wednesday", "Thursday"):
    print("Day type    : Regular School day. Stay focused!. ")  
else:
      print("Day type    : Day not recognised. pleaase check the speeling. ")   


if weather=="sunny" and homework=="yes":
    print("After School: Head to the park - great weather and homework is done!")
if weather=="rainy" or weather=="cloudy":
    print("Weather tip: Bring Umbrella - it may rain outside.")
if not(homework=="yes"):
    print("Homework     : Not done yet. Finish it before going out!")
if weather=="rainy"and not(homework=="yes"):
    print("Best plan  : Stay in, finish homework, then wath your favourite show.")
elif weather=="sunny" and homework=="yes" and not(day in("Saturday", "Sunday")):
    print("Best Plan  : All set for a great school day - you are prepared! ")
elif day in("Saturday", "Sunday") and weather=="sunny":
    print("Best Plan  : Take it one step at a time - you have got this! ")
print()
print("Plan complete - have a wonderful day!")

