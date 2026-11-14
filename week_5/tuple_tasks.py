def likelihood():
    likelihoods = (50, 38, 27, 99, 4)
    return min(likelihoods)

def run_task1():
    result = likelihood()
    print(f"Minimum likelihood of falling: {result}%")
    
run_task1()