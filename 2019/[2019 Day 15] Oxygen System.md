# \[2019 Day 15\] In Review (Oxygen System)

`Other`

Today we find out that a portion of the ship has gone pink.  In FTL, I might just leave it... it helps stops fires and boarders.  Saves me from having to open the doors manually for them.  But since we're not going to be shot at or boarded, it's probably safer to restore it.

This is a natural step-up from the previous Intcode problem.  There it was beneficial to track locations received on output to decide on input.  Here the input is like a function call that we receive later on the output side.  And so the communication between the two is more involved.  You need to track the robot's position while trying moves (which may fail) and explore the area.  So maybe this isn't FTL, but Duskers or Suspended.

This is one of the benefits of Intcode, the map is in a black box that can be explored and not simply loaded.  And I never took it further than that.  There is official sample code, and quick glance in seems that there's a table of doors between the cells, and they're stored in binary using a threshold (looking at a dump, the table indexing is done at 206, and the threshold is tested at 210).  Since I've seen the maze, I know it's a standard recursively generated one with no-loops, left-hand rule friendly.  So it's a bunch of cells with doors between them... which is why I image the table is half the size you'd expect.  That's my first impression at least.

But I've only done this one as a black box, exploring and building the maze.  Since we're moving with our exploration, recursion would seem to be the way.  Except for the fact that the communication is through a machine... so I skipped on recursion, and just did the equivalent stack algorithm myself.  When I send a move push it on the stack.  If the output tells me it fails, I mark the wall, otherwise I mark it empty/O2 and move there.

If the input can't find a place to try it's at a dead end, so we need to backup.  So, pop the last move off the stack and do the reverse of it.  The movement order in the list is interesting in that it's NSWE with a base index of 1.  If it was 0, the function to reverse is easy because of the NS and WE pairing... just toggle the last bit (with XOR).  Fortunately I was doing Smalltalk solutions and was very used to having to deal with this problem (1-base arrays vs 0-base mod residues).  And so reversing is `((move - 1) ^ 1)) + 1`.

Part 1 is easy, it's the size of the stack when we get to the O2.  There's no open spaces or loops to short-cut.  For part 2, I initially felt like doing something silly... so I did it as cellular automata (I just wanted to write one and it hadn't come up).  For Smalltalk I did a more standard breadth-first flood fill.  Of course, you could get fancy and build a weighted graph of paths between the intersections (there actually aren't many) as you explore, or try to collect the size of the longest path as you "recurse" back to the starting point.  But, the fact that the intersections are few and make for a small graph also makes flood fill just rip down them.  So I don't know how much benefit you'd get.  Exploring the maze with the Intcode machine takes essentially all the time.  That's the bottleneck.

And so we're continuing to expand into what Intcode allows for in the problem space.  Overall, a nice little problem that I've been happy to just leave as a black box.

⇧ **3** ⇩ (100% upvoted) · 💬 **7** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1tdtj6w/2019_day_15_in_review_oxygen_system/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1tdtj6w>

---

**💬 Comments** (11 archived; Reddit counted 7) · Sort by: **Top**

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · May 15, 2026, 12:02 UTC

My daughter LOVED playing my [interactive version](https://repo.or.cz/aoc_eblake.git/blob_plain/HEAD:/2019/day15-in-barem4.mp4) (screen grab video, no audio) written in barem4.

I found [this post](https://www.reddit.com/r/adventofcode/comments/eay47j/2019_day_15_how_the_explorable_area_is_stored/) very helpful in analyzing the black box, at a bare minimum for helping me solve the maze with fewer intcode interactions (moving two steps per change of direction is less time spent sending a command that will fail). The fact that the maze is wall-hugging-friendly means that you can solve parts 1 and 2 by the same algorithm: start at distance 0; crawl the wall and increment distance for each square encountered for the first time during the part; stop when reaching output of 2. Part 1 is then the distance of the last square, and part 2 the maximum distance seen along the way.

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tdtj6w/2019_day_15_in_review_oxygen_system/olxo005/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_olxo005)</sub>

> **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · May 15, 2026, 22:44 UTC
>
> I wasn't going to do double steps... that would break the example.  As would assuming that the start and O2 are in dead ends (they're two points in the middle of a hallway).  I don't like special casing for examples.
>
> What you described can't be what you mean.  There are trivial counter-examples to that:
>
>         ###
>         #.#
>     #####.###
>     #S.....O#
>     #########
>
> Start at S, left-hand on wall, you walk into the spur and see 8 new squares by the time you get to the Oxygen.  That's not the distance for part 1 or part 2.  The distance for part 1 isn't incrementing on "squares encountered for the first time", it's the length of the path when you get there.  I'm pretty sure you want to at least subtract the spur when you backup.  But even with that, the maximum distance you see counting from S is typically not what you want for part 2, which wants the furthest from O, which you're not counting from at all.  And you might not have even seen yet.  So you certainly can't stop then.  
>
> I finally got around to doing a collection one-pass method.  It involves something we'd seen before... common ancestors.  If we assume that the maze is a tree with the Start (as root) and O2 in dead ends, then the structure is a weighted graph something like this (but bigger and more complicated):
>
>         C
>        3|
>         |  4    1
>     S---A------B-O
>       2        |
>               5|
>                |
>                D
>
> The answer for part 1 is SA + AB + BO = 7 (the path length).  The furthest distance you can travel from the start is SA + AB + BD = 11.  That's not useful for either, because the answer for part 2 is OB + BA + AC = 8.  And the key spur you want (AC) ends at a much shorter depth from the start.  Even if you use left-hand rule and find CABO on the way, you haven't seen BD, and it could be a million long.  And you can't just decide to explore BD before BO, because you can't know which is which until you do.  So I really don't know how you can stop and answer both parts "when reaching output of 2".
>
> The answer comes from the combination the depth to O and the spur depth along common ancestors on the SABO path (sum from O to the ancestor + the distance from the ancestor to the far depth of the spur).  It's the max of SO, AC + AO, and BD + BO... change the weights and any of those can be the answer.  So you can't just stop at O and give the answer... instead that's when you need to start processing for part 2 (because now you can).  What I did was to continue what I was doing (measure spur depths as I run into them and report back).  Then while backing up the path, I now have the distance to O (number of pops back up the path) to add to the side-spur depths I find/found and compare.
>
> Of course, another way is to scrap everything and start building a new map at O (now that the robot's there)... the maximum distance you see from there is the answer to part 2.  But that also involves re-exploring everything, when you could have made notes.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tdtj6w/2019_day_15_in_review_oxygen_system/om19k51/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_om19k51)</sub>
>
> > **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · May 16, 2026, 02:37 UTC
> >
> > Maybe I worded the intent poorly. But using your small example, and first avoiding the 2-step optimization, my code would hug the left wall (hugging right would also work - the point is picking a consistent pattern). On every successful move, if the next square was not defined in the current part, define it to 1+ the square I left, otherwise number nothing. This automatically drops the numbering back the next time I revisit a square to move on to another branch.
> >
> >         ###
> >         #.#
> >     #####.###
> >     #S.....O#
> >     #########
> >
> > My first moves for this board, followed by response in (), would be 1(0) 4(1) 1(0) 4(1) 1(0) 4(1) 1(0) 4(1) 1(1). The board now looks like
> >
> >         ###
> >         #.#
> >     #####5###
> >     #S1234.O#
> >     #########
> >
> > I continue with 3(0) 1(1) 3(0) 1(0) 4(0) 2(1) 4(0) 2(1) 4(1). The board is now
> >
> >
> >         ###
> >         #6#
> >     #####5###
> >     #S12345O#
> >     #########
> >
> > I did not remark the first 5 or the 4 when revisiting, but the new 5 was marked as 1+ the previous square, not my path length. Finally, I send 1(0) 4(2) and end part 1 with an answer of 6 (what I would have marked the O square), then I reset my numbering for part 2. If you assume O is always in a dead end (true for the inputs I've seen and based on the sample from Eric's compiler), the only way to get back to tile 2 while wall hugging is to visit the entire board (if it is not in a dead end, then you have visited the entire board only when you return in the same direction as your first visit). No stack needed, just grid storage that can be reset every time intcode returns 2.
> >
> > So my part two wall hug starts with 3(1) 2(0) 3(1) 2(0) 3(1) 2(0) 3(1) 2(0), getting me to
> >
> >         ###
> >         #.#
> >     #####.###
> >     #S.4321O#
> >     #########
> >
> > Eventually I hit the S square and retrace my entire path back to 2 (less code that way than to fight out that I can travel a shorter path without remembering the branch length to the dead end I previously explored during part 1). Alon the way, my highest square marked was 6.
> >
> > If I enable the two-step optimization, the exchange is slightly shorter:  1(0) 4(1) 4(1) 1(0) 4(1) 4(1) 1(1) 1(1) 3(0) 1(0) 4(0) 2(1) 2(1) 4(1) 4(2). Then 3(1) 3(1) 2(0) 3(1) 3(1) 2(0) and so on. I still hugged the left wall, but skipped probing that the wall exists on the moves between pairs of possible intersection points.
> >
> > Can it be made more efficient? Yes. But not without more code.
> >
> > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tdtj6w/2019_day_15_in_review_oxygen_system/om2blat/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_om2blat)</sub>
> >
> > > **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · May 16, 2026, 14:35 UTC
> > >
> > > So today I experimented with remembering known walls to see if that could help my runtime. Sure enough, marking a wall every time intcode returns 0, and then rotating to face away from any known wall before commanding intcode, did not change the number of successful moves I had (still 2834 returns of 1 and 2 returns of 2), but did reduce the number of failed moves I had (1417 down to 442), cutting my m4 runtime from 1.41s down to 1.11s while still running the intcode unhacked. About the only way I can improve time from here is to bypass the intcode execution to just read out wall data directly from the intcode (aka reverse-engineering the mapping from x,y into table offsets, plus scraping the magic number in my input file for which threshold determines open vs. wall for those table entries).
> > >
> > > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tdtj6w/2019_day_15_in_review_oxygen_system/om4zknq/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_om4zknq)</sub>
> >
> > > **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · May 17, 2026, 12:38 UTC
> > >
> > > Yeah, I wasn't sure which of many possible interpretation that fixed your initial comment you were talking about.  Now I see that it's essentially the one I mention at the end... two searches, restarting in the middle, tracking path length.  Just in the grid, which is sort of the opposite of what I record... I want spurs to tell me how deep they go rather than how deep they start (it's also more general... the depth of a spur is relative only to its entrance where you are).  The effect is like a recursive function returning 1 + max(children).  
> > >
> > > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tdtj6w/2019_day_15_in_review_oxygen_system/omap94t/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_omap94t)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · May 16, 2026, 02:50 UTC

Since we already have code to restart parallel intcode machines (you did solve day 7, right?), another viable solution (albeit memory hungry) is to spawn a 3 new intcode machines from every square reached (from current pc and memory, not reset from beginning), and only run them straight until hitting a wall, forking off more each square along the way. Most such machines will be short-lived, but your BFS frontier will find the distance to O without having to track any shadow grid storage yourself (ie your forked machines become your tracking mechanism)

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tdtj6w/2019_day_15_in_review_oxygen_system/om2dm9d/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_om2dm9d)</sub>

> **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · May 30, 2026, 22:02 UTC
>
> Actually it wasn't that memory hungry! I ended up getting a 10% speed boost; my previous wall-hugging solution took 116778 Intcode instructions (because I hugged the wall until finding the oxygen, and then once again hugged the wall for the entire maze until reaching the oxygen, rather than trying to store the grid points as I went and then BFS my own memory without further use of intcode); but my new solution that forks two new Intcode machines at every intersection and then walks the frontier of all of the machines one step at a time until hitting a wall executed in only 84948 instructions (my savings are all in part 1, where I can now stop as soon as the frontier hits oxygen, where the previous wall-hugging went further into dead ends; my part 2 was no worse because I was previously walking the entire maze). I could get that down even further by running the BFS just once and storing my own grid copy, then solving part 1 and part 2 off of the memory I stored, even though my ultimate plan is to solve with 0 instructions of intcode by just reading the table of doors myself.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tdtj6w/2019_day_15_in_review_oxygen_system/oou6mdf/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oou6mdf)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · May 16, 2026, 15:34 UTC

I wonder how long it would take me to produce an intcode program that behaves like the example, as a way to test whether a solution is assuming things specific to the input files (Eric only gave us the IO pattern, but not an actual program, for the example)

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tdtj6w/2019_day_15_in_review_oxygen_system/om5ba85/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_om5ba85)</sub>

> **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · May 17, 2026, 01:18 UTC
>
> Apparently, less than afternoon. Posting the resulting program, in case it might help someone in debugging.
>
> 3,135,1008,135,1,134,1005,134,31,1008,135,2,134,1005,134,42,1008,135,3,134,1005,134,53,1008,135,4,134,1005,134,64,99,1001,136,0,138,1001,137,-1,139,1106,0,72,101,0,136,138,1001,137,1,139,1105,1,72,1001,136,-1,138,102,1,137,139,1105,1,72,1001,136,1,138,101,0,137,139,1002,139,6,134,1001,134,104,134,1,134,138,86,101,0,-5,134,1006,134,99,102,1,138,136,1002,139,1,137,4,134,1106,0,0,0,0,0,0,0,0,0,1,1,0,0,0,0,1,0,1,1,0,0,1,2,1,0,0,0,0,0,0,0,0,0,0,3,2,0,0
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tdtj6w/2019_day_15_in_review_oxygen_system/om8a4xj/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_om8a4xj)</sub>

---

**[u/Boojum](https://www.reddit.com/user/Boojum/)** · May 16, 2026, 06:33 UTC

I found recursion straightforward, even with the communication through the machine.  For each neighboring square that I hadn't already visited via a shorter path, I'd try to move to it.  If the move succeeds I'd update the distance to it and recurse.  On return, I'd simply move in the opposite direction to move back (since I knew it was a valid move.)

I also didn't both marking walls, only reachable squares and their best distance.  That turned out to have made Part 2 pretty easy.

Admittedly, a BFS would have been more efficient than a DFS that might re-traverse squares it's already been to if it finds a shorter path to them, but in practice it was efficient enough to solve the problem.

I remember that I definitely enjoyed this one.

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tdtj6w/2019_day_15_in_review_oxygen_system/om36ipg/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_om36ipg)</sub>

> **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · May 19, 2026, 09:16 UTC
>
> It depends on your implementation.  With low-level implementation with breaking on I/O and restarting the machine manually (something I added as an option on day 23), I can do send input, restart machine, receive output, handle and recurse.  Or with multi-threading and multi-process I/O and queuing, the Intcode machine will block and maintain state... but then you need to worry about concurrency issues.  But with a single-threaded high-level event handlers... you're not supposed to be restarting the machine (that could be bad), that happens on return.  
>
> And so I just recurse by maintaining the stack myself.  It's the exact same thing, and I want the path.  Recursion would do that, but hide it on the stack where I can't see it unless I build it anyways.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tdtj6w/2019_day_15_in_review_oxygen_system/omn07yc/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_omn07yc)</sub>
