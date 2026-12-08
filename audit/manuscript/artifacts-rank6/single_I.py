import sys
sys.path.insert(0, "<scratchpad>/ms2")
from prop_check import moment_test
cases = [((2,2,2,2,2,1), ()), ((4,4,4,1,1,1), (3,4,5)), ((4,4,2,2,2,1), (2,3,4,5)),
         ((3,3,3,3,2,1), ()), ((3,3,3,2,2,2), ()), ((3,3,3,1,1), (3,4)), ((3,3,3,2,2), (3,4)),
         ((4,4,4,1,1,1), ()), ((4,4,2,2,2,1), (3,4,5))]
for a, I in cases:
    print(a, I, moment_test(3, a, use_I=I), flush=True)
