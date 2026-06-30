import sys
from pyfiglet import Figlet

def line_art(word):
    words = sys.argv[1]
    f = Figlet(font="banner")
    print(f.renderText(words))