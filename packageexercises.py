import sys
import cowsay

# Check that exactly one argument (name) is provided
if len(sys.argv) != 2:
    sys.exit("Provide exactly one name as an argument")

# Get the name from the command-line argument
name = sys.argv[1]

# Make the T-Rex say welcome
cowsay.trex("Welcome, " + name)