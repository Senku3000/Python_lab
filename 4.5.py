foo = {'steps': 0, 'calories': 0, 'distance_km': 0, 'goal': 0, 'goal_reached': False}
def updt(stp):
    foo['steps'] = stp
    foo['calorie'] = 0.0182 * stp
    foo['distance_km'] = 0.00069357 * stp
    if foo['steps'] >= foo['goal']:
        foo['goal_reached'] = True
        print('congrats!')

updt(5000)
print(foo)