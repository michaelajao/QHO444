def likelihood():
    likelihoods = (50, 38, 27, 99, 4)
    return min(likelihoods)

def likelihood_min_max():
    likelihoods = (50, 38, 27, 99, 4)
    return min(likelihoods), max(likelihoods)

def run_task1():
    result = likelihood()
    print(f"Minimum likelihood of falling: {result}%")
    
run_task1()

def run_task2():
    result = likelihood_min_max()
    print(f"Minimum likelihood of falling: {result[0]}%")
    print(f"Maximum likelihood of falling: {result[1]}%")

run_task2()


# Returns a list of teachers with tuples
def list_of_teachers():
  return [ ("Drishty", "Course Leader"),  ("Darren", "Module Leader") ]

list_of_teachers()
print(list_of_teachers())