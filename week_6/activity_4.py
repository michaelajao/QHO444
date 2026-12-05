def search_books(file_path):

    print("Searching...")
    sections = ""
    books = "Books:\n"
    
    with open(file_path, 'r') as file:
        for line in file:
            if line.startswith("Section:"):
                sections = sections + line
                sections += "\n"
            else:
                books += line
                books += "\n"
                    
    print("Done")
    return f"{sections}\n\n{books}"
    
        
def save(file_path, str_data):
   print("Saving...")
   with open (file_path, 'w') as file:
       file.write(str_data) 
   print("Done")
       
       
       
def run_task4():
   data = search_books("books.txt")
   save("section-books.txt", data)
    
    
if __name__ == "__main__":
    run_task4()