# say_hello.py
import sys
from greetings import hello

if len(sys.argv) != 2:
    sys.exit("Provide exactly one name")

hello(sys.argv[1])
