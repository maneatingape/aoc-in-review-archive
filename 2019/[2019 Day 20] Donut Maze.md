# \[2019 Day 20\] In Review (Donut Maze)

`Other`

Today we discover a strange pattern (a heart?) on Pluto, which is apparently a relic of the long-lost Pluto civilization, that could fold spacetime.  The most notable thing is that this isn't news to us... Plutonians are apparently famous for this.

And so we get another maze search.  This one isn't as big as the previous, because there's a huge hole in the middle.  Which makes parsing one of the larger parts of this problem.  The core basics are ultimately going to be the same as day 18, make the maze into a graph and search that.  With the addition of the recursion in part 2 adding a third dimension (depth).

So for parsing, I find the dimensions of the hole while reading in.  Then I do:

    foreach my $x (3 .. $MX - 3) {
        $Port{ $Grid[0][$x].$Grid[1][$x] }{out}       = [    2,$x]  if ($Grid[0][$x] =~ m#[A-Z]#);
        $Port{ $Grid[$MY-1][$x].$Grid[$MY][$x] }{out} = [$MY-2,$x]  if ($Grid[$MY][$x] =~ m#[A-Z]#);
    
        $Port{ $Grid[$In_top+1][$x].$Grid[$In_top+2][$x] }{in} = [$In_top,$x] if ($Grid[$In_top+1][$x] =~ m#[A-Z]#);
        $Port{ $Grid[$In_bot-2][$x].$Grid[$In_bot-1][$x] }{in} = [$In_bot,$x] if ($Grid[$In_bot-1][$x] =~ m#[A-Z]#);
    }

A scan along the four key lines for a label, get the other half to make the name, assign that to the location.  Then another scan for y.  It's not pretty, but the input is a bit tricky and this is functional and gets us something easier to work with.

With all the portals found, I can then make a jump table between the ins and outs.  As well as mark the Grid locations with a `*`, so that the searching on the grid has a mark to easily tell it that there's a portal there.

For part 1, it's all searching on the grid, as there's no point in building the graph yet... you just want one path: AA to ZZ.  The `*`s mark where jumping is available to queue up as a move.  And I just use BFS.  There's nothing weighted, and there's no easy way to judge how close you are when you're jumping around.  And it's fast... the maze isn't that big and has a huge hole.

For part 2, I do the standard and build the graph with BFS and toss the grid away.  Jumping adds ±1 to depth and there's a special case, in that ZZ is only on the outermost level.  Now that it's a weighted graph, we move on from BFS.  And I went A\*... the heuristic being to add `depth * width` (of the doughnought).  Because that's the minimum distance possible (cross from in to out, depth times).  It helps keep us from getting too deep.  And it does make things more than twice as fast.  It's not so exciting for the Perl solution that runs under a second without it already.  But for Smalltalk, it makes 11s into 4s.

I believe this might be the problem where I wrote my own Heap class for Smalltalk... because SortedCollection was was behaving awful.  It was only last year that I actually bothered to look at the kernel implementation of that, and see that it is a heap, but instead of the top being at the front (like you'd expect from priority *queue* and the standard array implementation of heap), you need to use `removeLast` to get the proper behaviour.  Which is just weird.

There is an interesting side to the examples, in that we're given an example in part 1 that goes infinite for part 2.  So I added a limit to the depth to catch that for when the test harness tries it.  The search space for mine goes to 77 layers (although the solution only goes to 36... I chose 200.  For Smalltalk I added an exception not to test that file with the part 2 solutions... unlike the input which ticks through the layers really fast, that case explodes and starts grinding.  I don't know how long it would take to even reach 78.

And so, another fun little search problem to play with, with it's own little quirks.

⇧ **3** ⇩ (100% upvoted) · 💬 **7** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1tiigof/2019_day_20_in_review_donut_maze/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1tiigof>

---

**💬 Comments** (13 archived; Reddit counted 7) · Sort by: **Top**

---

**[u/Amerikrainian](https://www.reddit.com/user/Amerikrainian/)** · May 20, 2026, 12:38 UTC

Can you explain why you choose Astar over Dijkstra quite a bit? I haven’t worked through this year much, it was when I was still getting to grips with programming, but nobody could really explain when you use one over the other in the way that made sense to me. Like I get Dijkstra is a degenerate case of Astar but that’s it.

It doesn’t help that I skipped our AI course and algorithms didn’t cover it for us.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tiigof/2019_day_20_in_review_donut_maze/omurkpq/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_omurkpq)</sub>

> **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · May 20, 2026, 13:43 UTC
>
> Mostly because there was a simple heuristic that could be used to estimate the remaining distance.  What A* adds is a little DFS-like direction to a BFS.  The heuristic is there to expand the search more in the direction you think will be good than just expanding in every direction equally.
>
> There's also the fact that this maze is bottomless.  The the search space will just keep diving to lower depths until you get the solution.  The A* heuristic I use increasingly discourages that, while definitely being less than the actual distance (it's not really close).  And because it doesn't over-estimate, that means that the first solution you find will be the best, so can still stop then.
>
> There are problems where getting a good heuristic is hard, or can't really direct things, or is just more work to calculate than you can gain.
>
> And it sometimes can be beneficial to over-estimate.  That can force A* forward to find a solution.  But it might not be the best, and so you'll need to run the queue entirely out.  But you can use the currently found minimum to prune things so the queue might be flushed really fast... which is why you might do this, sometimes a good estimate to prune with is the most valuable thing.  This is the sort of thing that you can experiment with to see what works.  
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tiigof/2019_day_20_in_review_donut_maze/omv3r1w/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_omv3r1w)</sub>

> **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · May 20, 2026, 15:35 UTC
>
> I look at it as Dijkstra focuses the search on the minimum path possible, regardless of how large the search frontier may get; while A\* focuses the search towards reaching the goal with the intent of pruning out portions of the frontier that are less likely to matter. Giving A\* a heuristic of 0 gives the same results as Dijkstra; however, it sometimes possible to implement Dijkstra more efficiently than A\* with a heuristic of zero. In particular, if all possible moves are length 1, then Dijkstra is itself a special case of BFS - but it is more efficient to implement BFS with a deque rather than a priority queue (pop nodes off the front, push on the back, and you will visit all nodes of the same depth in order before moving to the nodes of depth+1, so no priority sorting needed). A\* has more power than Dijkstra, but how much more power depends on how well you can come up with a heuristic that prunes useless branches without overshooting the goal. If you have an A\* heuristic that is consistent (it never over-estimates), it performs identically on your original graph as Dijkstra would on a rewritten graph where you adjust all node lengths by the heuristic, and you will never revisit a node (when you reach any node, including the goal, you have the shortest path). But A\* also works with a heuristic that is admissible but not consistent - intermediate nodes might overestimate, and therefore you might later revisit a node with a lower score from a different path, which in turn may revisit other nodes, but if your priority queue can efficiently handle promoting a queued node between priorities, you can minimize the ripple impact of that revisiting; and an admissible heuristic still has the property that by the first time you reach the goal in the priority queue, the heuristic no longer overestimates, so you have hopefully reached the goal in fewer nodes than what Dijkstra would have needed.  On the other hand, if you want to know the set of multiple points that can be reached in the same distance, then Dijkstra is ideal (it doesn't care how many points are on the frontier of equal distance), but A\* has no real heuristic that you can apply for more than one goal.
>
> For a lot of 2D grid path searches (tend to be common in AoC), a common heuristic is the Manhattan distance to the goal (it is a consistent metric, in that it never overestimates). But that is not a good heuristic for this puzzle.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tiigof/2019_day_20_in_review_donut_maze/omvs3cy/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_omvs3cy)</sub>
>
> > **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · May 20, 2026, 22:59 UTC
> >
> > A deque is more than you need for BFS.  You're only using it as a queue.  Which is a simpler structure that's easier to implement.  And you only want that because it does LIFO which guarantees that a ply is completed before the next one.  Which means if you have a good idea of the maximum ply size, then you can consider double buffering things.  Which can be a plus for some situations and limited environments.
> >
> > Although, both dc and Intcode (limited environments) can easily do a queue, in a similar way... both have access to open-ended arrays on the top end (dc though register arrays, and Intcode using the base register after the code segment).  With that you can do the queue as a sliding window travelling towards positive infinity (both actions increasing one of the pointers).  A deque is trickier because there's a bottom limit to worry about.  Of course, this sort of open-ended array is also really good for implementing a heap (for a priority queue).  I have done that in dc before.
> >
> > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tiigof/2019_day_20_in_review_donut_maze/omyd91q/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_omyd91q)</sub>

---

**[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · May 20, 2026, 12:48 UTC

I really liked the concept of this day's puzzle, it's super inventive. Bit of a pig to add debug visualisation though!

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tiigof/2019_day_20_in_review_donut_maze/omut9jw/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_omut9jw)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · May 20, 2026, 15:10 UTC

Much faster than day 18. My C solution was solved on the day of release (while I was still banging my head on the day 18 solution), and completes in just 30 ms despite reaching a recursion call depth of 19278 and 572k spots checked - it looks like I did a flat-out recursive brute-force DFS bounded solely by the number of portals (more than that, and the pigeonhole principle says you must have used a portal more than once, at which point you have at least one loop which is therefore not the shortest path), because I don't see any queue structure for BFS.

Of course, porting a DFS to m4 showed how brain-dead it is for this problem: there, my initial timing was 500ms for part one and 2 minutes for part two, because of the orders of magnitude involved in scanning that many points in an interpreted language. But a couple days later, I refactored it to use a DFS pre-processing pass to learn distances between portals without depth involved, followed by an A\* with a heuristic of depth\*width, and it completes in just 662 nodes processed, for a runtime of 300ms. With that speed, I have not (yet) had reason to revisit it in relation to the slower days, even though looking at it just now I see some obvious inefficiencies in my parsing to where I could probably still reduce the runtime below 200ms.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tiigof/2019_day_20_in_review_donut_maze/omvmiqx/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_omvmiqx)</sub>

---

**[u/Boojum](https://www.reddit.com/user/Boojum/)** · May 20, 2026, 20:42 UTC

FWIW, for Part 2 I took the lazy-dev approach and just extended my Part 1 solution to handle switching levels as part of the jumps.

On my input, that explores 504478 grid cells, with a maximum queue size of 205, and a maximum depth of 121 layers.  Definitely slower than Djikstra or A*, but it was the easy win and still pretty fast for Python at about 0.55 s on my machine.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tiigof/2019_day_20_in_review_donut_maze/omxo1mq/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_omxo1mq)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · May 22, 2026, 21:25 UTC

[u/Boojum](https://www.reddit.com/user/Boojum/) My Perl was somewhat similar, it needed 14 ms. The part2 code uses a memoizing spanning\_tree() function to grab all paths from a given node.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tiigof/2019_day_20_in_review_donut_maze/onbk29p/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_onbk29p)</sub>

---

**[u/Ghost-Engineer69](https://www.reddit.com/user/Ghost-Engineer69/)** · Oct 17, 2026, 21:42 UTC

I have a bit of a unique solution. I do not believe I am the first to this, but it was wholly independently found. My solution uses \*\*NO\*\* BFS, no A\*, no Dijkrstra. Actually it uses a very slow Human brain computer (still late beta stage), running English programming language (version US.26), with a Pen+GEAR Composition book memory (at the 100 2 sided page level) and a #2 pencil bus, but with just this dev environment, it was used to fully solve both parts 1 and part 2.  And this computer / language system is not a hyperbole, it IS the model that I used to solve Part 1, where I 'saw' the real structure, and then moved on to produce the solution for part 2 and fully solve it and get my 2nd star on the first submission.   One other party who has obviously had a very similar journey I have done to complete this was Topaz  ( [https://www.reddit.com/r/adventofcode/comments/zl2q3q/20\_day\_i\_wish\_topaz\_would\_share\_some\_of\_the/](https://www.reddit.com/r/adventofcode/comments/zl2q3q/20_day_i_wish_topaz_would_share_some_of_the/) )   and from reading the Topaz reply, I also feel pretty strongly on these 2 points he makes and why he does not fully explain his model:   "The first is that the puzzles are intended to put you in an interesting situation and let you find a way to solve it. ... The second is that my input generators and solvers look nothing like the solution an AoC user would write. That's not just because they're in Perl - it's because my code is full of validation logic to try to ensure that every input meets a carefully-chosen set of criteria. My solutions often go way out of their way to verify that various properties are true, even if most people would never run into a situation where that property matters."     I will relax quite a bit on his 'first part'. I think seeing and understanding is KEY. But on part 2, this one is VERY real.  I have all sorts of constraints which are part of my solution, and code used explicitly to assure that these constraints HOLD true. I am 'using' what the maze generator PRODUCES in my solution.  My solution is NOT general purpose AT ALL.  It is very specialized, BUT is targeting what is produced by the generator, NOT the universe of all mazes that 'could' be built.    Ok, I guess one interesting thing I can show, without giving away the entire show (just yet), is the actual final code I have for the solver (yes, I have 'broken down' and written this in normal computing language now, lol).   Here IS the actual solver (in C/C++)     I will not (at this time) go into exactly 'what' this is doing. Just note, this is the ENTIRE solver. No search, just pure 'solve'    I will continue to add on to this thread, and will slowly fill in all the 'holes' that are sure to be asked about in this 'solver' function :)

    size_t produceAnswer(const realData &dat) {
      size_t answer = 0;
      size_t eShared = std::min((int)dat.nAA, (int)dat.nZZ);
      size_t nExtra = std::abs((int)dat.nAA - (int)dat.nZZ);
    
      answer += dat.Ai;
      answer += dat.x1;
      answer += eShared*(dat.xla+dat.xlz);
      if (dat.bz1)
        answer -= dat.xlz;
      else
        answer -= dat.xla;
      answer += nExtra*dat.xl;
      answer += dat.xe;
      answer += dat.nZZ*dat.ZZ.dist;
      answer += dat.nAA*dat.AA.dist;
      answer += dat.ez;
      return answer;
    }

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tiigof/2019_day_20_in_review_donut_maze/phdt85p/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_phdt85p)</sub>

> **[u/Ghost-Engineer69](https://www.reddit.com/user/Ghost-Engineer69/)** · Oct 17, 2026, 22:09 UTC · edited Oct 17, 2026, 23:39 UTC
>
> Ok, to start off, I will first 'target' a easy known to be in constraint (valid) puzzle. Everyone gets this puzzle AND there is a published WITH a proven correct pathway.  This is the last sample puzzle called "Here is a more interesting example:"   This puzzle is 'critical' because it is the first 'usable' that has 'all' of the constraints seen in the actual problem files given to each user.  The other 2 'samples' are perfectly valid, but they do NOT contain the constraints needed to make my solution path work, and the prep stages of my solver would reject them as "I can not handle this because ..." result.   But the "here is a more interesting example" fits all requirements I need, ALONG  with it also contains a VERY nice step by step proven solution that will validate this model.    Ok, step 0 in a puzzle like this,  (for me) is to reduce the grid. I do this to 'see' what is important. This is a dead end reduction/collapse step. I strongly recommend people figure this one out and use it whenever approaching a 'maze' looking problem.   Note, dead end reduction finds all dead ends, which are a cell with 3 walls and only 1 open cell leading away from it. Once all of these dead ends are known, we start on any of these points, 'fill it in' and continue to fill in this hallway UNTIL we are no longer at a dead end (we collapse the dead end). Once the first is done, we do the next, until we have done all of them.    Here is the results.  And the code I use to do this:    If you look this IS exactly the grid shown on the AoC site, but it now only shows the 'important' parts.  This helps my simple 'Human brain computer' to work on the problem, lol.
>
>                  Z L X W       C                 
>                  Z P Q B       K                 
>       ###########.#.#.#.#######.###############  
>       #####.......#.#.......###.###############  
>       #####.#####.#.#######.###.###############  
>       #####.#####...#######.#...###############  
>       #####.###############.#.#################  
>       #####.......#######...#.......###########  
>       ###########.#######.#.#######.###########  
>       #######    F       R I       Z    #######  
>       #######    D       E C       H    #######  
>       #######                           #######  
>       #######                           #######  
>       #####..OA                       WB..###..ZH
>       #####.#                           #.###.#  
>     CJ......#                           #.....#  
>       #######                           #######  
>       #####..CK                         #......IC
>       #####.#                           #.#####  
>       ###...#                           #.#####  
>       ###.###                           #.#####  
>     XF....###                         RF..#####  
>       #######                           #######  
>       ###....CJ                       NM..#####  
>       ###.###                           #.#####  
>     RE....###                           #......RF
>       ###.###        X   X       L      #######  
>       #######        F   Q       P      #######  
>       ###############.###.#######.#############  
>       ###########.....###.#######.#############  
>       ###########.#######.#######.#############  
>       #########.......###.#######.#############  
>       #########.#####.###.#######.#############  
>       #########.....#.#...#.......#############  
>       #############.#.#.###.###################  
>                    A O F   N                     
>                    A A D   M                     
>     
>     Code to do this:   
>     vector<string> FillDeadEnds(const vector<string> &original_grid) {
>       // this algo 'reduces' the maze. It will clip off and fill in any worthless dead end regions. What is left is the
>       // REAL maze, the corridors.  This vastly simplifies the walking of the passageways, and computing  distances.
>       vector <uint16_t> DeadEnds;
>     
>       vector<string>grid = original_grid;// we build grid, 'reduced form' and return it.
>       vector<string_view>sv;
>       sv.reserve(grid.size());
>       for (const auto &s : grid) sv.emplace_back(s);
>       vector<std::span<char>>sp;
>       sp.reserve(grid.size());
>       for (auto &s : grid) sp.emplace_back(s);
>     
>       // use the const sv to 'find' the dead ends (we are not removing them 'yet', just finding all of them).
>       for (uint8_t r = 3; r < grid.size()-3; ++r) {
>         for (uint8_t c = 3; c < grid[0].size()-3; ++c) {
>           if (sv[r][c] == '.') {
>             int cnt = !!(sv[r-1][c] == '#') + !!(sv[r+1][c] == '#') + !!(sv[r][c-1] == '#') + !!(sv[r][c+1] == '#');
>             if (cnt == 3) {
>               uint16_t loc = (r<<7)|c;
>               DeadEnds.push_back(loc);
>             }
>           }
>         }
>       }
>       // ok, we have all of the dead ends. NOW fill them in.  here, order does not matter.
>       // When completed, the dead end regions will be fully filled in.
>       for (auto loc : DeadEnds) {
>         uint8_t r = static_cast<uint8_t>(loc>>7), c = static_cast<uint8_t>(loc&0x7F);
>         int cnt = !!(sv[r-1][c] == '#') + !!(sv[r+1][c] == '#') + !!(sv[r][c-1] == '#') + !!(sv[r][c+1] == '#');
>         while (cnt == 3) {
>           sp[r][c] = '#';// this point MUTATES our copy of the original grid string, removing this dead end!
>           // find where that ONLY output cell was at.
>           if (sv[r-1][c] == '.') --r;
>           else if (sv[r+1][c] == '.') ++r;
>           else if (sv[r][c-1] == '.') --c;
>           else if (sv[r][c+1] == '.') ++c;
>           else break;  // note we should NEVER get here!
>           // now see if we are STILL at a dead end. If so, continue to remove cells.
>           cnt = !!(sv[r-1][c] == '#') + !!(sv[r+1][c] == '#') + !!(sv[r][c-1] == '#') + !!(sv[r][c+1] == '#');
>         }
>       }
>       return grid;
>     }
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tiigof/2019_day_20_in_review_donut_maze/phdyfd6/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_phdyfd6)</sub>
>
> > **[u/Ghost-Engineer69](https://www.reddit.com/user/Ghost-Engineer69/)** · Oct 17, 2026, 23:11 UTC · edited Oct 18, 2026, 03:50 UTC
> >
> > Ok, now a couple of 'observations' and some VERY important constraint items that are required to make this all work.   First off, 'all' hallways have an outside door and an inside door, this is 'except' for 3 very special hallways.  These hallways are the 2 that contain either the AA or the ZZ and 1 REALLY special hallway, which contains 2 doors on the outside and 2 doors on the inside. I call this special one the '4-way' corridor.   Now the AA and the ZZ are special also. They contain 3 output portals. 2 are outside, and 1 inside.  One of the outside portals is the AA (or ZZ) and the other is some other portal.   So our first 'constraint' that must be satisfied is THAT the real structure MUST match this model.  In the 'sample' maze, the 2 3ways are    AA and backdoor OA, and then the normal door XF.     Then for ZZ we have a 'backdoor' LP and a forward door FD. The door letters do not matter and they will NOT be the same between any 2 users data, EXCEPT for the AA and ZZ.      Then finally, on the sample, our 4way corridor is XQ and WB on the outside, and RE and IC on the inside.    Look at the reduced grid I have provided.  Look at the 'original' grid on the site.  The pathways shown ARE what will/must be walked on any shortest path solution.     Ok, now the 'minimal' basics have been listed.  Time to see the 'real' structure at a bit higher level.      This is pretty easy.   We first simply start to walk, AND we keep track of our 4-way doors. Here, I will add stars for the 4-way, as I cross it.   First off, I simply choose a door at random (well not random, I am going to pick 'AA' :)    So I start at AA.    I will do a walk from inside to outside.     So it is AA->XF->CK->ZH->WB\*   guess what, we arrived at the 4-way.   Lets now take a bit of a different route.  Lets start at AA again, but this time, sneak out the back door.  So it is AA->OA->CJ->RE\*   Look at that, we ended up again at the 4way.   So for another 'fun' route I want to check something out.  I will walk forward again from AA.  Now I go AA->XF->CK->ZH->WB\*->RE\*->CJ->OA->XF.....   now I 'could' have gone right back to AA when I hit OA, but I chose to continue walking 'forward'.  SO what we have 'discovered' is that we have a loop for AA. This loop has a 'distance' and (once we know part 2) this loop has a 'recurse' count. Once we 'leave' the 4 way using door RE we are FORCED into taking this many steps and our recurse count goes up by 7.  This 'distance count' is 71 (always) and the recurse count is +7.   Now if we exit the 4 way out of the WB door, we also have a distance count of 71 but we have a recurse count of -7.  This is forward or backward walking.  We can do the same thing with the other 2 doors (XQ and IC).  Here we find that we have a ZZ 'loop' that is 68 steps in distance, and +6 or -6 recurse depending upon which of those 2 doors are exited out of.   And guess what, we have now completed several items needed in our 'realData' structure.  This data is the ZZ.dist value and the AA.dist value.  We also have plenty of 'other' data produced, but that data is still only 'local' data used in parsing. It is very important, but ONLY used to create our realData data.  But we now also have 1 more constraint.  This constraint is that our AA loop recurse count and the ZZ loop recurse count MUST be co-prime. Here, one is 7, the other is 6. These are fully co-prime.  We will USE this in just a bit, but just keep in mind, they share no factors that will destroy our modular algebra that will be happening very soon.  I will end this post here, and produce a follow up post, that solves part 1 (and it was in this part 1 solution where  I 'saw' all of these solution insights), and it will provide a lot more of the variables used in the 'realData' structure.  But for now, it is time to cook dinner and crack a beer or 2 ;)
> >
> > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tiigof/2019_day_20_in_review_donut_maze/phe9zpw/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_phe9zpw)</sub>
> >
> > > **[u/Ghost-Engineer69](https://www.reddit.com/user/Ghost-Engineer69/)** · Oct 18, 2026, 01:23 UTC · edited Oct 18, 2026, 04:11 UTC
> > >
> > > Ok, nice bowl of soup, a grill cheese sandwich and at the end of beer-30.  Time to step back in time just a moment, and 'finish' part 1 (solve it) obtain a bit of distance lengths and recurse counts we 'missed' and then talk about the very last set of data needed. Once we have all of this, our lovely 'friend' the maze has done all of it's work.  At that point, we have ridden it hard, but instead of keeping it around to put up wet, we will simply give it a bit of cab fare, send it away and never think about it again.  For me, I will simply tear that sheet out from my 'memory'  crumple it up and chuck it into the waste bin. Others may use delete,  free(), .clear() or "maze > /dev/null"  Whatever works, we will not need that maze again.    Ok, now for getting that last data. Remember when we walked from AA forward to through AA->XF->CK->ZH->WB\*  We 'need' this information.  We need to know that this requires +4 recurse level and 54 distance steps.  We also need to know that AA->OA->CJ->RE\*  takes 35 steps.  We could also care about AA to RE requiring -3 recurse steps, but this is just extra 'noise' the solution model does not need.  We 'note' that 35+54 does NOT equal 71.  We scratch our head for just a second, but then remember that AA is 'not' part of the AA 'loop'  :)  But in Part 1 (which is actually a MORE general problem than part 2), we DO have to go from AA to ZZ so here these to 'half' legs are very important.   So we also now HAVE gotten another value in our 'realData' set of numbers.  This value is the Ai value.  Ai is the distance from AA in 'forward' direction to the outside AA door of the 4way (in this case to the WB door.  So we place 54 into the Ai realData element (trust me, realData will fill out pretty quickly very soon).  We now perform the same work but starting at ZZ.   Here we walk forward,  ZZ->FD->XQ\*  and here we 'arrive' at the 4 way door. This gives us recurse of 2 and distance of 28.  now we also have 'another' data element to add to realData.  We place 28 into ez  'ez' is the exit distance to ZZ but we will talk about that in a bit. For now, just know this 'is' where the ez value comes from.   We now walk out the 'back door' for ZZ.  Here, ZZ->LP->NM->RF->IC\*  here this is distance of 42. we will now focus on 'part1' answer, and see that what we really need to deal with is the door to door crossings in the 4-way block.  So for AA to ZZ we need 1/2 of the AA loop (either side) 1/2 of the ZZ loop (either side) and a crossing way in the 4 way to get between those 2 items. This is really all there is to the Part1 search. so it is really just best distance out of 4 choices. Here those choices are 54+28+distance(WB->XQ) or 54+42+distance(WB->IC) or 35+28+distance(RE->XQ) or 35+42+distance(RE->IC).   We find these 4 distances and they are WB->XQ=4 WB->IC=10 RE->XQ=14 and RE->IC=4   So we complete our math and find values  of 86, 106, 77 and 81.  And now we can pick the shortest route from AA to ZZ with no recursion constraints (since part 1 has  no idea what they are) and that answer is 77 steps.    And here for part 1, the shortest route is AA->AO->CJ->RE\*->XQ\*->FD->ZZ and when if you walk that by hand, OR by using a BFS, you will end up with 77 steps ;)  you will find no shorter path, since there is no shorter path.   Ok I 'promised' we would discard the maze. And for the people who actually have read along all the way to here, I really APPLAUD you (and also wonder a bit, lol).   SO lets finish up harvesting our data from the maze and then toss it into the waste-bin of history.   What we need to do now is to fully harvest all of the distances in the 4way hallway.  We will not need all of these distances, but lets get them all now and then when we complete our math work, we will have the 'right' values.   There are 16 values but 4 are degenerate. these degenerate at WB->WB, IC->IC, etc. Here the distance is 0. All (almost all) of these are ignored. Even though a step of 0 is legal  (using the documentation:  "When on an open tile next to one of these labels, a single step can take you to the other tile with the same label.")   BUT normally, this is NEVER part of a minimal length walk.  Going from WB outside to WB inside and back to WB outside gains NOTHING, our recurse is exactly the same, but we have taken 2 steps.  So we do NOT include these in our model.  There is one case where this 'is' important. We do account for it, but have NEVER seen a maze yet where this is used. It will be talked about much later. So needless to say, there are 16 distances, but we want to know about 12 of them and remember them, and then we can 'say goodbye' to the maze forever.  Here is the distances:  (done by hand, so hopefully I have not made any stupid errors).
> > >
> > > WB->XQ=4   WB->IC=10  WB->RE=12
> > >
> > > XQ->WB=4  XQ->IC=12 XQ->RE=14
> > >
> > > RE->XQ=14  RE->WB=12 RE->IC=4
> > >
> > > IC->XQ=12 IC->WB=10 IC->RE=4
> > >
> > > Whew.  We are now (almost) ready to drop our maze. The one thing we still need is this.  the 'outer' 2 doors are XQ<->WB doors.  The 2 'inner' doors are RE<->IC.    the doors on the AA loop is WB<->RE  and the 2 doors on the ZZ loop are IC<->XQ.   We are now 'completed' with our maze.  We toss it some cab fare and wish it well, and will not think about it again.     We now have 1 additional constraint to validate. This constraint is not required to 'solve', but it IS required to solve as easily as our direct solver path does. This constraint is this:   the 2 outside doors and 2 inside doors distance MUST be shorter than the path lengths 'in' the AA and ZZ loops.  Simply put, this 4way region must be 'taller' than it is wide across the 'backdoors'.  here both of our backdoors are distance = 4  and our loop distance lanes are 12 and 12 each.  So constraint holds  4 < 12 both ways.    Ok, I am glad you have read this far.  The spacial data is now 'complete' It is time to jump to the next post and start into the real 'math' of the problem. I bet many have already 'guessed' to a point where we are headed.   It really IS pretty simple once seen.  And keep in mind, this was 100% solved, using NO binary computer (except to compute the original 'core' pathway distances since I would have made mistakes on that busy work ;)    But the real math starts next, to complete part2 and 'make' our simple 17 line solver work its magic.
> > >
> > > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tiigof/2019_day_20_in_review_donut_maze/phexar2/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_phexar2)</sub>
> > >
> > > > **[u/Ghost-Engineer69](https://www.reddit.com/user/Ghost-Engineer69/)** · Oct 19, 2026, 15:54 UTC
> > > >
> > > > Ok, now all of the mundane measurements on the 'maze' have been completed.  We already at thinking about the solution to this problem with this question/answer in mind:    "Solution to a maze?  What maze?"   It is gone, remember ;)  I plays no part in a search for the answer.  The maze was simply "a very complex and very obfuscated assignment operator."  It has simply initialized some raw numbers,  nothing more, nothing less (well and it has been proven to be in a very specific 'form' out of the universe of generic mazes).   Ok, now moving on to the 'solution'.   We will not be using any 'search' algorithm. We will fall back and use some very simple algebra to solve this.    The 'important' data we have right now will focus ONLY on the recursion part of the puzzle.  The important recursion is that AA and ZZ are ONLY present when recursion is 0.  One other very important part (and big constraint) is that recursion can never be negative.  This never negative is important but in reality, plays only 2 part in our dance. That part it plays is that it ONLY adds the AA and ZZ doors at recurse level 0.   the 2nd part is that on our very first step, we have ONLY 1 option to make.  I did this with the 'buggy beta version b0.93 of the Human brain computer'  It is not very good with multiple decision points, so every one we can remove is a 'good thing' to do ;)  So we see that when we start out, our only choice is to take that pathway we have already 'marked' with distance and recursion which is Ai.  For our problem, Ai is 54 long, it takes us from AA to what was our WB entrance door (of the maze if we still had that old thing laying around).  AND it takes us to recursion level +4.  Note, we are not at recursion level +0 so by documentation, both doors AA and ZZ have  now been turned into walls and are 'gone' from what was our grid.   We now step way forward 'skipping' what we want to find. We jump to the 'solution'.  We know that our pathway to exit was from the exit door in our 4way back TO the ZZ.  We dig through our notes (or look in are realData object). We find this is 28 steps, but more importantly, we find this is -2 recursion level.  So the REAL target of our search is not how to get to the ZZ door at 0 steps, but HOW to get to this 4 way corridor when recursion is at +2.  Once we get here at +2, the rest is simply eating our cake an walking the exit pathway. When we get there, ZZ will be open, we already know this.  We also know that  each time we step forward on out AA 'loop' out recursion level goes +7, when we go reverse in our AA loop, recursion does down by a level of -7, and if we do this using the ZZ loop, the change is +6 and -6.    We now start out 'reaching' the 4way (we are 'forced" into doing this by the never negative constraint) with a recurse of +4.  We are 'forced' into getting to the 4way with recurse level of +2 to be ABLE to exit. So our task, is to change +4 into +2.  It is that 'simple'  ;)   Ok, now to do this.    We actually need to change our recursion by -2.  We have 4 choices to do this, but do not know how much of any one do use.  So we write down what we know.   We have   7\*AAFwd - 7\*AABwk + 6\*ZZFwd -6\*ZZBkw = -2.   Now that is too much writing for me to remember, so I simply write this as  7W-7X+6Y-6Z=-2  IF we can solve this silly expression, we can find a way to reach our 4way junction at just the right time.  We happen to be pretty 'smart' about this, and we see that we can do this in an infinite number of ways.  Since this 'solution' has gotten way to long already, I am going to cheat just a bit, and tell everyone that what we really have is a linear Diophantine equation.  this can very easily be computed (and this computation is left as an exercise for the reader, lol) but the is the pathway through our Diophantine 'walk'   7W-7X+6Y-6Z=-2 -> (0, 2+7k, 2+6k, 0) == -2 and our 'loop' counts we want are when k=0 which are    2 AA 'negative' direction and 2 ZZ positive direction.  And we can validate that 2\*(-7)+2\*(6) == -2.   We 'started' at recurse of +4, after our loops, we arrive at our 4way when the recurse level is down to 2 (our 4-2 goal) and now we can simply 'exit' to the ZZ door and magically arrive just at the correct moment.  And guess what, no BFS, no Dijkstra, no A\*, no traveling salesman, no nothing.  Our search was done in 0uOP's of time.  Try to optimize a search to beat that ;)  I must also come clean, and state that (0,2+7k,2+6k,0) is not the only solution 'family'. It is the canonical one. no others can give a 'shorter route'. But we can easily use our minimal of 2\*(-7)+2\*6, and change this to 1\*7+3\*(-7)+5\*6+3\*(-6)  (which is (1,3,5,3)).   (0,2,2,0)==-2 and (1,3,5,3)==-2 BOTH get is to -2 and both have 'k=0' coefficents. BUT one has 4 loops of distance, the other has 12 loops of distance.  ONLY the first is minimal even though the other (and the infinite many other modular solutions) are also non-minimal.  As many may have seen, we have NOT completed our realData structure yet.  We can not 'finish' our solution and use our wonderful O(1) solver quite yet. We are missing one critical part.  We do not know how to best cross that 4way between our 'loops'.  THIS is the final key to solve, and I will solve this in the next post, show the fully commented realData structure with all items filled in, and now we see that the produceAnswer() is a wonderful O(1) timed solution for the maze.   What we have done is found that 'At times, the cost of the solution is trivial. The cost of determining the 'right' to use that solution is what costs'   This is one of those times.   For this AoC puzzle, many of these DFS/Dijkstra solutions work and work pretty well.   Just try to scale that up to full 2 letter doorway scale (673 passageways), now try to search ;)  My model still takes a 1 pass over the maze (while we keep it around) to get the hallway distances, and the EXACT SAME 14 step 'solution'.  Or if this was 50 billion doors, it still would use the same 14 step 'solution'  Neat, hmmmm :)  Plug 50 billion locations into your favorite route finding algo and toss in the 'recursion' twist, I dare you.
> > > >
> > > > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tiigof/2019_day_20_in_review_donut_maze/phptpy2/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_phptpy2)</sub>
