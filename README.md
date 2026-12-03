# AoC26

## Day 1
A pretty easy first day, as it should be. Counting elements through a dictionary and getting the most and least common elements. There is even a `Counter` class which does just that.

## Day 2
I just did it with looping through the instructions, while resetting the position so I don't have to save a long path string. There is probably something more elegant. Maybe I will update it later.

## Day 3
Okay I have a terribleeeeee solution. I am actually ashamed. To check for the rotated squares I did some index gymnastics. If you write it down on paper it's not that difficult but the code looks terrible.
The idea just is. Go through the whole input, for each `#`, get all possible right (!) corners.
And from the two upper corners you automatically get the two lower corners, but here you might need to adjust the row by the x_distance (row gets larger) and the column by the y_distance (col gets smaller) of my two upper corners.
