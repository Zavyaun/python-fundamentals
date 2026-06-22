# Day 1 Python Fundamentals
# Zavyaun Moore - Zero to Netflix

name = "Zavyaun"
age = 31
weight_lbs = 160.5
is_bulking = True
calories_per_day = 3000
did_train_today = True

print(name)
print(age)
print(weight_lbs)
print(is_bulking)
print(calories_per_day)
print(did_train_today)

print(type(name))
print(type(age))
print(type(weight_lbs))
print(type(is_bulking))
print(type(calories_per_day))
print(type(did_train_today))

current_weight = 160.5
goal_weight = 185.0
weight_to_gain = goal_weight - current_weight

print(f"{name}: {current_weight} lbs -> {goal_weight} lbs | {calories_per_day} cal/day | Trained today: {did_train_today}")

print("Pounds to gain:", weight_to_gain)
print(f"Goal: gain {weight_to_gain} lbs to reach {goal_weight}")
print(f" Current weight: {current_weight} lbs. Eating {calories_per_day} calories per day to reach goal weight of {goal_weight}.")