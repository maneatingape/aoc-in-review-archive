# \[2023 Day 23\] In Review (A Long Walk)

`Other`

With the filtering operations running again, the waterfall starts up.  And so the Elves lower us down by rope to Snow Island.  We find that the water is still getting absorbed into the air, and need to find something to do while we wait.  And so we decide to take a hike.

The input is a grid of hiking paths,  It looks like mazes we've seen before, only this one has loops (it is not your standard recursively generated labyrinth).  Left or right hand rule will get you from start to end, because the start and end are on the outside walls (and you'll put you hand on that).   But that would not get to see any of the inner scenic paths, and we're looking for the longest walk.  There are also arrows at the intersections representing slopes (which don't get in the way of those left/right hand rule paths in the test case given, and I believe that's also true for the inputs).  For part 1, we build out route without going against the arrows.  In part 2, we can ignore them.  In either case, we don't want to touch the same square twice, which means that the intersects can only be used once each.

A nice thing with this problem is that the test case in the description is very much like input, only smaller.  It doesn't test more or less, and optimizations you use should work on both safely. 

And so we have a path search, but it's not shortest path, so the usual BFS/Dijkstra/A* niceness of the first arrival being correct is out the window.  You need to keep going, or you can use DFS because the BFS advantage is gone anyways.

But first things first, all the intersections are nicely marked with slopes and are the key points, so I found those and turned the grid into a weighted graph with those (plus start and end) as the nodes.  For part 1, the paths are directed... and that simplifies things enough that even if someone didn't convert to a graph, it can still be searched (but slowly).  And with the graph, part 2 can also just be searched slowly too.

Getting it to work fast is another thing.  And I started looking at various things like meet-in-middle and memoization of paths.  I wasn't getting great results with it (but didn't do too much work with that), but it emphasized that the end bit, which is obviously forced, is forced.  There's only one edge to the exit, and it must flow out of the maze, and be taken.  And so for the node at the other end, the other edges must flow in to it (which is what the slope on it does already).  And so we can do a vertex cut of that node, connecting its other neighbours to the exit (and combining lengths).  Similarly, the start only has one edge which must be taken (and the slope is marked that way already).  And so we can cut the first node on the path as well, and connect the start to its neighbours.  This makes the graph a tiny bit smaller, but already gives a sizeable boost in speed.  This got my time down to seconds (although over 20s) which I considered good enough on the day.

I did see the solutions afterwards that used the fact that the graph is essentially a rectangular grid.  The corners diagonally opposite the start and end don't exist (they'd be nodes with 2-edges and not intersections).  And that can be used to do other things... like using rook tours and taking advantage of the fact that the nodes along the sides are all 3-edge, and with the forced arrows at the start and the end, you can show that the arrows that lead you along the edge in the left/right hand paths must still be obeyed (but not the ones that do in/out to the center (the 4-edge nodes)).  Meaning that when the path moves onto the edge from a center node, it's force out along the path towards the exit (it cannot take the other exit that heads along the outer wall towards the start).  But it can still leave the edge at a later node and return to the center.  That adds a forcing pressure from start to end (you can only go backwards in the middle).

I decided to code that up now, and it does give another sizeable boost that gets things down to proper seconds on the old hardware.  It is playing a bit to the input though, whereas with my initial vertex cuts, I coded it in general form verifying the single edges so it would work with a graph that didn't do that.  What I'm thinking of is to do something similar now with the edges... to code a generalized way that proves them.

And it basically comes down to this:

                  .     .
                  .     .
               ...A     D...
                  |     |
           .      |     v
           .      |     |
       ... B -----C-->--E-->--end

We know that E->end must be taken, and one of D->E and C->E must be taken.  But, C could be travelled through with A->C->B or B->C->A (making D->E forced).  I've drawn things this way, but it is a graph, A could be the edge connection, you don't know without showing it.  You could check for 3-edges on it, but edge nodes could have 4 (there could be a path between them along the side) and an internal could have 3 (one exit walled off).  What we can say is that we can come in from A or B, and leave by C->E and get to the end.  But, can we come in from A and leave by B and get to the end?  The path that comes in, must from from the start.  And that path, plus the C->E edge (not taken because we're testing C->B) can be taken as a edge cut.  And if you can't get from C->B to the end, then it's not an exit on any valid path... and so that edge must be directed B->C (if it is taken).  With the start in a corner and the nodes like this on the edges, this is what forces that path optimization with the grid (coming in from the middle always cuts things in two in way that puts one exit on the wrong side and forces the other).  And this is a test that proves the optimization above  is valid for the input, but could also be coded to apply to the graph without assuming that.

So this was a nice little search problem.  It's not too hard to brute force to get an answer... if you've done AoC for years, you're probably used to converting these to graphs for faster searching.  And that can get you part 2 with a bit of wait with a basic solution even with inefficiencies.  I did a version of this with the Vector module and no optimizations... it took 6:30 minutes on the old hardware (it's a lot of overhead... without it, it's a minute, and that's still without bumming the code), which isn't too bad of a wait for someone just looking for a solution... and with it printing out the new bests as it finds them, it got over 6000 in a few seconds before things slowed down.  The final answer came at 330s, about a minute before the end.

⇧ **3** ⇩ (100% upvoted) · 💬 **5** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1wnyk4h/2023_day_23_in_review_a_long_walk/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1wnyk4h>

---

**💬 Comments** (5 archived) · Sort by: **Top**

---

**[u/maneatingape](https://www.reddit.com/user/maneatingape/)** · Sep 23, 2026, 07:33 UTC

Similar to [day 16](https://www.reddit.com/r/adventofcode/comments/1whojnh/2023_day_16_in_review_the_floor_will_be_lava/) this was straightforward to brute force on the day, but extremely challenging to optimize.

Interestingly, there are only 76 valid combinations of path for each row. A [dynamic programming approach](https://github.com/maneatingape/advent-of-code-rust/blob/main/src/year2023/day23.rs) that de-duplicates rows, prevents exponential explosion, and solves efficiently.

Looking at my commit history, it took several passes to improve the time, starting with &lt;seconds> => 89ms => 3.2ms => 600µs => 68µs.

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wnyk4h/2023_day_23_in_review_a_long_walk/pbiu9a4/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pbiu9a4)</sub>

> **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Sep 23, 2026, 10:45 UTC
>
> Your dynamic programming approach IS the parameterized treewidth decomposition - breaking the problem into a rook walk. The number of distinct valid rows in a rook walk is a function of treewidth; turning what was an O(2<sup>n</sup>) problem in nodes into a simpler O(rows\*f(k)) parameterized polynomial problem dependent on treewidth k. 76 possible rows is the value for treewidth 6 (if I understand correctly, the complexity of f(k) grows at about k<sup>2).</sup> But I agree with you that the literature is rather dense.
>
> I ultimately ended up on the dynamic approach after transcoding from askalski's demo of the procedure in python, rather than writing it from scratch myself from any literature, and like you, it gave me an order of magnitude improvement compared to the slower runtime of my solution that got the star.
>
> <sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wnyk4h/2023_day_23_in_review_a_long_walk/pbjgzh7/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pbjgzh7)</sub>

---

**[u/TheZigerionScammer](https://www.reddit.com/user/TheZigerionScammer/)** · Sep 23, 2026, 12:34 UTC

My solution for this one was what I called a BFS within a DFS, where it would traverse through the entire grid in a BFS like fashion but when it encountered a branching path it would recursively pass all the relevant information into multiple instances of itself and return the largest value from all of them, which would ultimately return the longest path for the starting junction. This worked for part 1 and Part 2's example but not the input, it simply took too long, so I decided to compress the graph by jumping from junction to junction like you did instead of travelling through individual squares using the same basic logic. The runtime is about 38 seconds on my machine.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wnyk4h/2023_day_23_in_review_a_long_walk/pbjyq4j/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pbjyq4j)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Sep 23, 2026, 18:24 UTC

I found this one quite hard to make usefully fast, my Perl took 1.6 seconds for part1 (actually finding the longest path on the first attempt), but then for part2 the first solution turned up after 0.7 more seconds, then 15-20 successively better/longer solutions  during another second, before the final answer turned up after 7.5 seconds.

I don't remember if I tried to post this when half a minute with no better solution had passed or if I actually waited until the exhaustive search had finally terminated after 217 seconds. :-)

Looking at my personal times, I obviously went xc skiing that day, because except for ignoring the directional arrows, the part2 code is the same as part1, but I entered it 7 hours later!

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wnyk4h/2023_day_23_in_review_a_long_walk/pbm6o4i/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pbm6o4i)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Sep 23, 2026, 19:07 UTC

Other than the Dynamic Programming solution (which is a completely different algorithm and MUCH faster), this problem has some potential for exploring various grid search optimizations; my own git history shows my attempts with various of them, as I went from 10 minutes on my original naive DFS solution to 8 seconds when optimized (compared to 300ms with dynamic programming). For example, you can use branch-and-bound techniques with a DFS search to set up a minimum baseline to reach the goal, and then discard any branch where the remaining unvisited nodes cannot possibly add enough length for the current path to exceed the best seen so far.  Using the slope direction in the 3-nodes on the edge to avoid painting yourself in the corner is a nice reduction in branching size.  Any path that reaches the end without visiting all but one other node is not the longest.  Another nice optimization is to run two half-searches: run a search from the start 17 nodes in and sort the best results, and from the end 16 nodes in with sorted results, then find the best pairing between results that ended up on adjacent nodes with non-overlapping paths (this cuts the work by approximately a factor of a square root, as the dominant exponential portion of the two searches is half as large, but uses more storage).

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wnyk4h/2023_day_23_in_review_a_long_walk/pbmh0s4/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pbmh0s4)</sub>
