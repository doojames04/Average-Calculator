#INSRUCTIONS FUNCTION
    #Display the instructions out to the user
#END FUNCTION

#POPULATE LIST
    #create an empty list
    #ask user for ten values to populate the list
    #ise a loop to iterate over the list and store in the values.
    #Display "list populated" after values are stored in to the list.
    #Return the list from the function
#END FUNCTION


#CALCULATE AVERAGE FUNCTION
    #Acess the list pass in to the function as an argument.
    #Use a loop to iterate over the list and sum up the values
    #Calculate the average using sum divded by total number of values in the list.
    #Loop through the list and determine which values are less then the average and print them out
#END FUNCTION


#MAIN FUNCTION
    #CALL THE INSTRUCTIONS FUNCTION
    #CALL the poplulate lists function and store the returned list in to a variablel.
    #call the calculate average function and pass in the list as an argument.
#END FUNCTION



#Start Coding
def insutructions():
    """This function displays the instructions to the user"""
    print("The program will ask the you for 10 numbers \n and it wil determine the average \n then it will display the numbers less then the average")
    print('****************************')


def generate_list():
    """This function will ask the user for ten values store them in to a list and return the list"""
    numbers = []

    #using a loop to iterate over the list and ask the user for a value to store in to it.
    for val in range(10):
        numbers.append(int(input(f'Enter Number {val+ 1}: ')))

    print('List populated')
    #return the list to where it was called in the program
    return numbers

def calculate_average(num_list):
    """Take in the list and calculate the average"""
    #using this variable to keep a running total of the values in this list.
    total=0
    #using enhanched for loop because want to loop format to iterate.
    #no need to use range function in this instance.
    for num in num_list:
        #sum up the values
        total = total + num

    #calculate the average
    avg = total/len(num_list)

    for val in num_list:
        if val < avg:
            print(f'Number {val} is less than the average value if {avg}')


def main():
    """This is the main function of the program and calls the other functions"""
    #call the instructions function
    insutructions()
    #call the genrate list function
    numbers_list = generate_list()
    #calling the calulate average function and passing in the list as an arguement
    #when we pass in an argument to a function that has been desgined with a paramater
    #The argument (List) gets copied in to the parameter
    calculate_average(numbers_list)


#calling the main function to execture the script
main()
