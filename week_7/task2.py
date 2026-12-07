def observed_items():
    observations = []
    for observation in range(7):
        print("please enter an observation: ")
        observations.append(input())
        print(observations[observation])
    return observations

def run_task2():
    print("Counting observations............")
    
    observations = observed_items()
    set = {}
    for observation in observations:
        count = observations.count(observation)
        set[observation] = count
    for observation, count in set.items():
        
        print(f"{observation} observed {count} times")
        
        
run_task2()
        
        
