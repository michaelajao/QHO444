def display_chars(file_path, num_chars):
    with open(file_path, 'r') as file:
        data = file.read(num_chars)
        print(f"The first {num_chars} characters are:")
        print(data)

def display_line(file_path):
    with open(file_path, 'r') as file:
        print("The first line is:")
        data = file.readline()
        print(data)
        
        
def display_text(file_path):
    with open(file_path, 'r') as file:
        data = file.read()
        print("The Full Text is:")
        print(data)
        
def run_task2(file_path):
    display_chars(file_path, 5)
    display_line(file_path)
    display_text(file_path)
    
if __name__ == "__main__":
    run_task2("library.txt")