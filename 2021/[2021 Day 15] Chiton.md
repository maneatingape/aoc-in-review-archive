# \[2021 Day 15\] In Review (Chiton)

`Other`

We're finally approaching the exit of the cave, but need to get through a tight area covered in chitons.   And so we have another grid of digits 1 through 9, this time marking the risk level, and we want to do some pathfinding (diagonal movement excluded) to minimize that.

The digits are clearly not uniform... it's easy to see that there a lot of 9s.  The histogram for my input is:

    1       1043    ####################
    2       774     ###############
    3       673     #############
    4       740     ##############
    5       808     ################
    6       935     ##################
    7       1076    #####################
    8       1427    ############################
    9       2524    ##################################################

For part 2 the grid gets expanded 25 times larger, with the values shifted around (another time when working with a language with 1-based arrays comes in handy, because you get used to working with mods with a residue on 1 to n).

The histogram for the full part 2 is:

    1       26923   ######################################
    2       29837   ##########################################
    3       32046   #############################################
    4       32814   ##############################################
    5       30082   ##########################################
    6       27007   ######################################
    7       24395   ##################################
    8       22940   ################################
    9       23956   ##################################

In both cases, I just did Dijkstra.  The search is weighted and it's good enough for this task.  In fact, for part 2, I just built the full 500x500 array to start (in different and creative ways between the different solutions... but still pretty hacky).  If I was doing a more focused search or cared about saving memory, I might have done a memoized function to return values... calculating only the area explored.  But with Dijkstra from corner to corner... everything gets explored anyways.  I probably tried the basic A* heuristic of step-distance at the time, and trying it again now... it actually slows things down a tiny bit (even though the heuristic is extremely simple).  But it makes sense... as an approximation, counting `1` for everything is pretty weak when most steps are going to 2x-9x more expensive.  So you're taking on overhead for very little potential benefit.

One thing you can try in situations like this, is to increase the heuristic (ie assume an average of 2 or 3 per step)... which makes it press forwards faster, but you lose the security that the first arrival will be the best, and need to run the queue out to make sure.  The idea behind making that trade is that if you can get a good approximation of the answer quickly, you can use that to prune much of the queue and potentially gain time.  A quick little try at that, and I'm not seeing any real benefit there.

Bigger benefits tend to come from simpler things.  One simple change is remember the direction you came from so you can quickly avoid back tracking and only deal with the other three directions.  One thing I remember about this... and you'll notice about the example given, is that the solution shown only goes down and right.  Left and up are not used.  Which means it's also finding a shortest stepwise solution.  I remember some people assumed that was a thing about this problem and coded it only checking those two directions.  And for some people that worked.  It's easy to create counter examples where that fails.  And for my input, you'll be over by 6 if you do that.  There is a slight detour off a minimal step path that gets you less risk.  But I remember that some people got lucky on this one.

Another thing I just tried today on revisiting was adding an additional check for if the risk of the step was going to fail the visited risk check before queuing.  So it gets checked twice... because another path in the queue might modify it before we visit (and normally I'd just have the one check there).  Avoiding that queuing actually has an impact (about as much as avoiding the backtrack).  I also switched up the priority queue to the one I normally use now in Perl (Array::Heap::PriorityQueue::Numeric)... that was an easy 33% speedup.  Not that the old queue (List::Priority) was particularly slow... the directory is filled with versions testing a wide variety of priority queue modules in Perl, and it outclasses them by a lot.  This problem was clearly one of the benchmark cases I used for testing these.

It also has Smalltalk versions using SortedCollection and my own Heap class.  Now that I understand that SortedCollection works backwards from what I expected (I had expected it to heap from the front not the end... I should have checked the kernel source sooner)... I fixed that.  My Heap class is actually still outperforming it though. Possibly because it has simplifications, like it uses a fixed size array.

In any case, searches like this are problems you can through a lot of effort into tweaking and optimizing if you want to.  I'm more casual with that, so I take the low hanging fruit and don't push things to extremes at the expense of elegance of the basic code.  But, even with that, I still had some fun with tweaking and experimenting.

⇧ **3** ⇩ (72% upvoted) · 💬 **3** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1ux1rtu/2021_day_15_in_review_chiton/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1ux1rtu>

---

**💬 Comments** (3 archived) · Sort by: **Top**

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jul 15, 2026, 10:44 UTC

You are right that Manhattan distance makes a lousy A\* heuristic (it shaves less than 5% of the paths but costs more computation in the process). And a mere dynamic programming approach that computes minimum risk going only right or down misses any required backtracking where the true path skirts left or up around a wall of higher tiles. But the megathread had a working heuristic that shaved over 75% of all possible paths without overestimating by additionally checking during the dynamic programming phase whether any tile can reach any better-scoring tile on the same diagonal. Although computing this pre-pass of information also requires visiting all 250000 nodes, the precomputation is less effort and more regular in memory access, leading to a net win in performance when I [tried it in Rust](https://github.com/maneatingape/advent-of-code-rust/pull/97), getting from 4.4ms down to 3.0ms on my laptop and input.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1ux1rtu/2021_day_15_in_review_chiton/oxnlfop/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oxnlfop)</sub>

---

**[u/TheZigerionScammer](https://www.reddit.com/user/TheZigerionScammer/)** · Jul 15, 2026, 12:48 UTC

This was by far the hardest problem for my amateur programmer self back in 2021. It was the first puzzle where I had to look up actual CS concepts like Dijkstra instead of hodge-podging a solution based on bad code like the other ones did, and I had to wait until after the year was over to do it.

Once I got that down, my initial solution was pretty slow, taking about 15 seconds or so for Part 2, and I had my program give regular progress reports and you could see it slow down in the middle of the program as the queue got large, because to find the lowest element in the queue I'd sort the list after every step which made it took forever. Then I learned how heaps worked, changed the way the queue worked to a heap (which in Python involved importing the module and changing about three lines of code) and then it ran nearly instantly.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1ux1rtu/2021_day_15_in_review_chiton/oxo65x0/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oxo65x0)</sub>

---

**[u/1234abcdcba4321](https://www.reddit.com/user/1234abcdcba4321/)** · Jul 15, 2026, 18:32 UTC

This was the puzzle where I first learned about Dijkstra. Though my initial 2021 solution was the sort where you just do a DFS and then reprocess a node if the value decreased, which is really slow.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1ux1rtu/2021_day_15_in_review_chiton/oxqdlgh/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oxqdlgh)</sub>
