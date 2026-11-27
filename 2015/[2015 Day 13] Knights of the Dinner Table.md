# \[2015 Day #13\] In Review (Knights of the Dinner Table)

`Other`

Today we have a task that doesn't involve Santa or Elves.  We're getting to do something for ourselves.  Which is the increasingly dangerous realm of making seating arrangements.

This would be the first puzzle in puzzle order where I just grabbed and slightly modified an existing solution.  This is much like the TSP of day 9, but this time the given graph is directed, has negative weights, and you're required to do the cycle (ie add in the values to close it).  Of particular note that is that although the graph given is directed, the result we want involves going both ways around the same cycle... so it's really undirected, you just need to combine edges to fix it.  Reduction to an earlier problem is a standard puzzling technique.

So everything I did for day 9 was compatible with this task (with a quick sweep).  Even the fact that part 2 involved adding an additional node with zero weight connections.

Sometimes the stars just align.  I thing I didn't need to do, but did, turned out to be useful later.  You somehow just hit exactly the right ideas for later (maybe even solve part 2 before you know what it is).  There are ways to do things on day 9 where it'd be less so because of how you did modeled things, and you might have to change things quite a bit.  Otherwise, this was a break day for me (its always good to have some breathers in the schedule).  And as breaks go, this one still had an interesting things to it... it reduces to the early puzzle (remove directedness) but also expands it (close the loop... my original didn't actually didn't implement that, because it was always zero).

⇧ **0** ⇩ (38% upvoted) · 💬 **2** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1qbinjm/2015_day_13_in_review_knights_of_the_dinner_table/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1qbinjm>

---

**💬 Comments** (3 archived; Reddit counted 2) · Sort by: **Top**

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jan 13, 2026, 11:24 UTC

In day 9, I had hard-coded a permutation generator to do only 8! Iterations. And this day, I reused that code verbatim, because both part 1 and 2 still use the same hard-coded 8! Iterations. It is easy enough to solve both parts in the same pass by tracking two values: once you have a candidate arrangement from your permutation iterator or recursion, part 1 is the sum of distances between neighbors including the distance between slot 7 and 0, and part 2 excludes that last slot.

It also made sense to me why this day runs slightly slower than my day 9 - that one only requires parsing 28 lines, while this one requires parsing 56 lines. Lore-wise, it's fun to realize that my table companions include Alice, Bob, and Mallory of cryptographic fame, although I was surprised that some of my table-mates are actually happier when sitting by Mallory.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1qbinjm/2015_day_13_in_review_knights_of_the_dinner_table/nzc2is9/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_nzc2is9)</sub>

> **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jan 13, 2026, 22:18 UTC
>
> And just like in day 9, it's possible to use only 8!/2 of the permutation space, by realizing that you get the same answer for reverse orderings. So when I sped up day 9 today by switching to a different permutation generator (see the comments on that thread), day 13 likewise sped up.  This series of posts has been fun for me to explore optimizations on long-forgotten puzzles.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1qbinjm/2015_day_13_in_review_knights_of_the_dinner_table/nzfm6jg/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_nzfm6jg)</sub>
>
> > **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · May 15, 2026, 00:24 UTC
> >
> > Also, I just learned from 2019 day 7 that it is possible to use [Held-Karp's TSP dynamic programming ](https://en.wikipedia.org/wiki/Held%E2%80%93Karp_algorithm)solution, which cuts down the effort even further.  Tracing my brand new implementation in m4, I dropped my runtime from 120ms to 40ms.  My permutation version required 206275 macro expansions, among which were 2520 comparisons (7!/2 permutations after my earlier reductions from 8!) and 31211 eval() calls; but my Held-Carp algorithm needs only 24938 macro expansions, among which were 1344 comparisons (2<sup>7</sup> sets visited, with O(n<sup>2</sup>) work per set (average n about 3.5) to pick the minimum path among each of the n bits compared against each other bit as the final link in the prior subset). It does not take a very large n for O(n<sup>2</sup>\*2<sup>n</sup>) to beat O(n!)!
> >
> > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1qbinjm/2015_day_13_in_review_knights_of_the_dinner_table/olv1wwh/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_olv1wwh)</sub>
