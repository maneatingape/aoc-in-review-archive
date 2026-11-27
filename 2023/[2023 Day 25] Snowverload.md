# \[2023 Day 25\] In Review (Snowverload)

`Other`

With still no snow, we head back up a line to the center of the island.  There we find a large number of components wired together producing Error 2023.  And so we make our somewhat traditional Christmas call to tech support.  Which goes pretty much the same as every time... we get a little information, but have to hang up as they start to realize who's calling.  Is it because of our contract or because we don't want the questions that will probably come... maybe both.  In this case, it's an overload and we need to disconnect at least half the machines, but only have time to disconnect three wires.

And so we end on a graph problem.  The graph has a minimum edge cut of three we need to find, and get the number of vertices of the two subgraphs.  My input has 1260 lines, describing a graph of 1535 vertices.  Most vertices have a degree of 4... some have more, none have less.

The easy way to do this problem is to use a tool, like Graphviz, where the bridges that make up the edge cut will be easy to spot by eye.  Then you just need to remove those, count, and multiply.  When it comes to graph visualization tools, this is the problem to use one on.

But for actually coding a solution to find the cut, my first thought was to do a Monte Carlo type approach.  The graph is broken into two balls of almost the exact same size with three bridges between them.  If we pick vertices on either size (ones with a suitably large minimal path... around the diameter of the graph) and run many paths between such nodes... since the bridges are rare and must be on those paths, we should potentially be able to ferret them out with some heuristics and testing.  That's a lot of work though, and since it was Christmas, I decided to look up a standard algorithm to code.

And that was [Karger's](https://en.wikipedia.org/wiki/Karger's_algorithm).  Which is a Monte Carlo algorithm.  And comes from the same basic idea, but is much better because it turns things around which makes it simpler.  Where I saw bridges are rare and so are many paths and should look for them there, Karger saw that that means if you pick a random edge you're unlikely to pick a bridge.  And if you contract that edge (merge its vertices), the graph gets smaller until eventually you have two vertices with a number of edges between them (and that's the cut... track the vertices merged into the two ends and you got your answer).  You just need to still a while loop around that, until the edges in the cut are 3.  And my implementation of a graph was simple and not well tuned to the task, so it was a bit slow.  And the first run that got me the answer was also a little unlucky, and took a few minutes (I found the cut with Graphviz while I waited, but didn't have time to solve with that).  It typically takes dozens if not hundreds of attempts.

To improve things I upgraded to the Karger-Stein algorithm.  The problem with the base Karger is that while pulling one edge has a low chance of hitting a bridge, pulling many increases the odds quite a bit.  One thing that could be done to improve that is to do a brute force search once the graph gets small.  Get more mileage out of the work on early cuts.  Karger-Stein goes a bit further than that.  It basically bifurcates the search.  You do a bunch of cuts, and then split that into two subsearches.  So you get an exponential number of subsearches out of earlier work.  And with that, it's quite good at finding a small cut, but we have a single target (and large number of 4s).  So it's not exactly we want, but it does almost always get the solution in couple seconds (often in one of the searches of the first attempt).  In 1000 runs, only 5 were over 100s, and the longest was 190 (these would involve many attempts hitting a bridge early).  And this is still with a graph representation that's very simple, and inefficient for the job.

The simple tweak I made to the algorithm for this specific problem was to change the target for the contraction levels (and also making the base case immediately print and quit on finding a 3-cut).  The `1 + |V|/sqrt(2)` is a proven value to maximize probability of getting the small cut on a general graph.  It thoroughly searches things.  I found that I could get much better performance with a more aggressive `1 + |V|/2` for this problem.  The difference being that it does fewer subsearches in an attempt, and we're planning to run attempts forever until we get the answer.  With general use, you don't know the minimum, you'd just like to run it once and want to get a small cut reliably (but maybe not the minimum).   But here, a more aggressive approach that gives a the higher chance of the first level hitting a bridge (and making all of the subsearches fail) is countered by not doing as many subsearches when that happens and getting to the next attempt sooner (to fix that problem).  The number of levels is log-base-sqrt-2 versus log-base-2, and that's the difference between gambling a million subsearches from a bad start versus 512.  It also gets to the bottom that much quicker to see if there's a 3-cut.

So this is was a really fun problem... I could certainly spend a lot of time working on implementing a better graph structure and trying to tweak the algorithm to optimize it if I wanted to.   This is one of the more intense final day problems, but it does have the easy out with graph visualization tools.  

And so we come the end of another year.  The complexity in this year was a bit of a step up from years past.  It's definitely not the year to recommend to someone just starting to program to do first... some early puzzles (like day 5) are going to discourage them.  On the other hand, for an experienced programmer, not having to wait as long for a meatier problem is a plus.

⇧ **4** ⇩ (100% upvoted) · 💬 **12** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1wpp2bc/2023_day_25_in_review_snowverload/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1wpp2bc>

---

**💬 Comments** (12 archived) · Sort by: **Top**

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Sep 25, 2026, 11:43 UTC

My initial solution was the deterministic Stoer-Wagner algorithm coded in C; it is O(V<sup>3</sup>) as I implemented it, but O(V\*E + V<sup>2</sup> log V) with a sane priority queue (log n lookup instead of full list crawl) - and it took 6 seconds. But my reason for doing it in C instead of m4 was because I wanted a deterministic algorithm (m4 lacks a builtin for random number generation) to make it easier to port to m4. Seeing how slowly that performed, my next attempt used a [megathread idea
](https://www.reddit.com/r/adventofcode/comments/18qbsxs/comment/ketzp94) of iteratively removing the node with the most edges leaving the remaining vertices coupled with recalculation of the set of external edges, until that drops to 3 edges; it is roughly O(V\^(2)*maxfanout), and fast enough that my m4 solution completed in 4.6 seconds.

But my real breakthrough was when I realized I can better exploit the properties of the input. The generic deterministic or Monte Carlo methods assume the mincut size is not yet known and that more than one node can have the same number of edges as the mincut value but without being on the mincut, and so part of their repetition is to prove that a candidate cut is the actual mincut. But we know a priori that there are three edges in the mincut, that every node has 4+ edges, and that Eric is nice enough that the mincut likely divides the graph into two roughly equal parts (rather than one part vastly smaller than the other) for the answers to be in the same neighborhood among the different input files. So, if I do three separate BFS shortest-path searches between the same two nodes suitably far apart, while poisoning the path just found so that future searches avoid those edges, then the fourth BFS attempt from the same start node will no longer have a bridge remaining to the other half, and the total number of nodes found on that last search is thus one side of the graph. And how do I pick 2 nodes suitably far apart? One more BFS up front from any node (in my case, the first node in the file) and pick any of the nodes furthest away to be the pinned start node for the next 4 BFS; and the end node for the second and third poisoning runs can be any of the furthest nodes encountered on the first poisoning run. This is not foolproof (it is possible to design a graph where the mincut cuts into a small and large partition, and where the smallest path between any random node and one of its its furthest neighbors is likely to still be fully on the same side of the bridge), but works for all of Eric's inputs. So, with just 4.5 BFS searches, or O(V+E) effort, my m4 solution now completes in just 140ms.

I don't know if I picked up this idea on my own or from reading the megathread,  but I do note that maneatingape's solution does a very similar thing (but with the second BFS finding a distant node from the pinned start chosen by the first BFS being separate from the three BFS poisoning runs, so 5.5 BFS instead of 4.5 total) and has an earlier commit date. He credits it as a variation of Edmonds-Karp max-flow, but I know I did not research that algorithm before coming up with my implementation.

<sub>⇧ **4** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wpp2bc/2023_day_25_in_review_snowverload/pbyblzo/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pbyblzo)</sub>

> **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Sep 25, 2026, 13:40 UTC
>
> My summary of 2023 - it was a very tough year; towards the end, I had a number of puzzles where I was not completing on the day of release. But, since I enjoy the puzzles, that made it a GOOD year for me - I learned more during this year than on several of the others.  At the time I finally finished day 14 on January 14th to get my 49th and 50th stars, my cumulative m4 runtime for all 25 solutions was 1m53s. Since that time, I revisited a number of solutions with an eye for speed, often rewriting based on ideas from reddit or just merely making my code more streamlined, and my current cumulative runtime for the year is 19.1s, making it one of my fastest years.
>
> <sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wpp2bc/2023_day_25_in_review_snowverload/pbyy837/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pbyy837)</sub>

---

**[u/TheZigerionScammer](https://www.reddit.com/user/TheZigerionScammer/)** · Sep 25, 2026, 09:13 UTC

My solution was basically what you described at first before you went into Kargers algorithm, since I had no idea what that was and wasn't going to try to look up answers before solving it myself if I could help it. I ended up coding a BFS function to find the minimum distance between each and every node, and then picked the 25 pairs with the highest minimum distance between them (assuming that these pairs were on opposite sides of the graph) and found all the common edges among the 25 paths between each pair of nodes. This got me a list of 20 edges remaining which I just created another function to cut three edges and test if the graph was cut in two, which was brute forcible at that point. A lot of trial and error went into finding the right number of paths to filter through, it is not an algorithmically sound solution by any stretch.

Ironically when I browsed through the megathread a lot of people said they used Floyd-Warshall to calculate all the minimum path lengths between each pair of nodes, so I tried that afterwards and, being an O(n<sup>3</sup> ) algorithm it doesn't finish in any reasonable time, but my systematic BFS of every single node does.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wpp2bc/2023_day_25_in_review_snowverload/pbxqwhh/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pbxqwhh)</sub>

> **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Sep 25, 2026, 10:35 UTC
>
> Yeah, I was planning on revisiting my initial idea after, but since Karger's was a smarter angle on the same principles I became happy just playing with it and never revisited path sampling.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wpp2bc/2023_day_25_in_review_snowverload/pby16a8/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pby16a8)</sub>

---

**[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Sep 25, 2026, 09:16 UTC

I was very happy that this was the first year I got my 50th star on the 25th! Didn't manage it in 2024, but Xmas is always a very busy time driving around visiting family so I was relatively lucky that I was at home in the evening and wasn't still stuck on any previous day.

Like, I suspect, a lot of people, my on-the-day solve used graphviz and eyeballing the edges to cut. When I revisited it the other year I also went with a Monte Carlo method like [u/musifter](https://www.reddit.com/user/musifter/), but with a different approach. For each trial I pick two nodes at random and find the shortest path between them. Each edge in the shortest path gets a +1 vote against it. Repeat N times and pick the 3 edges with the most votes.

For my input you get a statistically significant signal after as few as 1,000 trials, so my runtime is only \~230ms. One important detail with this approach is that you need to shuffle the order that you visit neighbours from each node; a completely deterministic shortest path search on a highly connected graph like this will tend to bias towards certain edges just because they're first in the list to check.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wpp2bc/2023_day_25_in_review_snowverload/pbxr9zq/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pbxr9zq)</sub>

> **[u/ednl](https://www.reddit.com/user/ednl/)** · Sep 25, 2026, 09:49 UTC
>
> > the '+1' vote is actually 1/route length in my current code, although I'm not sure I fully remember why I thought that was needed.
>
> Ooo! You could try a normal distribution along the path! Or to keep it simple: a triangle. I think it makes sense to give more points towards the middle.
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wpp2bc/2023_day_25_in_review_snowverload/pbxv4y8/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pbxv4y8)</sub>
>
> > **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Sep 25, 2026, 10:52 UTC
> >
> > I put in a rough triangle weighting (0 -> 1 -> 0) and ran comparing three different voting schemes:
> >
> > |Rank|\+1|\+1/length|Triangle|
> > |:-|:-|:-|:-|
> > |1|227|22.0|188.1|
> > |2|147|14.1|121.7|
> > |3|143|13.9|115.3|
> > |4|73|7.0|57.0|
> > |5|68|6.6|51.8|
> > |6|59|5.9|46.7|
> > |7|58|5.5|44.8|
> > |8|56|5.5|44.0|
> > |9|55|5.4|43.3|
> > |10|54|5.1|41.1|
> >
> > After 1,000 runs they're all within the same sort of ballpark in terms of the 2x jump at the cut-off, so no clear indication that a more sophisticated voting scheme provides any benefit with these numbers. I haven't yet snagged numbers from different trial counts, so I don't know yet if one produces a clear signal earlier than the others.
> >
> > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wpp2bc/2023_day_25_in_review_snowverload/pby3mtd/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pby3mtd)</sub>
> >
> > > **[u/ednl](https://www.reddit.com/user/ednl/)** · Sep 25, 2026, 11:27 UTC
> > >
> > > Awesome. Shame that it wasn't more helpful, there goes my intuition.
> > >
> > > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wpp2bc/2023_day_25_in_review_snowverload/pby8zqz/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pby8zqz)</sub>
> > >
> > > > **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Sep 25, 2026, 12:01 UTC
> > > >
> > > > It was worth trying! If I have time I might see if I can get graphviz to produce a heatmap of the node voting to get a better handle, but what I think is happening is that the edges nearby the min-cut edges naturally end up getting a high proportion of votes. Moving the end points of the path by one or two nodes pushes the triangle peak onto one of those edges, so it's not providing a large difference between the target edges and the neighbouring edges.
> > > >
> > > > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wpp2bc/2023_day_25_in_review_snowverload/pbyer9w/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pbyer9w)</sub>

> **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Sep 25, 2026, 10:33 UTC
>
> Well, route length should weight really short paths weakly (as a path of length 1 is very unlikely to be bridge), and the really long ones should have less weight towards the ends.  So I'd base the weight function on the distance of the edge to the closest end on the path... that covers both, as short paths have all edges near an end.
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wpp2bc/2023_day_25_in_review_snowverload/pby0tzb/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pby0tzb)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Sep 25, 2026, 09:31 UTC

I worked hard on this one, even trying to study literature (which I normally will not do, I should figure everything out by myself), but when I failed to make that work, I tried the obvious idea first:

For each node count how many connections it has, then start with the low-connected nodes (4 connections in my input), for each of these pick another node maximally far away. Do this multiple times then cut the link which was used the most. Repeat a few times and the graph is no longer connected, instead split into two groups of approximately equal size. It was in the evening when everyone had gone to bed that I actually solved it.

Merry Christmas!

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wpp2bc/2023_day_25_in_review_snowverload/pbxt04p/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pbxt04p)</sub>

> **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Sep 25, 2026, 11:25 UTC
>
> PS. This quite simple algorithm ran in less than 0.1 seconds in Perl, most of the time spent on creating spanning trees from each node with low number of connections.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wpp2bc/2023_day_25_in_review_snowverload/pby8o7z/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pby8o7z)</sub>
