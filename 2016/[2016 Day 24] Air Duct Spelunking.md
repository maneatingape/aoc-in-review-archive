# \[2016 Day 24\] In Review (Air Duct Spelunking)

`Other`

Having gotten into the safe and completed the heist, we need to make our escape.  And would a heist be without some crawling in ductwork.  Except we'll get getting the cleaning robot to do that job, we just need to direct it.

Input is a text maze.  At first glance it looks like it may be a recursively generated one.  But looking closer we see there's pillars and loops everywhere.  That could mean that it was recursively generated with some holes punched after, except that there's also a bunch of small areas that are inaccessible (and unfilled).  Suggesting that this was done by creating the grid of walls and poking lots of holes until it's very permeable.  The largest inaccessible chunk is connected to the upper wall in mine, and creates a pocket for node-0 (the starting node) in the upper right corner.  This is probably a coincidence.

Speaking of the nodes, 0-3 are in the right 30% of the maze in mine, and 4-7 are in the left 25%.  There's a big gap in-between the two sections.  This potentially could be used in a solution if you wanted to.  For part 1, certainly the solution could be divided and conquered with the assumption that you only want to go across the middle once.  For part 2, you need to go back to the start, so you need to cross it twice.  It's little less clear when those crossing should be made in regards to node 0 (is the 0 on the end of a crossing or not... for my input, it's not, the crossings are 2-6 and 7-3).

Not that that division needs to be used.  Because, what we have something very much like a couple problems from 2015.   There's a weighted graph of 8 nodes that's easy to brute force a minimal path and cycle for... we just need to calculate the weights from the maze.  And the way I did that was to do BFS flood fills from the nodes... as you run into ones greater than your current start, add them to the table (both ways).  When you've seen `7 - start` of them, you're done with that row/column.  Once you have a table of distances, you can do whatever you did in 2015... in my case, just walking the full tree with DFS.   Just like the 2015 problems, the tree is small (8 nodes)... so it takes no time compared to the BFS (and Perl on old hardware can pull that off in less than a second).

As a little experiment, I decided to try building the table using A* on each pair... more focused searching, but more duplicate work.  It's slightly slower.  There's probably a hybrid approach in-between that might optimize things a bit.  I suppose an A* approach might also work well if you didn't go for building the table in advance... you just put your A* in a function with a memo caching the distances.  And so build the table during the DFS... and some values of the table might not need to be computed.  Using the distance found and the Manhattan distance to a node, you could get some pruning.  And with the nature of the grid... half the nodes from any node are a long way away and prone to pruning.

And so, we get the penultimate puzzle that's also a Saturday puzzle.  And it is a bit bigger than most puzzles in this year, but it's still mostly stuff that's been introduced already that needs to be put together.  We started with some grid/coordinate work on the first couple days, and here we are again.  But instead of tracing paths, we need to find them.

⇧ **2** ⇩ (63% upvoted) · 💬 **9** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1rd98vp/2016_day_24_in_review_air_duct_spelunking/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1rd98vp>

---

**💬 Comments** (9 archived) · Sort by: **Top**

---

**[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Feb 24, 2026, 08:25 UTC

Looking back at my solution I did something silly to get all of the distances between the nodes. I perform a BFS between each pair of nodes, making it O(n\^2) straight away. A quick check with the profiler and sure enough my runtime is totally dominated by the time just to get the distances between nodes.

What I should have done is a BFS from each node and pick up every other destination node in that one search. Might try that today actually...

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1rd98vp/2016_day_24_in_review_air_duct_spelunking/o73qlef/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o73qlef)</sub>

> **[u/Boojum](https://www.reddit.com/user/Boojum/)** · Feb 24, 2026, 11:06 UTC
>
> I did the same thing, performing a BFS between each pair.  There's only 28 meaningful BFSs to do after you take into account that they're bidirectional, and self-to-self has a distance of zero.
>
> And once I'd had those cached, I just brute forced the path by testing all permutations.  There are only 5040 of them and evaluating each is just a summation after precalculating the table of node-to-node distances.
>
> Even in Python, hyperfine tells me the end-to-end time was about 63 ms.  Good enough for me.
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1rd98vp/2016_day_24_in_review_air_duct_spelunking/o747tq1/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o747tq1)</sub>
>
> > **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Feb 24, 2026, 11:15 UTC
> >
> > You're right, for this size of input it's totally not needed. My C++ goes from something like \~25ms to \~12ms, and that's with doing a full TSP search on the resultant distances. It'll become important as I plan to faff with embedded stuff this year, but pairwise is absolutely good enough for a solve.
> >
> > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1rd98vp/2016_day_24_in_review_air_duct_spelunking/o748wlh/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o748wlh)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Feb 24, 2026, 11:54 UTC

Reading my git history: My original solution in C in 2017 tried to greedily visit the nearest unvisited point 7 times, but that answer was too high. Then I changed tactics and built up the 8x8 distance table with 7 runs of an inefficient BFS (outer loop runs until no changes, middle loop runs over every point in the grid looking for frontier points to expand - could totally be faster by using a deque to focus on only the points added in the previous round) before running through all 7! permutations of the distance table. Part 2 was a one-line change to add in the return trip in the permutations.

My m4 solution in 2021 started with 28 A* searches (heuristic Manhattan distance to goal) to populate the 8x8 table then two A* to solve the table for part 1 then part 2 (heuristic sum of minimum remaining distance of all remaining nodes). I then got speedups by switching the preprocessing to 7 flood fill BFS (runtime under half a second), using just Dijkstra instead of A* on the second half (work queue takes 1300 pops instead of 500, but with no overhead in computing that heuristic it shaved off 30ms), and just this week, just blindly checking 7!/2 permutations with Steinhaus-Johnson-Trotter for both parts at once (based on what I learned last month for 2015 day 9 - unlike Heap's permutations, SJT makes it easy to avoid the lexical reverse permutations), runtime down to 300ms. 2520 sums ran faster than 1300 work queue pops, because I no longer had overhead of maintaining a priority queue.

Idea for further testing - instead of running 7 flood fill BFS on the original graph with all nodes distance 1 from neighbors (visiting over 22k nodes among the 7 searches), create a compressed graph where the only nodes are the 8 digits and any original . with 3 or 4 neighbors, with non-uniform distances determined by the number of intermediate . pruned out. The BFS would need a priority queue rather than just a deque, but with fewer points in the compressed graph, 7 searches may run faster. I used the graph compression technique in 2023 day 23.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1rd98vp/2016_day_24_in_review_air_duct_spelunking/o74dpxu/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o74dpxu)</sub>

> **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Feb 24, 2026, 13:00 UTC
>
> Maneatingape noted that a very simple compression is to observe that ALL points of interest (digits or intersections) occur on odd coordinates, so you can halve the frontier size in the BFS searches https://github.com/maneatingape/advent-of-code-rust/commit/4d7e1d5a
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1rd98vp/2016_day_24_in_review_air_duct_spelunking/o74n917/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o74n917)</sub>

---

**[u/ednl](https://www.reddit.com/user/ednl/)** · Feb 24, 2026, 12:29 UTC

Yes, two clusters for me too. For part 1 it's straightforward to minimise the search space: first all permutations of the cluster that has 0, then all permutations of the other one. But it seems to me that for part 2 there will be a lot of possibilities anyway: 0 -> partofcluster1 -> cluster2 -> restofcluster1 -> 0. The problem is that you don't know in advance how to partition cluster 1. Probably the two shortest crossings, but not 100% sure. Just doing all 5040 permutations is a lot simpler and fast enough. In C, internal timer, without parsing, it runs in 1 ms on a RPi5.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1rd98vp/2016_day_24_in_review_air_duct_spelunking/o74ikkz/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o74ikkz)</sub>

> **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Feb 24, 2026, 12:35 UTC
>
> 2520 permutations is faster than 5040, if you use a permutation engine that can easily discard lexical reverses
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1rd98vp/2016_day_24_in_review_air_duct_spelunking/o74jd7g/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o74jd7g)</sub>
>
> > **[u/ednl](https://www.reddit.com/user/ednl/)** · Feb 24, 2026, 12:42 UTC
> >
> > Ah yes, that's another, much easier, possibility. However, I'd have to look up how to write such an engine. Maybe just stop halfway for a function that returns permutations in lexicographic order? Then I would already have that ready: [header with explanation](https://github.com/ednl/adventofcode/blob/main/combperm.h) | [source](https://github.com/ednl/adventofcode/blob/main/combperm.c)
> >
> > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1rd98vp/2016_day_24_in_review_air_duct_spelunking/o74kezj/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o74kezj)</sub>
> >
> > > **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Feb 24, 2026, 13:47 UTC
> > >
> > > I did it with Steinhaus-Johnson-Trotter (all lexical reverses occur in the second half, although not in a 1:1 offset relationship to the first half); Single-Track permutation also has that property (with the additional guarantee that index i and index n!-i-1 are lexical reverses), and it looks like your idea of Knuth's Algorithm T lexical generator also has that property; however, Heap's does not.  Knuth's algorithm requires more comparisons and swaps than Heap's, but cutting out half the iterations may still be a win over an algorithm that returns all permutations with only a single swap between iterations.
> > >
> > > A quick google search also suggested that you can convert ANY permutation generator into a half-generator with a little bit of O(1) overhead per iteration (much less overhead than a naive n! storage overhead that hashes all seen permutations): in your wrapper, for every permutation the original generator produces, compute the lexical reverse, and only yield values if the original is lexicographically smaller than the reverse.  If your logic for checking reverses is lighter-weight than the logic that consumes the half of the permutations thus yielded from your wrapper, this can still result in a speedup.
> > >
> > > <sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1rd98vp/2016_day_24_in_review_air_duct_spelunking/o74vgly/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o74vgly)</sub>
