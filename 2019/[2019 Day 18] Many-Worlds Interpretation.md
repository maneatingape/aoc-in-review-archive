# \[2019 Day 18\] In Review (Many-Worlds Interpretation)

`Other`

Today we arrive at Neptune only to be tractor-beamed to Triton.  Forced to land, we discover a massive underground vault.  Of the ubiquitous twisty passages, but this time with keys and doors.  Not knowing what key is needed for the tractor beam, we've decided to just collect all of them.

It is another standard cell-based maze, except for the center.  The keys are all in the cells, and the doors are in-between the cells.  For part 2, we need to alter the maze, filling in the center and turning it into 4 mazes.  With a robot for each.

My code for this day really needs some cleaning up.  My approach was pretty standard.  First, I build a table of the distances between keys (including the start) with BFS.  When you find a key, you can record both ways, and so you only need to continue a BFS from a key until it's found all keys after it.  So you can stop early, and it takes practically no time.  The search from the starting location is special, because it tracks doors and access as well.  As the search goes on, it keeps a list of what doors it's gone through, so when a key is found, it knows what keys are needed to get to there.  For tracking keys, I used bits.  That way a set of keys is just a regular int, and it's quick to check if I have all the right keys for something (`mask & ~keys` is the keys still required).  It also makes for quick and easy hashing of the current state for tracking what's visited (just stick that number after the keys the robots are at).

Once I have the distances, it becomes a graph search as I can jump from key to key.  There's never a reason to stop anywhere else (including going back to the start).  Each move collects a key, which may change accessibility.  Although, I don't bother tracking accessibility, I have a memoized function that returns that for a set of keys... for my input it ends up with about 19k records, that get memo hits over 100k times.  With the weighted graph, the search is Dijkstra for part 1.

For part 2, I improved things to reasonable levels by going A*.  The heuristic is just the sum of the minimum distances possible to the remain keys (which will not over-estimate, and so will give us the correct answer on first arrival).  This is easy to track and pass along (with minimum calculation)... you get the minimum distances for each key while building the the distance table, and you sum them.  When you queue a move, you subtract the minimum of the key you went to.

This was the biggest improvement to part 2 (without it, it took over a minute and the queue just gets massive).  And looking at the copious output I did on these scripts, it's easy to see why.  There are some bad keys.  The worst key to get is `r`... at least 218 moves.  And that's from the start, and it is accessible immediately... and the key is the most popular requirement (tied with `m` which is required for all the same doors).  And the A* heuristic will focus things along that way (any position with the r-key is going to have a strong priority over any position with a similar number of steps that doesn't).

And so we get a nice juicy heavy search.  It's always nice for AoC to have at least one in a year.  They do involve a lot of the same core (which provides some accessibility... once you've done a couple, they become familiar even if your solution is slow).  But what makes them fun, is the nice little twists of the specific problem (keys and doors here... which makes the solution one of the valid topological sorts that the maze describes) and the fact that you can play around and tweak things to see what works better.

⇧ **2** ⇩ (100% upvoted) · 💬 **8** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1tgjriu/2019_day_18_in_review_manyworlds_interpretation/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1tgjriu>

---

**💬 Comments** (9 archived; Reddit counted 8) · Sort by: **Top**

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · May 18, 2026, 14:39 UTC

This one was my nemesis in 2019 - I solved it in C, but took several DAYS of trying different things before solving part 1 on the 26th, and part 2 on the 27th.  On the bright side, this was the first time I was forced to learn A\* rather than my own ad hoc searching that I see in several of my earlier solutions (ie. set a flag to true, do an O(n\^2) iteration of the entire graph with flag set to false on any improved distance, and iterate until flag remains false after checking all points for possible improvements).  In later years, I've had far fewer struggles with Dijkstra and A\* because of this day.

On m4, I first attempted this in Jan 2020 (I had just recently started my kick of solving all of the intcode puzzles in m4, and decided to branch out to the entire year).  So A\* was still fresh on my mind from a couple weeks earlier, but my heuristic was obviously bad on my initial solution (parsing and the original BFS searches to create the 26x27 adjacency matrix took 9 seconds, part 1 took 45 seconds, part 2 took 12 minutes - insufficient pruning), but over several patch iterations, as I improved both my priority queue (still O(n<sup>2</sup>) at that time due to difficulties in m4; it wasn't until a couple years later that I finally implemented a true O(n log n) minheap in m4) and my A\* heuristic, I brought the times down to today's current 300ms for the up-front BFS parse, 7s for part1, and 5s for part2. But I also did another implementation (which I shamelessly admit to seeing on the megathread) that was surprisingly slightly faster: currently 4s for part1 and 6s for part2 (although I have on my TODO list to see how much further I can trim that down).

So, two major fronts to optimize this problem: the first is realizing that you really DO want to pre-compute your adjacency matrix (once you know how many moves from key a to b, you never have to crawl the grid again during your actual Dijkstra/A\*/Dynamic search).  This should be 26x27 (or 26x30) cells tracking minimum distance AND the minimum set of keys that must be in possession to be worth trying that path as a neighbor.  But HOW you pre-compute your matrix can be optimized. The simplest is to do 27 BFS, starting from each robot or key of interest and iterating until every point in the grid is found (plus special-casing the matrix between part 1 and part 2 to track which keys are disconnected once you switch to four robots and new walls) and doing a full reset in between. But you can also go faster if you stop each branch of a BFS as soon as a pathway is blocked by a key (and while remembering any doors it went through), and follow the 27 O(grid) BFS searches up with an O(n<sup>3</sup>) Floyd-Warshall transitive closure that computes the distances from each node to any other. You can also go faster if you do witness tracking - if you track which key most recently visited a grid point, you can reuse that tracking as part of your BFS without having to spend any reset time between different key starting points.  One other nice optimization in that transitive closure is that if you have distance\[a\]\[b\] and distance\[b\]\[c\], the computed distance\[a\]\[c\] should mark b the same as if it had been a door along that edge, so that your later search algorithm will never directly attempt the move from a to c (you'll still get to c, but by picking up key b along the way).  I tried experimenting with doing a single BFS with all keys simultaneously live at distance 0 in round 1, but to make that work, I ended up having to do extra bookkeeping to track all points with 3 or 4 neighbors as nodes in the intermediate graph, to then get rid of them when computing transitive closure later on; so for now I still do back-to-back BFS.

The other front is finding ways to speed up your search. As musifter mentioned, Dijkstra works, but A\* works better if you can come up with a nice heuristic to focus your searches on paths that might have a lengthy start cost but a cheaper completion (this is the approach of: expand my search horizon from my starting point by focusing on a priority queue of the shortest possible paths, and when I reach a destination with all keys in hand my search is over with the shortest path found). But my fastest solution was a dynamic programming approach that uses recursion and memoization to build up the answer in the opposite direction. The goal state is having a set with all 26 keys, but to get that set, I want to compute the minimum of 26 subsets with one key selected as the last key obtained added to the best result possible from the subset of the other 25 keys with their known last key pickup (any key with a door in the way does not need to recurse, so you end up visiting far fewer than 26 subsets with 25 last-position keys). And so on: with a set of 25 keys, your best move is figuring out which of the subsets of 24 with their last known position reached your 25th key, all the way down to your base case of singleton sets being reachable as their distance from the robot.  This is basically Held-Karp O(n<sup>2</sup>\*2<sup>n</sup>), except with lots of edges pruned by actually recursing and avoiding impossible subsets where a door or intermediate key is still in the way, rather than trying to build up all 2<sup>26</sup> possible sets.  Since smaller sets can be queried by more than one candidate build of larger sets, it is essential to memoize; my code reports 55.0k cache hits and 16.1k sets visited for part1, and 86.0k cache hits among 31.2k sets visited for part2. (My logic for part two really kept track of the 4 last-known keys; so up to 4n\*2\^26 g(set,pos\*4) stored distances while building up the table)

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tgjriu/2019_day_18_in_review_manyworlds_interpretation/omhpi6l/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_omhpi6l)</sub>

> **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · May 19, 2026, 14:33 UTC
>
> Stats for my C program were different, with a current runtime 1.2s.  I wrote my m4 version without re-reading my C version, so now I'm curious how much speedup I can get in either version by cross-pollinating ideas from the other.  Masking out my actual answers, my C program visits fewer nodes:
>
>     all paths explored, furthest distance 883
>     search done with 14467 iterations, 15470 nodes, 2499 depth
>     best path requires XXXX steps, using path lxzpinfmtawrcejvdkyqosubgh
>     search done with 16981 iterations, 26531 nodes, 9638 depth
>     using 4 bots requires XXXX steps, with path:
>     m          at   yq subgh  
>      r                      wc
>       dilxzp     ejv  o       
>             knf               
>
> and reading it now, I'm appalled to see how it has hard-coded storage for MAXWORK 10000 entries used as a linked list for maintaining the priority queue with O(n\^2) insertion effort, rather than something more efficient like minheap. For small enough n, compiled languages can let you get away with a lot of redundant work!
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tgjriu/2019_day_18_in_review_manyworlds_interpretation/omofd7b/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_omofd7b)</sub>

> **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · May 21, 2026, 16:26 UTC
>
> After more investigation, I [tried two different A\* heuristics,](https://github.com/maneatingape/advent-of-code-rust/pull/74) with somewhat surprising results on my first read. In table form:
>
>                         cache.entry()  todo.push()  todo.pop()  runtime
>     part 1 pre-patch    101494         23195        22762        5.3ms
>     part 1 O(1)-patch    96755         23054        21528        5.0ms
>     part 1 O(n)-patch   110269         25376        24334       10.1ms
>     part 2 pre-patch    120813         31437        33238       12.3ms
>     part 2 O(1)-patch    99325         30438        24419       10.7ms
>     part 2 O(n)-patch    33625         13826         6689        8.0ms
>
> where O(1) was pre-computing the sum of all minimum distances out from a key, and decrementing that as a key is visited; while O(n) is runtime-computing the per-robot maximum distance to any reachable remaining key (since the graph is an acyclic tree, this remains a consistent heuristic and does not run the risk of overestimating). Part 1, with just one robot, had too much overhead in recomputing O(n) every time, but part 2, with a stronger heuristic, was massively able to reduce the overall work attempted.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tgjriu/2019_day_18_in_review_manyworlds_interpretation/on318r6/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_on318r6)</sub>

---

**[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · May 18, 2026, 19:51 UTC

Hmm... I've got my work cut out for me squashing this one down to Pico size. I just re-ran my original Dijkstra-ish solution and it took 3 minutes and consumed \~700Mb of memory.

I do love a good search puzzle though; no idea why I didn't at least try out A\*.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tgjriu/2019_day_18_in_review_manyworlds_interpretation/omjhq3o/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_omjhq3o)</sub>

---

**[u/Boojum](https://www.reddit.com/user/Boojum/)** · May 19, 2026, 06:25 UTC

Hm.  I used Dijkstra for both parts and (when checking just now) my Python solution for Part 2 runs in 3.3s.  I've never really needed to reach for A* in any of my AoC solutions.

My node state for it was a pair of strings, with one string holding the collected keys in sorted order, and the other string holding the positions of the robots as the letter or digit of the cell that they're standing on.

For the later, I replaced the `@` symbols with `1` through `4`.  So a position string of "a2c4" means that Robot 1 is at the location of key 'a', Robot 2 is still at its starting position '2', Robot 3 is at the location of key 'c', and Robot 4 is still at its starting position '4'.

I do a pre-pass where I do a BFS from each key or starting place and store the shortest distance to every other key along with the set of doors in between them.  That list of doors is checked during the Djikstra search to determine if a potential move that moves a robot to that key is valid or not.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tgjriu/2019_day_18_in_review_manyworlds_interpretation/ommha5h/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ommha5h)</sub>

> **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · May 19, 2026, 07:28 UTC
>
> My approach is almost identical but for one key difference: in my preprocessing step I just BFS to the nearest thing and then stop, which means that doors are also vertices in the search graph.
>
>
> This works well enough for part 1, but it must be what's causing the search state explosion for my part 2 solution.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tgjriu/2019_day_18_in_review_manyworlds_interpretation/ommojs8/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ommojs8)</sub>

> **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · May 19, 2026, 08:04 UTC
>
> You're describing exactly what I did only with less efficient with the key tracking (I used bits instead of strings... and my robots were 0-3 on their starting locations).  I also didn't bother finding and 1tracking doors between keys.  If you're at a key, the zone it's in has been added to the starting zone, as the robot cannot leave the starting zone (the zone just gets bigger).  So the only doors that ever matter for a key are the ones between the start and it.
>
> Dijkstra was fine for part 1, but part 2, my old hardware and Perl do not let me get away with that (I haven't done a Smalltalk solution, but it really won't allow getting away with that).  I can cut that to 54 seconds with the best priority queue available.  It explores millions of states with a queue constantly up in the 666k range.  Adding the heuristic improves it by an order of magnitude, exploring only 300k states with a queue peaking at 220k.  I could certainly wait the difference, but the heuristic was so trivial to add for so much benefit.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tgjriu/2019_day_18_in_review_manyworlds_interpretation/ommsigp/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ommsigp)</sub>
>
> > **[u/Boojum](https://www.reddit.com/user/Boojum/)** · May 19, 2026, 10:45 UTC
> >
> > Odd!  I just checked and my Dijkstra implementation for part 2 explores 192k states with the queue peaking at 56k.  That seems more comparable to your A*, but without any heuristic on my part.  I'm surprised that your Dijkstra implementation had to explore so many.
> >
> > (And yeah, integer bit sets would have worked.  For some reason, I never think to use them in Python, even though I use them constantly in C++ for my day job since I do HW stuff these days.)
> >
> > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tgjriu/2019_day_18_in_review_manyworlds_interpretation/omnb1mm/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_omnb1mm)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · May 19, 2026, 18:45 UTC

My Perl solution only printed out the part2 results, after re-inserting the call to

 $part1 = p1(@inp);

it produced a lot of output, printing out the status each time more keys were found, part1 finishing in sub-second time.

The main problem was that in part2 I had no good heuristic, so even though I find the correct solution in a second or two, my program keeps searching for 26 seconds, until the the priority queue is finally empty.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tgjriu/2019_day_18_in_review_manyworlds_interpretation/ompzk9q/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ompzk9q)</sub>
