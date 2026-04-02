import json
import sys
import time


env = dict()

# Global Variables for Tracer
banned_func = ["do", "do_set", "do_get", "__init__", "load", "decode", "raw_decode", "loads", "<module>", "do_seq", "env_set", "env_get"]
timer = {}

def do_set(args,envs):
    if len(args) == 2:
        assert isinstance(args[0],str), f"Variable name must be of type str, got {type(args[0]).__name__}."
        var_name = args[0]
        var_value = do(args[1],envs)
        env_set(var_name, var_value, envs)
        return var_value
    elif len(args) == 3:
        assert isinstance(args[1], int), f"Index must be of type int, got {type(args[1]).__name__}."
        lst = do(args[0], envs)
        index = args[1]
        value = args[2]
        assert isinstance(value, int | float), f"Value must be a numerical value, got {type(value).__name__}."
        lst[index] = value
        return None
    else:
        raise AssertionError(f"Two or three arguments expected, got {len(args)}.")


def env_set(name, value, envs):
    assert isinstance(name, str)
    envs[-1][name] = value 

    
def do_get(args,envs):
    if len(args) == 1:
        assert isinstance(args[0],str), f"Variable name must be of type str, got {type(args[0]).__name__}."
        var_name = args[0]
        return env_get(var_name, envs)
    elif len(args) == 2:
        assert isinstance(args[1], int), f"Index must be of type int, got {type(args[1]).__name__}."
        list = do(args[0], envs)
        index = args[1]
        return list[index]
    else:
        raise AssertionError(f"One or two arguments expected, got {len(args)}.")


def env_get(name, envs):
    assert isinstance(name, str), f"Variable name must be of type str, got {type(name).__name__}."
    for env in reversed(envs):
        if name in env:
            return env[name]
    assert False, f"Unknown variable {name}"

def do_seq(args,envs):
    for each_ops in args:
        res = do(each_ops,envs)
    return res


# Inclass Operations
def do_addition(args,envs):
    assert len(args) == 2, f"Only two arguments can be passed, received {len(args)}"
    left = do(args[0],envs)
    right = do(args[1],envs)
    assert isinstance(left, int|float) and isinstance(right, int|float), f"Both arguments must be of type int or type float, got {type(left).__name__} and {type(right).__name__}"
    return left + right

def do_absolute_value(args,envs):
    assert len(args) == 1, f"Only one argument can be passed, received {len(args)}"
    value = do(args[0],envs)
    assert isinstance(value, int|float), f"Argument must be of type int or type float, got {type(value).__name__}"
    if value >= 0:
        return value
    return -value

def do_subtraction(args,envs):
    assert len(args) == 2, f"Only two arguments can be passed, received {len(args)}"
    left = do(args[0],envs)
    right = do(args[1],envs)
    assert isinstance(left, int|float) and isinstance(right, int|float), f"Both arguments must be of type int or type float, got {type(left).__name__} and {type(right).__name__}"
    return left - right

# Arithmetic Operations
def do_multiplication(args, envs):
    assert len(args) == 2, f"Only two arguments can be passed, received {len(args)}"
    factor1 = do(args[0], envs)
    factor2 = do(args[1], envs)
    assert isinstance(factor1, int|float) and isinstance(factor2, int|float), f"Both arguments must be of type int or type float, got {type(factor1).__name__} and {type(factor2).__name__}"
    return factor1 * factor2


def do_division(args, envs):
    assert len(args) == 2, f"Only two arguments can be passed, received {len(args)}"
    dividend = do(args[0], envs)
    divisor = do(args[1], envs)
    assert isinstance(dividend, int|float) and isinstance(divisor, int|float), f"Both arguments must be of type int or type float, got {type(dividend).__name__} and {type(divisor).__name__}"
    return dividend / divisor


def do_power(args, envs):
    assert len(args) == 2, f"Only two arguments can be passed, received {len(args)}"
    base = do(args[0], envs)
    exponent = do(args[1], envs)
    assert isinstance(base, int|float) and isinstance(exponent, int|float), f"Both arguments must be of type int or type float, got {type(base).__name__} and {type(exponent).__name__}"
    return base ** exponent


def do_modulo(args, envs):
    assert len(args) == 2, f"Only two arguments can be passed, received {len(args)}"
    dividend = do(args[0], envs)
    divisor = do(args[1], envs)
    assert isinstance(dividend, int|float) and isinstance(divisor, int|float), f"Both arguments must be of type int or type float, got {type(dividend).__name__} and {type(divisor).__name__}"
    return dividend % divisor

# Comparison Operations
def do_less_than(args, envs):
    assert len(args) == 2, f"Only two arguments can be passed, received {len(args)}"
    num1 = do(args[0], envs)
    num2 = do(args[1], envs)
    assert isinstance(num1, int|float) and isinstance(num2, int|float), f"Both arguments must be of type int or type float, got {type(num1).__name__} and {type(num2).__name__}"
    return num1 < num2      # returns True if less 


def do_greater_than(args, envs):
    assert len(args) == 2, f"Only two arguments can be passed, received {len(args)}"
    num1 = do(args[0], envs)
    num2 = do(args[1], envs)
    assert isinstance(num1, int|float) and isinstance(num2, int|float), f"Both arguments must be of type int or type float, got {type(num1).__name__} and {type(num2).__name__}"
    return num1 > num2      # returns True if greater 


def do_less_than_or_equal(args, envs):
    assert len(args) == 2, f"Only two arguments can be passed, received {len(args)}"
    num1 = do(args[0], envs)
    num2 = do(args[1], envs)
    assert isinstance(num1, int|float) and isinstance(num2, int|float), f"Both arguments must be of type int or type float, got {type(num1).__name__} and {type(num2).__name__}"
    return num1 <= num2     # returns True if less or equal


def do_greater_than_or_equal(args, envs):
    assert len(args) == 2, f"Only two arguments can be passed, received {len(args)}"
    num1 = do(args[0], envs)
    num2 = do(args[1], envs)
    assert isinstance(num1, int|float) and isinstance(num2, int|float), f"Both arguments must be of type int or type float, got {type(num1).__name__} and {type(num2).__name__}"
    return num1 >= num2     # returns True if greater or equal


def do_equal(args, envs):
    assert len(args) == 2, f"Only two arguments can be passed, received {len(args)}"
    num1 = do(args[0], envs)
    num2 = do(args[1], envs)
    assert isinstance(num1, int|float) and isinstance(num2, int|float), f"Both arguments must be of type int or type float, got {type(num1).__name__} and {type(num2).__name__}"
    return num1 == num2     # returns True if equal


def do_not_equal(args, envs):
    assert len(args) == 2, f"Only two arguments can be passed, received {len(args)}"
    num1 = do(args[0], envs)
    num2 = do(args[1], envs)
    assert isinstance(num1, int|float) and isinstance(num2, int|float), f"Both arguments must be of type int or type float, got {type(num1).__name__} and {type(num2).__name__}"
    return num1 != num2     # returns True if not equal


# Boolean Operations
def do_AND(args, envs):
    assert len(args) == 2, f"Only two arguments can be passed, received {len(args)}"
    arg1 = do(args[0], envs)
    arg2 = do(args[1], envs)
    assert isinstance(arg1, bool) and isinstance(arg2, bool), f"Both arguments must be of type bool, got {type(arg1).__name__} and {type(arg2).__name__}"
    return arg1 and arg2


def do_OR(args, envs):
    assert len(args) == 2, f"Only two arguments can be passed, received {len(args)}"
    arg1 = do(args[0], envs)
    arg2 = do(args[1], envs)
    assert isinstance(arg1, bool) and isinstance(arg2, bool), f"Both arguments must be of type bool, got {type(arg1).__name__} and {type(arg2).__name__}"
    return arg1 or arg2


def do_NOT(args, envs):
    assert len(args) == 1, f"Only one argument can be passed, received {len(args)}"
    arg1 = do(args[0], envs)
    assert isinstance(arg1, bool), f"Argument must be of type bool, got {type(arg1).__name__}"
    return not arg1


# Map Function Implementation
def do_map(args, envs):
    assert len(args) == 2, f"Only one array and one function can be passed, received {len(args)} arguments"
    array = do(args[0], envs)
    func = do(args[1], envs)

    assert isinstance(array, list), f"First argument needs to be an array, got {type(array).__name__}"
    for element in array:
        assert isinstance(element, int|float), f"The array can only hold numerical values, got {type(element).__name__}"
    assert isinstance(func, list) and func[0] == "func", f"Second argument needs to be a function"

    parameters = func[1]
    body = func[2]
    assert len(parameters) == 1, f"Only one parameter can be passed to the map function"

    result = []
    for element in array:
        local_env = dict(zip(parameters, [element])) # same approach as in do_call
        envs.append(local_env)
        res = do(body, envs)
        result.append(res)
        envs.pop()

    return result


# Reduce Function Implementation
def do_reduce(args, envs):
    assert len(args) == 2, f"Only one array and one function name can be passed, received {len(args)} arguments"
    array = do(args[0], envs)
    operation = do(args[1], envs)

    assert isinstance(array, list), f"First argument needs to be an array, got {type(array).__name__}"
    for element in array:
        assert isinstance(element, int|float), f"The array can only hold numerical values, got {type(element).__name__}"
    assert isinstance(operation, str), f"Second argument needs to be of type str, got {type(operation).__name__}"
    assert operation in OPS, f"Unknown operation {operation}"
    func = OPS[operation]

    result = array[0]
    for i in range(1, len(array)):
        result = func([result, array[i]], envs)

    return result


# Filter Function
def do_filter(args, envs):
    assert len(args) == 2, f"Only two arguments can be passed, received {len(args)}."
    array = do(args[0], envs)
    operation = args[1]

    assert hasattr(array, "__iter__"), f"First argument needs to be iterable, got {type(array).__name__}."
    assert isinstance(operation, list), f"Second argument needs to be of type str, got {type(operation).__name__}."
    for element in array:
        assert isinstance(element, int|float), f"The array can only hold numerical values, got {type(element).__name__}."

    operation.insert(1, 0)

    lst = []
    for i in array:
        operation[1] = i
        if do(operation, envs):
            lst.append(i)
    return lst


# Inclass Code
def do_print(args, envs):
    args = [do(a, envs) for a in args]
    print(*args)
    return None

def do_func(args, envs):
    assert len(args) == 2, f"Only parameters and a function body can be passed, got {len(args)} arguments"
    params = args[0]
    body = args[1]
    return ["func",params,body]

def do_call(args,envs):
    assert len(args) >= 1, "At least one argument needs to be passed"
    assert isinstance(args[0],str) 
    name_func = args[0]
    values = [do(a,envs) for a in args[1:]] 


    func = env_get(name_func, envs) 
    assert isinstance(func,list) and (func[0] == "func") 
    params = func[1] 
    body = func[2]
    assert len(values) == len(params), f"You passed {len(values)} parameters instead of {len(params)}"
    # did the correct number of parameters get passed, start searching for the parameters in the env below, search global vars for the local func

    local_env = dict(zip(params, values))
    
    envs.append(local_env)
    result = do(body,envs)
    envs.pop() # now need to remove the func used from stack

    return result 

# Loop support
def do_does_until(args,envs):
    assert len(args) == 2, f"Only two arguments can be passed, received {len(args)}"
    body = args[0]
    condition = args[1]
    result = None

    while True:
        for operation in body:
            result = do(operation, envs)
        condition_result = do(condition, envs)
        assert isinstance(condition_result, bool), "Condition must evaluate to boolean"
        if condition_result:
            break
    
    return result


# Array support
def do_create_array(args,envs):
    assert len(args) == 1, f"Only length argument can be passed, received {len(args)} arguments."
    assert isinstance(args[0], int), f"Argument must be of type int, got {type(args[0]).__name__}."
    body = args[0]
    array = [0] * body
    return array


def do_length(args, envs):
    assert len(args) == 1, f"Only the length of one argument can be checked at a time, received {len(args)} arguments."
    body = do(args[0], envs)
    return len(body)


def do_concatenate(args, envs):
    assert len(args) == 2, f"Only two arguments can be passed, received {len(args)}."
    list1 = do(args[0], envs)
    list2 = do(args[1], envs)
    assert isinstance(list1, list), f"First argument must be of type list, got {type(list1).__name__}."
    assert isinstance(list2, list), f"Second argument must be of type list, got {type(list2).__name__}."
    lst = list1 + list2
    return lst


# Set support
def do_create_set(args,envs):
    set1 = set()
    return set1


def do_insert(args, envs):
    assert len(args) == 2, f"Only two arguments can be passed, received {len(args)}."
    set1 = do(args[0], envs)
    value = args[1]
    set1.add(value)


def do_check_set(args, envs):
    assert len(args) == 2, f"Only two arguments can be passed, received {len(args)}."
    set1 = do(args[0], envs)
    assert isinstance(set1, set), f"First argument must be of type set, got {type(set).__name__}."
    value = args[1]
    return True if value in set1 else False


def do_merge(args, envs):
    assert len(args) == 2, f"Only two arguments can be passed, received {len(args)}."
    set1 = do(args[0], envs)
    set2 = do(args[1], envs)
    assert isinstance(set1, set), f"Argument one must be of type set, got {type(set1).__name__}."
    assert isinstance(set2, set), f"Argument two must be of type set, got {type(set2).__name__}."
    set3 = set1.union(set2)
    return set3


# Tracer Implementation
def tracer(frame, event, arg, indent=[0]):
    func_name = frame.f_code.co_name

    if func_name in banned_func:
        return None

    frame_id = id(frame) #previous id(func_name) was not unique, id(frame) is

    if event == "call":
        timer[frame_id] = time.time()
        indent[0] += 1
        print("|   "* indent[0] + "+--call ", func_name)
    elif event == "return":
        starttime = timer.pop(frame_id, None)
        if starttime is not None:
            spent = (time.time() - starttime) * 1000000
            print("|   " * indent[0] + "+--return ", func_name, f"[{int(spent)}µs]")
            indent[0] -= 1

    return tracer


OPS = {
    name.replace("do_",""): func
    for (name,func) in globals().items()
    if name.startswith("do_")
}


def do(program,envs):
    if isinstance(program, (int, float, str, bool)): 
        return program
    
    if isinstance(program, (list, set, dict)):
        if len(program) == 0:
            return program  # allows to set variables to empty lists/dicts/sets

        if isinstance(program[0], str):
            assert program[0] in OPS, f"Unknown operation {program[0]}"
            func = OPS[program[0]]
            return func(program[1:],envs)
        
    return program



def main():
    if "--trace" in sys.argv:
        sys.argv.remove("--trace")
        print("main")
        sys.setprofile(tracer)
    filename = sys.argv[1]
    with open(filename,'r') as f:
        program = json.load(f)
        envs = [dict()] 
        do(program,envs)


if __name__ == '__main__':
    main()