#multiple Exception
"""try:
    num = int("abc")
    result = 10/0
except  :
    print("invalid number")
finally:
    print("done")"""

"""try:
    result = 10/0
except  :
    print("cannot divide by zero")
finally:
    print("program ended")"""


try:
    f = open("data.txt")
except exception as e :
    print("invalid number")
finally:
    print("done")