def anyGOAL(g):
    actions = []
    
    # Base case when g equals 1
    if g == 1:
        actions.insert (0, "No left")
        actions.insert (0, "No right")
        return actions
    
    # Loop while g is greater than 1
    while g > 1:
        if g % 2 == 0:
            actions.insert(0, "Left")
            g = g // 2
        else:
            actions.insert(0, "Right")
            g = (g - 1) // 2
            
    return actions
value = 1
actions = anyGOAL(value)
print("Goal Value searched", value)
print("Goal Value found by moving:", actions)
