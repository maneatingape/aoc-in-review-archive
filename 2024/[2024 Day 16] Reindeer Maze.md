# \[2025 Day 16\] In Review (Reindeer Maze)

`Other`

Next place to look for the Chief is at the Reindeer Olympics, which are on again this year.  So while the Historians do the work, we take the opportunity to watch the Reindeer Maze event.  The goal of this race isn't just to get to the end quickly, but to do it with few turns, as those cost 1000 per 90 degrees.

The input is 141x141 bounded maze (and so it comes with a sentinel ring already).  The start is in the lower right, and the end is in the upper left (on both input and test, so you can just calculate those positions if you'd rather not parse for them). As usual, it appears to be a classic random recursion generated maze, where you start with a grid and a starting cell:

    #########  
    #.#.#.#.#    
    #########  
    #.#.#.#.#
    #########
    #S#.#.#.#
    #########

And randomly choose an unvisited neighbour cell.  Knock out the wall and recurse into it.  If there's no unvisited cells, just return (ie back up until you find a place you can branch).  There are a number of things you can do with this, like not using uniform chance for your options (eg track direction and dive more or less weight to forward and you can control twistiness of the passages). By poking out some additional walls (which is what we have here), the maze gains loops (needed for part 2) and becomes such that there can be islands that are unreachable with a left-/right-hand rule.

I bring this up, because this is one of the few of these that I actually used the fact that this also means that you can treat all moves as effectively 2-steps (first step checks for a wall, second is the full move into the next cell), and so you can use that to skip around the maze a bit faster.  Normally I'm happy to be more flexible about the map and not assume that alignment.  But I didn't do much else other than basic Dijkstra from `S` to `E`, so I felt like I should do a bit more.  

By the BFS nature of Dijkstra, the first time you arrive as `E` you get part 1, and then you just need to run the priority queue while it stays at that value (to find the others that reached the end at the same time).  For my input, that's 571 more items, of which 192 are shortest paths (so lots of 2s in the factorization, which would probably be from branching/merging pairs around islands).  By tracking the path as I go and collecting them into a hash/set when I get to `E`, I get a list of all unique visited locations for part 2.  It's a very simple approach, but given the nature of the problem, there's probably better that can be done to avoid tracing every combination of the branching/merging options (looking at the end hash, I see that much of the part 2 answer is traced all 192 times, and the lowest I see is a short bit that's done 48 times).  Maybe a DFS search with memoization.

The other little optimization I did was from Clumsy Crucible, which was to make turn-and-move a move (but this time we also need to add going straight if available, because we're not in the position of being forced to turn).  This makes sense, because there's no point in turning if there isn't a path off that side (in which case we might as well move into it).  There's no need to ever make a U-turn, because the only time you'd ever want to do that is the starting position (when you wouldn't be turning around to backtrack).  And given the position of `S` in the lower left, that's not something you'd ever want from an East facing start.

So, this isn't really too intense a search, you can get away with a weak implementation and still get the answer in a reasonable amount of time.

⇧ **4** ⇩ (100% upvoted) · 💬 **13** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1x77eja/2025_day_16_in_review_reindeer_maze/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1x77eja>

---

**💬 Comments** (13 archived) · Sort by: **Top**

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Oct 16, 2026, 11:19 UTC

Rather than tracking paths, I ran two Dijkstra-style BFS flood fills. One from S to E to learn what minimum value I was aiming for, with all cells recording their minimum distance from S. Then one starting from E in all directions, and every cell I visited where the sum of distance to S plus distance to E was the part 1 total belongs to the part 2 set. I got sub-second runtime in m4 when I swapped from a generic minheap to instead use a series of buckets for my priority queue, since the frontier of reachable distances is nicely clumped.

But your idea of exploiting the 2-step nature of the grid (all branch points are an even number of steps away from either end) to cut the number of cells searched sounds interesting as a way to likely further speed up my solution.

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1x77eja/2025_day_16_in_review_reindeer_maze/ph35gmg/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ph35gmg)</sub>

> **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Oct 16, 2026, 12:17 UTC
>
> That's a neat approach, I think I might steal it!
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1x77eja/2025_day_16_in_review_reindeer_maze/ph3f22z/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ph3f22z)</sub>

> **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Oct 16, 2026, 20:22 UTC
>
> Your part2 solution is the one I came up with while climbing today, see my other post!
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1x77eja/2025_day_16_in_review_reindeer_maze/ph6h3ul/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ph6h3ul)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Oct 16, 2026, 08:35 UTC

I did not really bother with Dijkstra at all, just a priority queue that was effectively BFS, recording the cost to reach each cell it sees.

For part2 I do it in reverse, trying to start at all 4 cells around the E and search backwards, using the part1 recording to prune the search tree everywhere I can.

This already ran in 700+ us on the Surface so it is at least in the Ape ballpark. Looking at the code now I can see ways to improve it but I'm actually quite happy. I can see that I wrote 4 or 5 different Perl versions, so I must have tried to optimize my algorithm there before turning to Rust. :-)

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1x77eja/2025_day_16_in_review_reindeer_maze/ph2juei/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ph2juei)</sub>

> **[u/maneatingape](https://www.reddit.com/user/maneatingape/)** · Oct 16, 2026, 09:28 UTC · edited Oct 16, 2026, 11:28 UTC
>
> If you're using a single heap as the priority queue, this can be split into 2 `VecDeque`s, since the cost of turning is so much higher.
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1x77eja/2025_day_16_in_review_reindeer_maze/ph2q91w/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ph2q91w)</sub>
>
> > **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Oct 16, 2026, 09:51 UTC · edited Oct 16, 2026, 10:01 UTC
> >
> > Thanks, I had forgotten about that wrinkle,  even though I noticed that the Perl tried to move as far as it could in straight directions,  before testing the alternatives. It also, sort of, explains why I did the reverse starting from all 4 surrounding cells: An alternative path did not have to enter E in the same direction as the first one found.
> >
> > EDIT: Re-reading the puzzle text I see that with turns costing 1000 times as much as a regular move, this was basically a minimize turns problem. The PQ handled this automatically since all non-turn moves would always come before any turning. I can see how two Vec (or even Dequeue?) would give the same result. The real cost here is to efficiently mark only cells that are part of a minimum cost solution.
> >
> > Pondering this now, I feel that a recursive part2 could do both: Every time a recursive side path rejoins a cell seen in part1, return true or false:
> >
> > If it has the same cost as part1, return true. On every true return value, mark the current cell as a part2 solution, otherwise ignore.
> >
> > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1x77eja/2025_day_16_in_review_reindeer_maze/ph2t3o5/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ph2t3o5)</sub>

> **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Oct 16, 2026, 10:12 UTC
>
> A priority queue that's effectively BFS... that's Dijkstra.  That's what I did... and I did pass on the visit pruning, as t actually slows things down a bit for this maze.  Just going with:
>
>     next QUEUE  if (exists $visit{$pos,$face});
>
> ... was enough.  It turns out that the search never had a point when that value would be greater than the moves (and thus require superseding it), it's always `<=`, and so would always prune, so this does the exact same thing.
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1x77eja/2025_day_16_in_review_reindeer_maze/ph2vuft/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ph2vuft)</sub>

---

**[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Oct 16, 2026, 10:56 UTC

This is going to be a really interesting one to optimise for memory; the major wrinkle is the need to have all of the locations for the best paths, rather than just the total count of best paths. I *suspect* what I'll need to do is DFS with a pre-populated known best-path length gathered from a Dijkstra pass.

I do like [u/musifter](https://www.reddit.com/user/musifter/)'s observation about the maze construction. Being able to go from junction to junction instead of step by step will really help cut down on the search space.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1x77eja/2025_day_16_in_review_reindeer_maze/ph31xd4/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ph31xd4)</sub>

> **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Oct 16, 2026, 13:25 UTC
>
> 4900 grid points once you compress based on maze construction, with 2 bytes per grid point to store minimum distance to either S or E, plus the memory spent on the search queue. Seems like you should be able to fit this well under 64k memory.
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1x77eja/2025_day_16_in_review_reindeer_maze/ph3sh22/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ph3sh22)</sub>
>
> > **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Oct 16, 2026, 13:52 UTC
> >
> > That's exactly why I'm going to steal your method :)
> >
> > I presume you actually store up to 4 distances per grid point, since direction is important.
> >
> > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1x77eja/2025_day_16_in_review_reindeer_maze/ph3ydzz/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ph3ydzz)</sub>
> >
> > > **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Oct 16, 2026, 15:42 UTC
> > >
> > > Yes, my grid has 4 nodes per coordinate to account for incoming direction. So I guess that is 4900\*4 nodes \*2 distances \*2 bytes/distance which is more than 64k but less than 128k. You might not need 2 distances per node, if you can track which nodes have been visited by the second pass to avoid revisits while using the buckets for Dijkstra searching to imply distance from E instead, cutting memory pressure in half.
> > >
> > > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1x77eja/2025_day_16_in_review_reindeer_maze/ph4nnir/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ph4nnir)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Oct 16, 2026, 20:19 UTC

This problem kept rolling along in my head while I went (indoor) rock climbing today, at one point I realized that if I started with BFS for part1, then I could immediately start backtracking from E to S to count part2 cells:

This is another BFS, but now we only step to cell/dir combinations which are exactly 1 step or 1 turn below the current cost, and mark them in the seen2 map so that we don't need to visit multiple times. Since part1 have recorded the forward cost to every cell, this should work with zero extra cell visits,  right?

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1x77eja/2025_day_16_in_review_reindeer_maze/ph6gjb5/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ph6gjb5)</sub>

> **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Oct 16, 2026, 20:21 UTC · edited Oct 16, 2026, 20:26 UTC
>
> That sounds very similar to [u/e\_blake](https://www.reddit.com/user/e_blake/)'s scheme, so it seems like it should work!
>
> EDIT: Decreasing the distance away from E each turn and only looking at distances from S that match is equivalent to checking the distance away from E plus distance away from S is the distance from S to E, I believe.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1x77eja/2025_day_16_in_review_reindeer_maze/ph6gz02/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ph6gz02)</sub>
