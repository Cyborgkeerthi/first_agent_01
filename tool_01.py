# We are importing the tool decorator from LangChain.

# It helps convert a normal Python function into a LangChain Tool.

from langchain.tools import tool
@tool
def add (a : int ,b: int)-> float:
    """Add two numbers and return their sum."""
    print(f"[tool] add tow numbers a={a} and b={b}")
    return a+b
@tool
def multiply (a : int ,b: int)-> float:
    """multiply two numbers and return their total."""
    print(f"[tool] add tow numbers a={a} and b={b}")
    return a*b

print("name: ",add.name)
print("description:",add.description)
print("inputs:",add.args)

result=add.invoke({"a":12,"b":18})
print("result :",result)

print("name: ",multiply.name)
print("description:",multiply.description)
print("inputs:",multiply.args)

result01=multiply.invoke({"a":12,"b":18})
print("result :",result01)




