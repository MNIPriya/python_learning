try:
    num = int(input("enter a number"))
    print(num)
except:
    print("invalid input ")
# reading file 
#employee_file =  open("employeelist.txt","r")
#print(employee_file.readable())
#print(employee_file.readline())
#print(employee_file.readline())
#print(employee_file.readlines())
#print(employee_file.readlines()[0])
#employee_file.close()
#writing and appending
employee_file =  open("employeelist.txt","a")#w instead of a it will overwrite the file   
employee_file.write("jae - CEO")
employee_file.close()
web_file =  open("index.html","w")#this creates a new file 
web_file.write("<h1> this is a heading </h1>")