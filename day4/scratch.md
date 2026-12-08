# rgbrgbrgbr

The minimum pattern length (3) is determined by recognising the sequence of letter repeats

# ?rv

The minimum pattern length (2) is found by seeing that letters make up 2/3rds of the pattern, thus the blank doesn't matter

# o??v???y

The minimum pattern length (5) is found by spotting that the last letter can fit inside the empty space left in the first two letters

# ??bg?v??

The minimum pattern length (4) is found by reconising the distance between the first and last letter and the lack of space within that to fit a subset of the pattern 

# ??b?????

The minimum pattern length (1) is found by counting the number of letters 

# ???

The minimum pattern length (1) is the special case of there being no letters.

# rgbrgbrgbr?rvo??v???y??bg?v????b????????

The minimum pattern length is (probably) 33 (actually 29), since there is no shorter pattern within it.

# Possible implementation method

Start at first letter, check if it re-occurs on a period (or hits a blank). For each period found, check if the next letter in the sequence matches that requirement until the pattern is found.

1. Discard all leading and trailing ?, they cannot affect the correct pattern
2. For index (minimum period) in range from beginning to midpoint of long code
    1. for jindex (test char within period) in range from beginning to minimum period length
        1. first_char equals first letter
        2. for mindex in range from cur char to end with min period steps
            1. if first_char does not equal cur char then exit loop, try next length
            2. if first_char equals ? then first_char equals cur_char 
            3. all good :D
    2. this distance has been proven to be the minimum

## Trial implementation

### rgbrgbrgbr
len=1; r!=g
len=2; r!=b
len=3; r=r=r=r;g=g=g;b=b=b

### ?rv
code=rv
len=1; r!=v
len=2; end of code (we don't need to find a cycle/period)

### o??v???y
    01234567
len=1; o=?=?!=v
len=2; o=?=?=?;?=v=?!=v
len=3; o!=v
len=4; o=?;?=?;?=?;v!=y
len=5; o=?;?=?;?=y;
