import sys
from pathlib import Path
from colorama import Fore

#Firs of all please type cd Task_3 in terminal for correct work
def main():
    if len(sys.argv) != 2:
        print("Usage: python hw03.py .")
        sys.exit(1)
    path = Path(sys.argv[1])
    if not path.exists():
        print("Directory does not exist.")
    if not path.is_dir():
        print("Specified path is not a directory.")
    print(path.name)
    print_tree(path)



def print_tree(path :Path, level :int = 0):
    indent = "    " * (level + 1)
    for i in path.iterdir():
        if i.is_dir():
            print(Fore.BLUE + indent + i.name)
            print_tree(i, level + 1)
        else:
             print(Fore.GREEN + indent + i.name)

if __name__ == "__main__":
    main()