# \[2024 Day 6\] In Review (Guard Gallivant)

`Other`

The task for the day is to search a rectangular area (130x130 cells in my input) of a lab where a single guard is patrolling. Since there are no walls around this area, the guard will leave (and then randomly return presumably?) if her walk hits one of the edges. Before this happens, she always walks in a straight line until she hits an obstacle, whereupon she will turn right and keep going.

For Part1 we just need to simulate this process in order to count how many unique cells she will have visited before leaving.

Direct step-by-step simulation was the obvious choice, and afaik probably also the most efficient, except when walking in a horizontal direction where a language like Perl provides index/rindex, but I did not bother, just brute forced it to get the first star.

For Rust, C(++) and other low-level languages, direct simulation is a reasonable choice, so that's what I used here, recording in each cell that it had been visited with a bit per direction of travel.

For Part2 we want to introduce a single extra obstacle in the path the guard is about to walk, placed in such a spot that her path will turn into an infinite loop. I recorded the path taken in Part1, so for Part2 I just iterated over this path, checking what would happen for each possible choice. I could not see any obvious ways to short-circuit this search. 

I first had the good idea (NOT) to think that any choice had to be placed just after a point where the guard had previously passed going right. Such a location would indeed work, but not if the real solution depends on hitting one or more previously unhit obstacles before starting the loop. Since we need to determine all possible locations, this means that part2 is going to require far more work than Part1, but we are all used to that at this point.

My main problem is that [u/maneatingape](https://www.reddit.com/user/maneatingape/) is about an order of magnitude faster, so I must in fact have missed at least one huge optimization here!

Perhaps it makes sense to backtrack from each turn taken by the guard and check if a reverse path will hit a point previously visited, such that a right turn there would start the loop? 

There are far less turns than steps in the Part1 path, so this should be faster!

⇧ **5** ⇩ (86% upvoted) · 💬 **6** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1wylpf5/2024_day_6_in_review_guard_gallivant/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1wylpf5>

---

**💬 Comments** (6 archived) · Sort by: **Top**

---

**[u/Boojum](https://www.reddit.com/user/Boojum/)** · Oct 6, 2026, 07:01 UTC

> I could not see any obvious ways to short-circuit this search.

For my first implementation of Part 2, I just completely brute forced it  But then I revised it with a nice little optimization - a form of path compression.

Basically, besides caching the guard's path and checking only those as potential obstacle locations, I do four sweeps over the grid, one for each of the cardinal directions.  Let's say that I'm doing a left-to-right sweep and that I have a row that looks like:

     ........#................#..............

as I go, I'll note the position of the cell immediately to the right of the last wall that I passed, initializing that to the location of the cell off the grid, just to the left of the row.  And I'll record that last position for each of the cells as I go.  So for the above, it'll look kind of like:

     ........#................#..............   <- grid
    A         B                C                <- noted
    aaaaaaaaa bbbbbbbbbbbbbbbb cccccccccccccc   <- recorded

where all the cells marked `a` record cell `A` as the next interesting cell to their left, all the ones marked `b` record cell `B`, etc.   And I do similar sweeps for right-to-left, top-to-bottom, and bottom-to-top.

Collectively, that forms a precomputed jump table (width * height * 4 -> x, y) for any walkable cell and direction.

Now, obviously, that doesn't take into account our candidate obstacles.  But *those* can only interfere if they're directly between our current position and the cell we need to jump to.  In that case, we jump to position adjacent to the obstacle in the direction opposite to the way we were heading (i.e., stopping just before the obstacle).  Otherwise, we skip right to where the jump table tells us.  And in either case, we can go ahead and turn immediately, because we've either jumped right to an obstacle or we've run off the grid in which case it doesn't matter.

This does also mean that we may skip past some of the initial cells of entering loop.  But that's okay.  There's no loop without obstacles, so skipping right to the first repeated obstacle of the loop we're entering before checking if we've been here before is harmless.

On my machine, in Python, this optimization reduces the run time from 5.820 s down to 0.186 s.  Going by steps, for my input, the program goes from 18602352 steps down to 513840, so we're jumping about an average of 36.2 cells at a time with the jump table.

<sub>⇧ **4** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wylpf5/2024_day_6_in_review_guard_gallivant/pe69jdq/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pe69jdq)</sub>

> **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** `OP` · Oct 6, 2026, 09:36 UTC
>
> This is one of the ideas I considered back in 2024, but I did not understand/test that it would in fact help so much. I guess I was afraid of all the work needed for that initial scan, plus I could not figure out a really efficient way to include the new obstacle in the table.
>
> However, since the Part1 path visits about 25% of the total cells, it is in the same ballpark, and each step is significantly faster. Thanks!
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wylpf5/2024_day_6_in_review_guard_gallivant/pe6rvsk/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pe6rvsk)</sub>
>
> > **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Oct 6, 2026, 12:36 UTC
> >
> > Setting up the jump table by 4 linear passes over the input grid (every point knows every nearest obstacle in each cardinal direction, whether or not you ever visit a point in that direction) is probably the easiest to code up, but also consumes the most memory and takes an up-front initialization cost. It is also possible to do lazy initialization - for each point/direction that does not yet have a jump destination, move one square at a time until finding an obstacle, at which point you then assign jump points backwards along the incoming direction for as far as possible. The first pass through a given segment of the grid is slower, but all later visits along the same segment will have the jump point speedup, and you end up using less memory while still getting the speed benefits.
> >
> > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wylpf5/2024_day_6_in_review_guard_gallivant/pe7ji2u/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pe7ji2u)</sub>

> **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Oct 6, 2026, 12:07 UTC
>
> In addition to a jump table which gave me more than 20x speedup, I got some improved performance by tweaking how I checked for cycles. My first approach for detecting loops was tracking an array of bools per grid position and approach direction, where a loop happens if I land on an already seen point instead of an edge, but that required time to reset the seen points back to 0 each time I started on another candidate obstacle position. Faster, then, is tracking seen points as an array of ints corresponding to the id of the last obstacle position that reached the point, where a loop then requires matching a point's value to the current search id - with this tweak, I eliminated the cost of resetting a bunch of visited points between candidates.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wylpf5/2024_day_6_in_review_guard_gallivant/pe7e13r/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pe7e13r)</sub>

---

**[u/ednl](https://www.reddit.com/user/ednl/)** · Oct 5, 2026, 22:29 UTC

Without spoiling anything, I can at least say that one Ape tactic is multithreading for part 2.

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wylpf5/2024_day_6_in_review_guard_gallivant/pe3wilx/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pe3wilx)</sub>

> **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** `OP` · Oct 6, 2026, 06:21 UTC
>
> Thanks! I've written multi-threaded programs since I first got a PC with two CPUs, so in the 1990'ies, but for AoC I've gotten so used to total runtimes well under 100 us. At that point the overhead to setup and start multiple threads typically means that it would be slower.
>
> This means that I have more fun stuff to try. :-)
>
> PS. My most serious multithreaded programming happened around 20 years ago when I was part of the NTP Hackers group that maintain the Network Time Protocol reference implementation. I wrote a custom version of the ntpd deamon, portable between Linux and Windows, that would use all available cores/threads to respond to time queries with a heavily optimized (direct inspection of the relevant header bits in the raw UDP packet receive buffer) fast path to detect the common case of a client requesting the server time.
>
> When it all lined up the incoming packet was modified in place with the server info, then handed back to the network interface. It did not quite manage wire speed back in those days, because the target Linux kernel version required a single thread to receive all packets, so I had to use XADD-based lockless queues to hand each packet over to the N-1 secondary threads for actual processing.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wylpf5/2024_day_6_in_review_guard_gallivant/pe64iuq/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pe64iuq)</sub>
