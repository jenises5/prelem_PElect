#Create a function that accepts a String as a parameter
#and then add that string to a list.
#Every time the function called, after inserting the new list, the list content are displayed.

my_list=[]

def add_and_display(string):
    my_list.append(string)
    print(my_list)

 
add_and_display("apple")
add_and_display("banana")
add_and_display("manggo")
