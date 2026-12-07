def greet(name):
    return f"Hello, {name}!"


greeting = greet("Alice")

print(greeting)

def check_weather(temperature):
    if temperature > 30:
        return "It's a hot day!"
    elif temperature > 20:
        return "It's a warm day!"
    else:
        return "It's a cold day!"


weather = check_weather(50)

print(weather)


def simple_function():
    nums = [1, 2, 3, 4, 5]
    first_num = nums[0]
    last_num = nums[-1]
    return first_num, last_num

f,l = simple_function()

print(f + l)