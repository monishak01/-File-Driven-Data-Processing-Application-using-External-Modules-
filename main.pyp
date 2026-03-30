import processor  
def read_file():     data = []
open("data.txt", "r") as file:         
for line in file:  
     with 
name, marks = line.strip().split(",")             
data.append((name, int(marks)))  
return data  
def display_data(data):     
print("\nStudent Data:")  
   for 
name, marks in data:         
print(name, "-", marks)  
def main():  
data = read_file()  
display_data(data)  
avg = processor.calculate_average(data)     
topper = processor.find_topper(data)  
print("\nAverage Marks:", avg)  
print("Topper:", topper[0], "-", topper[1])  
main() 
