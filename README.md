# AoC26

My AoC learnings/solutions documented. Kind of like a diary for myself.

## Day 1
A pretty easy first day, as it should be. Counting elements through a dictionary and getting the most and least common elements. There is even a `Counter` class which does just that.

## Day 2
I just did it with looping through the instructions, while resetting the position so I don't have to save a long path string. There is probably something more elegant. Maybe I will update it later.

## Day 3
Okay I have a terribleeeeee solution. I am actually ashamed. To check for the rotated squares I did some index gymnastics. If you write it down on paper it's not that difficult but the code looks terrible.
The idea just is. Go through the whole input, for each `#`, get all possible right (!) corners.
And from the two upper corners you automatically get the two lower corners, but here you might need to adjust the row by the x_distance (row gets larger) and the column by the y_distance (col gets smaller).

## Day 4
Okay the first part was terrible brute force code (with small optimizations), it hurt a little bit but its good enough. That didn't work for the second part though. I wanted to try something there, check it and it just produced the correct answer. I think there could be inputs that break it though. My idea there just was, build the pattern from ground up starting with the first character from the barcode (and find potential pattern#s through this). Then you check, could that pattern satisfy the barcode (`?` in pattern/barcode is a placeholder and always never breaks the check on the given position). I though because the `?` in the pattern has to be *one* color this would not produce the correct result but it did. Well you could probably adjust the `pattern_matches` function a bit to make it correct for every input.
Update: I augmented part two for it to be correct for every barcode now.

## Day 5
Part one was just solved with brute force, as there are not too many possible combinations (len(buttons)**3). Part two was pretty cool tbh. I had to think for a second, but once you realize you can just do a very basic bfs to traverse all possible numbers it was quickly solved as well. I like trains, wait no I mean graphs.

## Day 6
Part one was iterating through the dictionary and removing the nodes which have less then four connections succesively until only one node is left. For part two I tried doing a bfs or something from the start positions, it did not work. Then I tried visualizing the whole grid, orient it based on the given positions of the ids 1, 2, 3. It took ages, the main problems was the orientation of the layers (I build the grid outward to inward). Because I drew the first step to the right basically randomly (50/50). The order for every inner layer is important (and determined by the outer ones) though. It did on the example I created, but that was just a (ordered!) grid from id 1 to 25. It took ages to realize it sadly. Another problem was iterating and removing something from the same object. And on top of that my code is so terrible (350 LOC), I wont share it for now, and maybe update it later, probably not though.