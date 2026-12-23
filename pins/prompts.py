import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from plan_20261223 import P
PRE="Create an image: realistic bright lifestyle photo, vertical 2:3 portrait, of "
POST=". Composition keeps the product in the lower two thirds of the frame with calm empty wall space above. No text, no logos, no people, no brand names."
if __name__=="__main__":
    a,b=int(sys.argv[1]),int(sys.argv[2])
    for i in range(a,b): print(i+1,P[i][1],"\n"+PRE+P[i][7]+POST)
