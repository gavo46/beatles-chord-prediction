## EXAMPLES

# A classic 2-5-1. This was a striking example of accuracy. It correctly identified the "1" 61 percent of the time.
Previous 2: {'prev2': "(2, 'minor')", 'prev1': "(7, 'major')"}
Top 3: ["(0, 'major')" "(7, 'major')" "(5, 'major')"] [0.61389294 0.09814792 0.07876075]
Actual: (0, 'major')

# This is what we call an altered dominant. The basis of most western music is 5-1, and sometimes we alter that. Here is an example of 7-1. which The Beatles often utilized in universally known songs like "Hey Jude". This example goes #13-7-1 and identified it correctly 8 percent of the time. This missed the top-1.
Previous 2: {'prev2': "(10, 'major')", 'prev1': "(11, 'major')"}
Top 3: ["(10, 'major')" "(5, 'major')" "(0, 'major')"] [0.43308463 0.11349866 0.08404515]
Actual: (0, 'major')

# Here is a miss completely. The actual is not in the top 3.
Previous 2: {'prev2': "(7, 'major')", 'prev1': "(9, 'minor')"}
Top 3: ["(5, 'major')" "(0, 'major')" "(7, 'major')"] [0.23595686 0.16469862 0.11315661]
Actual: (4, 'dominant')