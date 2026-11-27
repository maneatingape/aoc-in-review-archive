# \[2021 Day 9\] In Review (Smoke Basin)

`Other`

The caves we're in appear to be lava tubes that are still somewhat volcanically active.  And so we get a reskinned watershed problem involving hydrothermal vents and collecting smoke.

And so the input is a 100x100 heightmap grid of values from 0 to 9.  Conveniently presented as 100 hundred digit numbers... very good for doing a dc solution (except for that one of the lines has a leading 0... which meant needing to be careful about assuming dimensions from number lengths).

Part 1 just wants us to find the lowest locations, and sum their `heights + 1` (or sum of heights + number of low points).  Adjacency is just orthogonal so there was even less incentive for me to be creative with this.  I just iterated over the map.  The only "trick" was adding the typical sentinel row and column to the right and bottom (because Perl has wraparound)... and the fact that `9` is perfect value for that.

For part 2, we need to get the size of each basin.  And just looking at the input (leaning back a little), the basin structure does stand out (8s and 9s are part of what I call the "bubble colour" when I do ASCII art... it's a nice distinctive tone).  Naturally, it's even clearer if you search for 9 and get them all highlighted.  I can't remember if I missed or just didn't care about the fact that we're given that each basin has only ONE lowest point.  Because it really didn't matter to me.  I just did BFS out of all the low points from part 1, using the same array to track what's visited (so a second low point in a basin doesn't get anywhere).  We're given that 9s are the walls, and everything else is not... making the choice of 9 for the sentinels extra good.  So, just flood fill to the 9s... literally.

For the answer, instead of a sum, we only want a product of the three largest.  So, I did this cute little thing in Perl:

    say "Part 2: ", (product [sort {$b <=> $a} @basins]->@[0 .. 2]);`

Overall, a rather simple day.

⇧ **2** ⇩ (75% upvoted) · 💬 **4** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1urhrn2/2021_day_9_in_review_smoke_basin/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1urhrn2>

---

**💬 Comments** (4 archived) · Sort by: **Top**

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jul 9, 2026, 10:41 UTC

For this puzzle, I got more speed by inverting the values 9-x as I read, because in languages where it is easier to treat undefined as synonymous with 0, you get a border wall with less effort. At which point the flood fill stops at a border of 0, and part 1 uses 10-high as the value added for each high point (the inverted low points).

I also got more speed by pre-computing my neighbor map as I read in the grid. For every point in reading order, I add at most two edges, by comparing that point to its neighbor on the left and above. For each comparison, if either point is a border (whether original 9 or my inverted 0), or the points are equal, no edge is added (this relies on the fact that we are guaranteed a unique low point per basin - equal neighbors will be filled by some other gradient path) otherwise an edge is added in the direction away from the original low point. By the time my parse is complete, the set of all points that have 4 outgoing edges forms the answer to part 1, and the flood fill for part 2 goes faster because it only has to follow outgoing edges starting from those 4-edge points rather than checking all 4 neighbors at every point (although it still has to check for duplicates when a point can be reached in more than one way).

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1urhrn2/2021_day_9_in_review_smoke_basin/owgrw08/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_owgrw08)</sub>

---

**[u/ednl](https://www.reddit.com/user/ednl/)** · Jul 10, 2026, 09:59 UTC

Yes, solving the puzzle was relatively straightforward, certainly part 1. For part 2 you will have to figure out a floodfill algorithm which might be new to you. For me the challenge was the choice of data structures and algorithms for a fast runtime. There are a lot of options that are not wildly different but they might run in 50 instead of 100 µs. Which I appreciate is completely irrelevant to most people! [I landed on](https://github.com/ednl/adventofcode/blob/main/2021/09.c):

- don't translate the input
- use a border of 9s around the grid
- combine parts 1 & 2 by starting a floodfill on any height < 9 while keeping track of the minimum for this basin
- change visited heights to 9, so no need for a separate 'seen' array
- only sort the top 3, not the whole array (walk once and use insertion sort)

This looks a whole lot like Maneatingape's solution, except I use a border, combine the parts, and I think they sort the whole array. The runtime is quite different: [he lists 64 µs](https://github.com/maneatingape/advent-of-code-rust#2021) while I get 22 µs on my M4, 38 µs on my M1.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1urhrn2/2021_day_9_in_review_smoke_basin/owo2cje/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_owo2cje)</sub>

> **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jul 10, 2026, 11:18 UTC
>
> Instead of doing a second if and < on every byte in the basin to track the minimum, you could just track a bitmap of values seen (\*map |= 1 << (ch&15)) followed by bit-twiddling to learn the lowest bit; performance improves when you avoid conditionals. Also, you can use less memory if you reuse the newlines in your input the same as '9'. If your input row has 10 digits and a newline, you only need 11 bytes per "row" of your 1D grid (not 12), which could help you populate your grid faster ‐ the same newline bounds both the last cell of one row and the first cell of the next row.  Calling memcpy(n)+memset(2) on each row is slower than just sticking your entire fread at an offset large enough into your grid storage to then post-fill the prefix of the grid.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1urhrn2/2021_day_9_in_review_smoke_basin/owodjjr/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_owodjjr)</sub>
>
> > **[u/ednl](https://www.reddit.com/user/ednl/)** · Jul 10, 2026, 16:23 UTC
> >
> > On the M1, it went from 38.2 µs to 34.6 µs with the bitmask, so that's very good. Then to 33.2 with reusing newlines. The second speedup not as much as you'd hoped, perhaps. Trouble is I still need to copy the whole input because I destroy it while floodfilling.
> >
> > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1urhrn2/2021_day_9_in_review_smoke_basin/owq5bm8/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_owq5bm8)</sub>
