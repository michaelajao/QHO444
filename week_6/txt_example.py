def display_chars(file_path, num_chars):
    with open(file_path) as file:
        data = file.read(num_chars)
        # print(data[:num_chars])
        print(f"The first {num_chars} characters are:")
        print(data)
        # file.close()
        # return data
        
    
def display_line(file_path):
    with open(file_path) as file:
        data = file.readline().strip()
        print("The first line is:")
        print(data)
        # return data
    
def display_text(file_path):
    with open(file_path) as file:
        data = file.read().strip()
        print("The full text is:")
        print(data)
        # return data
    
    
def run_task2():
    display_chars("library.txt", 5)
    print("---------------------------------")
    display_line("library.txt")
    print("---------------------------------")
    display_text("library.txt")
    
    
if __name__ == "__main__":
    run_task2()
    