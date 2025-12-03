'''
import sys
if len(sys.argv) < 2:
    print("too few argument")
elif len(sys.argv) > 2:
    print("too many argument")
else:
    print ("hello my name is", sys.argv[1])
'''
'''
    import sys
if len(sys.argv) < 2:
    sys.exit("too few argument")
elif len(sys.argv) > 2:
    sys.exit("too many argument")
    
print ("hello my name is", sys.argv[1])
'''


import sys
if len(sys.argv) < 2:
    sys.exit("too few argument")
for arg in sys.argv[1:]:    
    print ("hello my name is", arg)