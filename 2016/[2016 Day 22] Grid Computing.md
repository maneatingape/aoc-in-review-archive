# \[2016 Day 22\] In Review (Grid Computing)

`Other`

Finally, we've gained access to the Easter Bunny's  massive storage cluster... Fortunately, it's a Unix system!  I know this!  And we just need to move some data around.

The input is realistic output of `df`... complete with header and command line at the top to ignore.  The prompt doesn't contain any numbers, and so just grabbing all the numbers and ignore lines with none would work.  I just grabbed a target line and turned it into a self-documenting regex.

Part 1 is simple enough, whereas a lot of questions have tried to obscure what you're really doing... here things are spelled out: don't count the empty node, make sure you're not counting the same node, compared used of A with avail of B.  If you put a pair of nested loops over all the nodes and follow that, you'll get your answer soon enough.

I think the bigger reason for part 1 is to help give clues to the structure of the cluster.  To get you to try and notice that there is only 1 empty node.  And, if you output detail you'll also find that all the things you're counting only fit in that the empty node.  And if you look closer at the input, you'll see why... other than the 0%, there are a bunch of nodes of size 85-99T that are 67-89% full (and the largest used of these is 73T), and a bunch of huge nodes around 500T that are 96-99% full (and so nothing can fit into them).  Which is pretty much like the example given for part 2... and so I just output something like that to see what the problem looked like before getting into it.

And when I saw simple the structure was, I just said... It really is a sliding puzzle (like the example)!  I know this!  I used to be pretty fast at the 15-puzzle.  My technique was in quickly spotting chains and building a snake to quickly slide into the top two rows... then the bottom two where rote.  This problem though wants to do the simpler one at a time approach... the "1" is the upper right and we need to move it to the upper left.  With a wall to get around.  So I just looked at the output and counted the moves to get the hole to the "1", and then it was inching it along at 5 per.  This assumed that everything was copacetic (I hadn't looked at the exact details to see that it was).  It got the correct answer.

And so I followed up by simply writing a BFS to move the hole in front of "1", added 1 to that count to moving it forward, then wrote a loop to call that repeatedly to move in front and shift it until it got to node (0,0)... summing them up.  I could have just replaced that last bit with 5 * 35 to count the inching (which is shown in the example in the problem)... but I figured it wouldn't be hard to code for something a little trustworthy (even though I had a correct answer that told me the input was).  So I had the BFS checking its moves were valid and never moving more used onto a disk not big enough.  A fun little detail was that the search function needed to avoid touching the block we were moving, and I did that by passing in the visited table with it set. 

So I didn't code completely to the input, but still mostly.  This puzzle could have been a lot hairier... there could have been all sorts of complications (like nodes that have some data but could hold data from another node in addition).

⇧ **0** ⇩ (50% upvoted) · 💬 **3** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1rbhauy/2016_day_22_in_review_grid_computing/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1rbhauy>

---

**💬 Comments** (4 archived; Reddit counted 3) · Sort by: **Top**

---

**[u/ednl](https://www.reddit.com/user/ednl/)** · Feb 22, 2026, 09:51 UTC

When I read part 2, I imagined doom scenarios with complicated routes carved out by strictly ordered shuffle patterns, testing every move operation from every node... In the end it was like this year's "rectangle inside a circle" visualisation and I solved it manually with 2 manhattan distances to move Empty to Goal, one line of moving them both to X, and one extra move onto X. This is what I printed out:

       0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6
     0 X . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . G 0
     1 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 1
     2 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 2
     3 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 3
     4 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 4
     5 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 5
     6 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 6
     7 . . . . . # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # 7
     8 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 8
     9 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 9
    10 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 10
    11 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 11
    12 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 12
    13 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 13
    14 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 14
    15 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 15
    16 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 16
    17 . . . . . . . E . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 17

(and more dots below)

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1rbhauy/2016_day_22_in_review_grid_computing/o6qxvow/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o6qxvow)</sub>

> **[u/andrewsredditstuff](https://www.reddit.com/user/andrewsredditstuff/)** · Feb 24, 2026, 09:23 UTC
>
> Pretty much what I did.  Pasted the grid into a spreadsheet and solved by hand.
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1rbhauy/2016_day_22_in_review_grid_computing/o73wnlu/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o73wnlu)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Feb 22, 2026, 12:18 UTC

The data to this puzzle admits a solution in linear time for both parts - because of the structure, even though a quadratic solution to part 1 does not take too long to run. And part 2 even documents that there is only one empty node and that no other nodes can be merged. My cleaned up solution makes a single pass over the input, looking ONLY at the Used column in relation to the current line number - I didn't even bother parsing out x,y values, because those can be recovered by how many lines occur between the first two nodes with a 3-digit Used (I literally split the line on T and ignored all other non-digits including space). Part 1 increments for every 2-digit value, part 2 tracks where the first, next, and last 3-digit values are seen, where the line 0 value is, and the total lines parsed, then plugs those numbers into a closed form equation that moves left of the wall, up to the top, right to the goal, then left to the origin.

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1rbhauy/2016_day_22_in_review_grid_computing/o6rdxdi/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o6rdxdi)</sub>

---

**[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Feb 22, 2026, 17:20 UTC

This is one of my favourite types of shortest path puzzles: one that has a neat mapping to a higher dimensional search. I represented the search state as a 4D vector of \[EmptySlot.X, EmptySlot.Y, GoalData.X, GoalData.Y\] and did a standard BFS.

Keeping the queue size under control can be a problem with higher dimensional searches, but since each state has at most 5 neighbours (4 for the cardinal directions to move the empty slot, and 1 for moving the goal data into an adjacent empty slot) the growth isn't too bad. My open set size peaks at \~5,800 nodes and in total I'm only exploring just over \~500,000 unique states.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1rbhauy/2016_day_22_in_review_grid_computing/o6syhuy/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o6syhuy)</sub>
