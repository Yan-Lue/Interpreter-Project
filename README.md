# HS25_SoCo-group_046-a2

# Creating an Interpreter Project (Software Construction HS25, University of Zurich) 

## Description

For this project our task was to create our own interpreter inside Python to be able to run .lgl (little german language) files, which are written in a .json format. The interpreter affords setting/getting variables and functions, doing basic arithmetic, comparison and boolean operations and provides loop support. Furthermore, different support for arrays and sets is provided and extended with the support of functional programming elements such as "map", "reduce" or "filter". This is rounded off with the implementation of a "--trace" command line, that can be used to add visual tracing functionality, allowing debugging and much more. To demonstrate the different functionalities, four different .lgl files are provided in the repository (please refer to the section "Usage" and "Summary of Demonstration Choices" for more information). Please refer to the following sections to learn more about all the different functionalities, the design choices made and the intended usage.

## Usage

To use the interpreter, please change to the correct directory and use the following command structure:

python interpreter.py *filename*.lgl, where filename can either be extensions, data_structures, functional or tracing depending on what demonstration is desired.

Only the tracing.lgl file is intended to be used in the following way: python interpreter.py --trace tracing.lgl

## Summary of Design Choices in the interpreter.py File

*Sidenote: The following description only considers implementations, which are part of the assignment or changes to the original inclass code that were made. The parts taken from the lecture and have not been changed remain uncommented.*

Generally speaking, we decided to add descriptive messages to the assert statements so the user can directly identify the potential error of the input.

- do_set: We decided to combine the normal set function from class with the set function for arrays, because setting a variable takes two arguments (name of variable and value) and changing an element in a list takes three (list, index and value). With the if else statement we decide if we want to change an index in a list or set a variable inside our environment.

- do_get: Equal to the do_set function, we used the same property of the number of arguments that need to be passed to decide between getting an index from a list or getting a variable or rather its value out of our environment.

- do_multiplication/division/power/modulo (ARITHMETIC OPERATIONS): As for all the defined functions we decided to first check if the correct number of arguments was passed. Afterward the two passed arguments are saved with the first one being the "left" one (left factor/dividend/base etc.) and the second being the "right" one (right factor/divisor/exponent etc.). By passing them into the "do" function the goal is to get only their numerical value even if the user decides to pass a function in the beginning. With the two variables set, it is checked if both are numerical values or if there was a wrong input. In the end the operation is executed and returned

- do_less(_or_equal)_than/greater(_or_equal)_than/(not)_equal (COMPARISON OPERATIONS): In the same way as before the number of arguments is checked, the numerical values are calculated with the do function, both values are checked if they are numerical and the comparison is eventually executed. In the end a boolean (True or False) is returned, which can later be used for the boolean operations

- do_AND/OR/NOT (BOOLEAN OPERATIONS): For the boolean operations we decided to only accept boolean values and no 1 or 0 as input to make it more uniform with the results of the comparison operations where booleans are returned. The rest of the design is the same as with the other operations implemented before. Only here, before the comparison, it is checked if both arguments are booleans or in the case of "NOT" if the only argument was passed and evaluates to a boolean. In the end the boolean operation is executed and a new boolean is returned. 

- do_map: For the do_map function we again decided on first checking to see if the correct number of arguments were passed by the user. Of the two arguments the first one should be the array and the second one a user defined function that calculates the mapped values. These two are then saved as variables by passing them in the do() function. Afterward the array is checked for the correct type (list) and if every value is numerical as stated in the OLAT forum. The func variable is checked if it is a list and the first element of the list is the string "func" as user created functions are saved in this specific format in the environment. This procedure is the same as already used in class within the do_call function. Then, variables for both parameters and the body of the function are set, and it is checked if only one parameter is required as else the single elements can't be mapped correctly as only single parameters can be passed. Finally, a result array is created and for each element of the array the function is applied. The procedure to do so is the same as in the do_call function where a local_env is created by zipping together the parameter and the element and appended to the environment stack. The single result is calculated by passing the body in the do() function and then appended to the result array. In the end it is necessary to pop the local_env from the envs stack as it is not needed anymore. After all iterations the result array is returned.

- do_reduce: The do_reduce function starts in the same way as the do_map function. It is checked that only an array and an operation to reduce the function to one value is passed. Afterward, each element of the array is checked if it is a numerical value. Furthermore, the operation needs to be in the OPS dictionary to make sure it is a correctly defined operation. If so, the func variable is set to the corresponding function saved in the dictionary with the key of the operation. This is the same procedure as in the do() function from class. In the end, the first value of the array is always passed to the function together with the next element that has not been passed yet. This behavior simulates always e.g. adding the first two elements of an array with the first element being the result of the previous operation until only one element is left. With our chosen design we make sure that the initial array is not modified as the result is stored separately and the values are passed to the func in order. In the end, the result is returned as a single numerical value. 

- do_filter: Our comparison operations check if num1 has the checked relationship with num2. To use our own comparison operations, we add an index 1 via insert, so we don't have to use temporary variables to switch our comparison value to index 2 (num2). Then we use the for loop to check every element, adding them to a new list, if true.

- do_does_until: This function implements the lgl equivalent to a while-loop. It takes two arguments (else AssertionError), the first one is the operation, that is to be repeated by the loop and the second one is the end condition (operation that must evaluate as a boolean). The code initiates a while-loop inside of which the operation given as argument gets executed, the result is updated with the new value and thereafter the end condition is evaluated. If the end condition is met (True) the loop stops and the result is returned, if not it keeps going. We specifically named the function do_does_until, because of the fact that "do_" is removed from the function name when a function is stored in OPS and we didn't want it to be stored as just "until". 

- do_create_array: Since the array had to be initialized with only zeros as values and a specific length, we made use of Pythons builtin option to multiply a single list element 0 with the length we wanted to create an array.

- do_length: We used the length() function so we could use our own do_length function not only for the length of the array, but also all elements we wish to check its length. 

- do_concatenate: Concatenation without sorting can be done easily with the add function of python. We only had to check if both the arguments were lists and then add them together.

- do_create_set: Sets and dictionaries use the same kind of brackets, so using {} would create a dictionary and not a set, that's why we used set() to create a set.

- do_insert: We decided to use a separate function to insert into a set to not overload the do_set function and have better readability inside the .lgl files since set as a type and set as an operation exist. Other than in arrays, a set can have letters or numbers, therefore an additional assertion for the type of value wasn't needed.

- do_check_set: The same way to check if an element is in a list, we can check if an element is in a set using "in".

- do_merge: We decided to use the union() function instead of the update() function, so none of the original sets would be changed, and they could be used in other instances again. Union combines two sets into a new set, whereas update would overwrite the called set with the combination of the two.

- do: In the do function we decided to add further support for setting different types of variables that aren't just integers. This made our demonstrations easier as we could directly set arrays or booleans to show our implemented operations. The first if-statement checks if an int, float, str or bool were passed and directly sets/returns the variable. The second one first checks if an empty list/set/dict was passed as elsewise the program would crash as it can't read empty braces. Then, the inclass code is applied where it is checked if the passed operation is correct/exists.  

### Summary of Design Choices in the interpreter.py File - Tracer

We used two main parts to trace our functions, the one part in the main function and the tracer function itself. We found the idea of this tracing functionality here: https://stackoverflow.com/questions/8315389/how-do-i-print-functions-as-they-are-called.

- main: We check if "--trace" is contained in the commandline, if so, we delete it and run a profile function sys.setprofile(), which is automatically called on different events like call, return, exception etc., it passes the frame, the event and also the arguments to our function tracer.
 
- tracer: The so-called frame contains memory-address, name of the function etc. of every function that is called. To get the name of our function, we need to specify, that we want the code object (f_code) and from that the name (co_name). We added a list of banned functions, that we don't want to trace, we decided on a global list, so we can add or delete functions from it in an easy manner. We also added a simple timer, that saves the unique frame id and the start time inside a dictionary with each call. id() returns a unique id for an item, in a prior approach we tried to make function_name an id, but since in nested calls a function could be called more than once, it would break, since the id of the function name would always be the same, using the frame, which is unique by its own and making it an id we were able to fix that. When the function returns it's value, we can delete the start time out of the dictionary, because we don't need it anymore, and the difference between end time and start time is our runtime, which we display as microseconds, because even though it's not the most common, we thought it showed the best numeric values. We decided to print call and return to have a clear overview, apart from the indentation, on which function is being called and which is returned. The parameter arg is not needed in our case, it would just pass the arguments that are given to a function, but since setprofile() passes them, tracer still has them.

## Summary of Design/Demonstration Choices in the different .lgl Files

- extensions.lgl: The "extensions" file demonstrates all newly integrated arithmetic, comparison and boolean operations as well as three examples od do...until loops. For the arithmetic and comparison operations we decided to apply them to the same two numerical variables as described when printing the content of the file. For the comparison operations booleans were used directly as this is how the intended use is for more elaborate algorithms. The three algorithms show: (1) a continuous subtraction until 0 or 1 is reached to show if a number is even or odd, (2) the sum of all numbers up to a given number (here up to 4, so 1+2+3+4=10), (3) the bites it takes to eat a certain amount of cookies with one cooking taking three bites to eat.

- data_structures.lgl: The "data_structures" file demonstrates the creation, setting and getting values at certain indices, getting the size of and the concatenation of arrays. Furthermore, it shows the creation, insertion of values, checking if values exist, getting the size and the concatenation of sets (here in contrast to the arrays, no duplicate values can occur). 

- functional.lgl: The "functional" file demonstrates the implementation of the map, reduce and filter functions. The map function is presented by squaring all elements of an array and returning them. As for the reduce function, the result of all numbers multiplied is returned. Lastly, the filter function filters out all elements of an array that are greater than 10 in this case. However, all of these examples can be modified with different user defined functions. 

- tracing.lgl: The "tracing" file is designed to be run with the --trace command to demonstrate the visual tracing functionality. It combines operations from all other demo files into a single script to show how the tracer handles different types of operations. It includes arithmetic operations, a map operation with a user-defined function (sq_func), and a reduce operation with a built-in operation (addition). One function (add_cubes) calls another user-defined function (get_cube) multiple times. A does_until loop calls a custom function (inc) in its body, showing how the tracer handles repeated function calls in a loop.


## Use of generative AI

AI was used in the following cases: We used an AI assisted approach for our first implementation of the --tracing functionality. The AI was used to provide a broad framework, that we could use to build our own solution on top of. It featured a call-stack in the form of a list of dictionaries for each recorded function call and three separate functions (start_tracing, end_tracing, print_trace_results), which were called inside do, do_call and main respectively. After having finished this first implementation we concluded that our solution relied to heavily on AI and thus we scrapped it and took a new/different approach (without AI use), which resulted in the version that is implemented now. 

Link: https://chat.deepseek.com/share/xg7glerwg59h2z27yx


## Authors 

- Yannic Lüthi (21-100-888)
- Danilo Ruggieri (24-700-460)
- Janik Altmann (24-715-641)


## Project status

The project folder is currently handed in for grading and can later be further adapted to match the feedback.
