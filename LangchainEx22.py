# Build a simple Tool:
# Tools are functions that can be called by the AI. They can be used to perform specific tasks or retrieve information. Tools can be created using the @tool decorator, which takes a function and Converts it into a tool. Tools are related to any specific LLM's

from langchain.tools import tool

@tool
def add_numbers(a: int, b: int) -> int:
    """Add two numbers and return the total."""
    print(f" [tool] add_numbers ran with a={a}, b={b}")
    return a + b


# This is what the AI will be shown: a name, a description and the inputs.
print("Name: ", add_numbers.name)
print("Description:", add_numbers.description)
print("Inputs: ", add_numbers.args)

result = add_numbers.invoke({"a": 25, "b": 17})
print("Result: ", result)


# a: float, b: float- Type Hints
#-> float -- Return Type
# """Add two numbers and return the total.""" -- 3 double quotes description of the function. for AI agents to understand what the function does
# [tool] - This is a print statement to show that the tool has been invoked . To tell Ai agent it is a tool just a print statement. It is not necessary to have this print statement, but it is useful for debugging and understanding the flow of the program.(Logging)
# add_numbers.name -- This is a property of the tool that returns the name of the tool(function Name it prints).
# add_numbers.description - Prints the description of the tool(function description it prints).

# add_numbers.args - To know what arguments the tool takes(Int).
# these are for gemini all LLM- it cannot read python program so..
## add_numbers.invoke({"a": 25, "b": 17}) - this is called by LLM - LLM responds in json which is dictionary. so pass in same format