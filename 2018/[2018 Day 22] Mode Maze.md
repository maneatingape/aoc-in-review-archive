# \[2018 Day 22\] In Review (Mode Maze)

`Other`

nd we arrive at our final stop in [\-483](https://en.wikipedia.org/wiki/483_BC).  Where we agree to help a suspiciously Santa-like figure find his friend.  Which will require spelunking.

And so we get a procedurally generated cave system to navigate, with different tools required to traverse each of three types of terrain.  Although there are only two actual tools (torch and climbing gear), "neither" acts as a third tool (and it even sort of referred to as the "neither tool" in the description to hint that it should probably be considered one).  And so each terrain type has two tools that can be used, meaning that you always have the option to switch (even in rocky terrain where neither is not an option).  I naturally built a 3x3 table to describe the valid tools for each terrain, but also a second table that for each terrain and tool, returns the "other" tool allowed.  Because we'll need to know that move option.  Even if it doesn't get used a lot because swapping tools is expensive.

Part 1 is the classic test case.  We have procedural generation here, and there's a test case you can run and print out to verify, but also the answer to part 1 is essentially a checksum that you've got the right map.  Always nice for problems like this before you get to doing serious work.

And for part 2, my initial solution just took the fact that we already had generated a large rectangle, and expanded it by a suitably large buffer and ran the search on that.  For an improvement now, I did the dynamic generation version with a function to return any location, and memoize the results.  It runs about 40% slower though.  Procedural generation is done by a pair of LCGs that run along the axis, and a recursive definition that multiplies them.  And so it very much has dynamic programming written all over it.  But a recursive generation of that with a memo has overhead that a static tabulation does not.  But it doesn't have to worry about wandering out of bounds like a static table does.  If someone's input wanders in a particularly odd way, it will handle it.

As for the search, I did A\* originally.  There's a good heuristic... direct step distance to the target plus time to swap if not holding the torch.  It does not overestimate, and so the first arrival will be the best... the queue does not need to be run out.  I do see that this was one of the problems where I benchmarked different priority queues for Perl.  The winner was Array::Heap::PriorityQueue::Numeric... it's a second of two faster than the others.  And only takes 3 seconds, which is great for a scripting language on old hardware.

Running a little test today where I removed the priority queue (and A\*) to see how bad that would be.  And it's not that bad.  It's still Dijkstra with checking visited times, and you can prune with tracking the minimum arrival time (once you get one).  To that extent, if you set the minimum at infinity/really big (\`\~0\`), then it takes just over a minute.  But if you tweak that to a number closer to the answer (my answer it 1089, so I tried 1200 allowing some leeway for other inputs), the extra pruning gets it to 30 seconds.  So, an order magnitude slower, but not something that prevents it as a solution.  Especially with a compiled language on good hardware.  So, it is more accessible than I thought.

Another little thing I did was look at the number of swaps.  My heuristic only counts the last if needed.  And for the best path in my input, only four are made.  So tool swaps really aren't a big thing.  In fact, testing different weights for tool swaps shows that 7 is a bit of a break point for my input:

     0   275
     1    67
     2    42
     3    25
     4    17
     5    16
     6    13
     7     4
     8     4
     9     4
    10     3
    11     2
    12     2
    13     2
    14     2
    15     2
    16     0

And so taking 16 minutes (or more) for a tool swap, it no longer becomes worthwhile, and there is a path (ie wet tiles do not wall it off).

This is another one of my favourite problems.  I like procedural generation, and a problem that uses it is going to be naturally be interesting.

⇧ **3** ⇩ (100% upvoted) · 💬 **17** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1sshn5l/2018_day_22_in_review_mode_maze/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1sshn5l>

---

**💬 Comments** (17 archived) · Sort by: **Top**

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Apr 22, 2026, 10:59 UTC

My C solution used static generation and a naive search - reprocess all O(n<sup>2</sup>) points until nothing changes to a lower score (would be easy to turn into a bit more Dijkstra by tracking which points to recheck). The answer was too high when I only looked at a slop of 5 rows/columns beyond the target, but correct when I used a slop of 20.

My m4 solution used dynamic generation with memoization. There, I tried both Dijkstra and A*, but Dijkstra was faster because the number of extra tiles visited with a max slop of 30 was fairly small compared to A* due to the thin rectangle nature of the bounding box, and still faster than the overhead (in m4) of computing a Manhattan distance at each point for a heuristic. But A* was faster when I did not artificially bound the search box.

I did not try to figure out if there was a more programmatic way to determine an ideal slop for the search bounds. Conceptually, too low misses paths where adding 2 steps to go into the next column avoids the tool changes that a hard boundary would enforce, but too high and the search wastes time on a larger frontier for no benefit.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1sshn5l/2018_day_22_in_review_mode_maze/ohlyo6l/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ohlyo6l)</sub>

> **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Apr 22, 2026, 11:12 UTC
>
> Oooh, you're right, an O(n\^2) time approach could bring me down under the memory requirements if I can stomach the increased runtime. The shortest path length is pretty short for my input, so it might not be awful.
>
> Since the maze is quite tall it might be possible to gradually lower the vertical starting height for sweeps as the search progresses.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1sshn5l/2018_day_22_in_review_mode_maze/ohm0hoc/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ohm0hoc)</sub>
>
> > **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Apr 22, 2026, 12:49 UTC
> >
> > My C solution took 117 cycles to settle; and based on my hard-coded grid bounds of 30\*820 (which was enough for +20 slop for my x and way more than I needed for my y, but might not be enough x slop for other inputs). That was a mere 2.9 million points visited, and still completed in a mere 220 ms on my laptop.  You are right that the band of frontier points gradually moves down the puzzle, so you could probably further reduce the number of points visited by paying attention to the largest y reached per iteration to then start the next iteration to only being at a fixed max delta above that maximum.
> >
> > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1sshn5l/2018_day_22_in_review_mode_maze/ohmg1md/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ohmg1md)</sub>
> >
> > > **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Apr 22, 2026, 14:54 UTC
> > >
> > > Did you need to go down as far as 820? The Y input for mine is quite close to 700, so I was hoping to get away with a grid size of 64x750. With an encoding of 2 bits for the terrain type and 3x10 bits for the distance\* to reach the square with each of the different tool types then I squeak in at 192kb.
> > >
> > > For the runtime I'll keep track of a min and max Y for cells altered in a pass and from that get a 'dirty stripe' to update on the next sweep. Should help a bit.
> > >
> > > \[\*\] Distance will actually be stored as distance minus the row Y to give a bit more range on the potential path length.
> > >
> > > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1sshn5l/2018_day_22_in_review_mode_maze/ohn4wqf/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ohn4wqf)</sub>
> > >
> > > > **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Apr 22, 2026, 18:22 UTC
> > > >
> > > > Another possible low-memory solution: 64x800 bytes (or so, this is still less than 64k), each byte encodes one grid point via 2 bits for the erosion type, and 3 bits for whether it has been reached by a given tool type (when populating the erosion type, blindly set the incompatible tool bit to 1, so that the visitation queues never move onto a square with incompatible tool), with 3 bits left over, and distance is implicit by when the point was first queued.  Then you run an 8-queue BFS: while clearing out the +0 queue for points to visit in the current time tick, you are inserting visit instructions into the +1 and +7 queues for viable neighbors - those that have compatible erosion type but do not already have the right tool bit set.  Storing a point in the queue requires 3 bytes (6+10 bits for the x,y coordinate, another byte to say what action to perform - basically which of the 3 bits to set if it is not already).  Each time tick rotates the window of which bucket to process and which two buckets to insert into.  The first time you reach the target node with the correct type, you know that time tick is the shortest path.  If the overall active frontier across the bucket queues never exceeds 20k actions, your total solution can still fit in under 128k memory usage.
> > > >
> > > > <sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1sshn5l/2018_day_22_in_review_mode_maze/ohoeaa0/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ohoeaa0)</sub>
> > > >
> > > > > **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Apr 22, 2026, 21:30 UTC
> > > > >
> > > > > I've just done a very quick, very rough test and the multi-bucket approach definitely has legs. Even if you allow duplicate states (pos + tool) to be queued then the maximum size any step bucket gets is around 320. Call it 512 for puzzle variation and you're still well in memory.
> > > > >
> > > > > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1sshn5l/2018_day_22_in_review_mode_maze/ohph0ww/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ohph0ww)</sub>
> > > >
> > > > > **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Apr 23, 2026, 13:36 UTC
> > > > >
> > > > > I combined both of our ideas and totally butchered my existing solution into an incredibly rough [\[proof of concept\]](https://topaz.github.io/paste/#XQAAAQDuFgAAAAAAAAARmknGRw8TogB3HRwjwWjiP8e00wvT5cESs4AUL3gvBTh20g/UzV3qbHys/WtS4615Wbr2dGhZWUnVjJKuMqRpSHC5kebUx3j5qToLm96KzGYGzxWOQQFn31GAQcOCLqqlxr2uTVsrJDp+92FGMg7iayGN4pTTWiSAh3b8zFL+oklLdSx7QUtNZpoIdrIMso4jqdSvpqP5ZiXED+r5DP3AV2OQfspU58xX7TVet0j/GXszssS/5rNUtbPVqiF2bJdMvKMcMY0cd7zltLRdrMHtK571vR132V8mUr/9G1Lg8rJlbapEg7IcktHgwoo01jRJl24SJJQKwvvCTNxduaEDHBtxASLTVN0rFSXkQavp7yBWZhCpV5UJin1T/t4P3vkwb+hAbvvdFdx5+VR/Go/7PHGUJpKEo1hyvc2uU39zut8VnAbfcyr0fB12kJfO84Pg+5b17M6i3nxS2UCQat8AA+6/iuZj0FGbLaOGo5D2uvCeNLjP9S+ohZwjiVAJQCEYkId/giDjZo8zJoGznC0lNLAd4JnwJgStkbbt5H4Eqn1rQDqgEvIdais0kTMSweWoRwPWCkDqdkxqVfRF5+kaAgbgLjIEtSGY3Dl5Crti9w2evi+f1eEIU3/7cLWKwUeoMPmLf9Kknjiu0JVTBgO1oa1jtf4u3rlNs8th/s24XsuPd0CmVoNtljvlyWazpkmeUyVUd1O7pfIOhu17sdUU4+4MCCeCALbvnuJlBL1YM3txqzlhAYNo0aociJvyQmvlGFNmzUwLF494k2a4CiFYkQKtihqgOqlaDqtK6ZvHtkaTLqLZCNCqxN2OAwZDI7FsXNhPGbVGmA5/bVMZVPw/ew4ewVlUyXJBqQuMj/SZHlCX2ySX2jp73g2lPigy7HQPtdBjgdWc8NbYspZ02hcHZODbyNJuYRNFZCbHw+OPZ2QDIS4VM20MCGnbBD20+KyZduuH74fRHvIXQOWbAQmBKU7e5kN+P4vCoJdGDljX52x4GMoydoSBpbsooo204cq+M019+ni6Vod6kMSxfVMomIo+rgEZyRcjXviBQtyfvrb6w+knyAdu1kKeGu58OApGviMWQpB1XmqrjHh/wK35yY6cKT5MHNzApQv5lA4FLsHqDVirej+LtKZvJ7+LNz+oUvmyzIhIuwnhhN50Df4ZlTdtJpGjjRFvxPuS9TbIjACsSUP8Zo3ATjWeVn7UAoFN5ld+QDjpKLG7pbCuY7vs5YIAdllXp+PwTLqoF7BciQAGfagTA94CJGkf4rT1VuyhA5bMrbevkWMp5tzNpXD//YfW3sUezKmGr1Y6ZELH48kYDDiKy4F3ZCnftquNXkmOaqbhZHUQE8Ik/nEv9LnrGpWiyJuPTHD6NTFJC47fKtBPEDwkgAyukgSA8dX1HwNikZQHGCyIarXGPc3IKtWftRLFYB4W0hMQQap6JHTnt4NyfDk6C087MQbFvNSFWWnfLHzA5VDr1AvuyO3oMKj/ughTv5ibZDevL+58/KFaKFB9i8+3YWze/MX6/Hx/nuCCUj2MzhW5ffo7dyEOXTm7rJoZ7Bys5ZSebvHzoLDGa9i+bTjep3ql3VDuV6zUtztPk1A/23GNyCtq8UD8IgXG7gX1z4mceTgrtughwFshq2R0d0K2925Y5+V2dBsOet1LKk0GL6CteliLLHX2AOrwh9PKNeOKrlK7V5b2OnkYe1WZh3c4J9sJMjtiGMs5wOnWDm/wAe0VeoDMogTcCE1GxBpBoEanzpchXLYBG6rxzM5g/BabYo9O80dRA3F1cnqiuiPVwXQY+YeVZgzfDsYYu4UbmAnnKKihp2qMjR4ziPj9tTOKTg45PKMrb5dy36sm5/lONWVZCRDHZ3GSHlrMdiwju67jT1NBjyubFZtuN1rVj/Lml3BRPo1/4uBk8dZUhGpaxwaSHuCaAOIGmFd2WZdP3DR5+ROKaPrFWlQskpwtPMr2Tni0XhiVVUMP0fb5bEYut0ZueotLf0SLEJIuLHbzna3J0YkF5RZOMJdyBBe50zjATGETXK3urF1EWqQiNhPlo+yZLglvJLoOJzBRYDtgg29OObcGDPRAQql0yfn94JiBL0OD4Ug0e855353pid9D/eOpKB9lXnV4+DK9MfXb5OBz5v3bAEKbWW/xerixaAnPacKAqAYQNq0Z6gnOSu9N+lusL61clPE7OivA0chsuLzT+H91xMnsyeXzA/GwHymG2w5H1ZFptNlJACWyeHoOcGAcR5pHM5kR4aNzm+5dXXpgiZfvOJcOeDKtuvcpSMd+sM34shlheJN4HW+fUAHT4AzV1ZKibJL8885GvRHZr65SqrfuBxhs5p8ZU8xc4lyxjQhB98UJhasK9sBsBrJYj53RISfUaBphPE3Xbgfj/+FKO49wzVEbzlSvRrsLToVdXBE/2NXH2l/sK50TWmR7JhfCYYt6274WQcWOR7c0tVsqrMpbh14pP7d95cCDN7/A4erQJcjpuCEDRMA4G4XzWY6EReAHs8FgdJ0M1k5Jb/hmjDcbzDexPQIikQ61WQ+5OGKr8n9RBXrTkNEEtoFnKUgUvCeA55OBajWhZ+K9lPCQ/lnRmFYaOsx0XYGg3iSEpV8DHykOxF1lfB0Zwzs9QlNkc1I3EexW8YCkrCCPycSWmfuwNZ/6FHTufqyHYy3jVnkbkqCc5pTG7qaCFDl0V/+FfE/mqtX4//aFEz0=) which explores an 80x1000 cave in under 30kb, using 8 search queues and a sliding 80x160 strip. The narrowest strip my input can get away with and still get the right answer is 93, so there's some opportunity for tuning the window size based on possible inputs.
> > > > >
> > > > > I haven't written it for speed but there's a possibility it might be a decent approach for that as well, since it should fit entirely within the L1 cache of a modern processor.
> > > > >
> > > > > Good teamwork, thank you for your help!
> > > > >
> > > > > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1sshn5l/2018_day_22_in_review_mode_maze/ohtgzb6/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ohtgzb6)</sub>
> > > >
> > > > > **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Apr 22, 2026, 20:44 UTC
> > > > >
> > > > > I like it, good idea!
> > > > >
> > > > > I also thought about another approach as well: you don't really need the full grid in memory all at once. The idea of the 'dirty stripe' being the block of rows that are still active can be turned into a ring buffer approach. You generate more rows on demand as you get to the bottom of the active block and discard upper rows as soon as they've settled with no possibility of updating further.
> > > > >
> > > > > I've no idea (yet) about how deep the active slice would get, but I suspect it's going to be proportional to the width of the search space. Even if you're generous with a width of 80 and have a worst case strip depth of double the width, a 12,800 element grid is going to be easy to fit in memory even without aggressive bit packing.
> > > > >
> > > > > Tbh I'm still tidying up some bits on the micro solutions for years 2015 & 2016, so it'll take me a while before I even get to 2018 at this rate. (Currently resorting to hand-rolling MD5 in asm, because the Cortex-M0+ really isn't great for that type of computation and GCC isn't generating the best code for it either).
> > > > >
> > > > > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1sshn5l/2018_day_22_in_review_mode_maze/ohp7xlv/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ohp7xlv)</sub>
> > >
> > > > **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Apr 22, 2026, 17:14 UTC
> > > >
> > > > 750 is too small - [this megathread](https://www.reddit.com/r/adventofcode/comments/a8i1cy/comment/ecd9rkx/?utm_source=share&utm_medium=web3x&utm_name=web3xcss&utm_term=1&utm_content=share_button) went to a target of 796 (further than my actual input).  In testing that input, my m4 code explored as far as 802 on the frontier, but I have not yet instrumented my code to show the maximum y on the actual path it selected.  I guess that's the next thing I need to do (instrument my code to display max x/y on the path) before throwing all the megathread triples at it.
> > > >
> > > > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1sshn5l/2018_day_22_in_review_mode_maze/ohnzmj7/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ohnzmj7)</sub>
> > > >
> > > > > **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Apr 23, 2026, 08:39 UTC
> > > > >
> > > > > My Y target was 797.  The frontier only hit 798. This, along with the fact that the width of the bounding box for my path is 70, means I probably got one of the more interesting inputs.
> > > > >
> > > > > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1sshn5l/2018_day_22_in_review_mode_maze/ohs9t2m/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ohs9t2m)</sub>

> **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Apr 22, 2026, 11:20 UTC
>
> Slop: for my input I need a minimum of +31 on the X and 0 on the Y to get the correct answer.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1sshn5l/2018_day_22_in_review_mode_maze/ohm1l75/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ohm1l75)</sub>
>
> > **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Apr 22, 2026, 11:47 UTC
> >
> > Mine needs a minimum of +63 to X.  That's why I buffered things right out to 200... that way the entire search is inside, not just a minimum path.
> >
> > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1sshn5l/2018_day_22_in_review_mode_maze/ohm5o6o/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ohm5o6o)</sub>
> >
> > > **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Apr 22, 2026, 12:35 UTC
> > >
> > > Was that a +63 in the frontier of points explored, but not ultimately in the final path, or did your final path actually travel out that far?  Based on the megathread, it looks like everyone has an x coordinate less than 20 and a y coordinate greater than 700.  I have not yet tried to collect as many distinct triples (depth,x,y) from the megathread to see how they fare on my solution, but this one looks like it will be easy to find a number of candidate inputs; but it would also be easy to play with other depths to just see what happens as the generator changes based on different seeds.
> > >
> > > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1sshn5l/2018_day_22_in_review_mode_maze/ohmdgh0/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ohmdgh0)</sub>
> > >
> > > > **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Apr 22, 2026, 12:50 UTC
> > > >
> > > > The frontier of explored points was 143.  This is the found path.  As I said, the 7 cost for swapping is a break point.  The number of swaps drops from 13 to 4 at that point.  It's become more valuable to detour further out for less swaps.
> > > >
> > > > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1sshn5l/2018_day_22_in_review_mode_maze/ohmg6p1/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ohmg6p1)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Apr 22, 2026, 12:24 UTC

From the megathread: [https://godbolt.org/z/I3\_5Yj](https://godbolt.org/z/I3_5Yj) was a clever demonstration of using the compiler to generate a runtime O(1) answer to part 1 ;)

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1sshn5l/2018_day_22_in_review_mode_maze/ohmbpkw/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ohmbpkw)</sub>

> **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Apr 23, 2026, 00:30 UTC
>
> After testing those 11 (plus my input as the 12th), only one of the depths (6969) had a winning path that descended below the target, and by only one row.  All others had a winning path from the left, right, or above.  But the x dimension had wider variation, from as small as target at 9 and path through 21 (slop 12), to as large as target at 6 and path through 51 (slop 45, depth 4845). An A\* search with heuristic of Manhattan distance to target + 7 if tool is not torch, and with no constraints on grid size, often branched the frontier as far out as x=142 (so hard-coding a grid to 150 never reached the right edge, but hardcoding the right edge to target+30 will get some inputs wrong). I'm guessing that means I did not come across musifter's depth, since I did not see the slop 63 among the triples I scraped from the megathread.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1sshn5l/2018_day_22_in_review_mode_maze/ohqcu91/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ohqcu91)</sub>

---

**[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Apr 22, 2026, 10:57 UTC

I always love this flavour of puzzle, encoding state as part of a multidimensional search.

I took a look at the queued search space for my solution earlier and it looks like I'll have a bit of a challenge to get it under my \~200-220kb memory restrictions; just under 82,000 states. Even at 3 bytes per state ID I'm going to run out before I even store distances against those states. Might be able to make it fit encoding the distance as part of those 3 bytes as well, but it's a tight enough squeeze that I'll need to check how much the standard libraries are allocating.

I'm currently using a Dijkstra-ish search, so I'll be swapping over to A\* to see if the search space ends up coming out smaller. Failing that, it'll either be seeing if there are decent pruning strategies or declaring this one as another RP2350 and above puzzle.

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1sshn5l/2018_day_22_in_review_mode_maze/ohlyewh/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ohlyewh)</sub>
