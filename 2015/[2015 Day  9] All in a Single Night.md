# \[2015 Day #9\] In Review (All in a Single Night)

`Past Event Solutions`

Today we have a problem fit for the Santa mythos... Travelling Salesman (TSP).  Route planning is important when you have a tight schedule.  This starts a tradition of occasionally referencing a hard problem.  NP-hard... worst case with TSP is superpolynomial.  But since the input is part of the puzzle, it normally provides a way out so we don't have to face that.

I figure everyone got the same 8 names referencing various game places (under the principle that it'd be a shame for anyone to miss one).  It's the distances that would be different in people's inputs.  I suppose that makes this one of the easiest puzzles for people doing the Up-The-Ante of "write an input file generator".

And we're naturally given the complete (K_8) weighted graph... because Santa flies.  And that's what makes this feasible... n is small.  The thing with stuff like exponential growth is that everything is fine (often better than fine) until suddenly it's not.  At this size, a brute force recursive DFS is still very fast.  I could think about other approaches, but this was my first though.  And the fact is that the answer already pops out the instant I hit enter.  Doing more is optional.

The code for the recursion is fairly simple for this.  This could be a puzzle for someone who wants to try recursion for the first time.  It is a common DFS search approach... a very standard pattern, that I've written many times for AoC.  Return distance when you get to the end case, otherwise generate valid moves and recurse on those, take the min/max of them and return it.  For a beginner, they'd probably want to use globals for the min/max stuff, which is fine.  Get the recursing down search right first.  Later on you can learn the "collecting up".

And although it is something I have written a lot, this puzzle still had interest for me.  

One trick is that I added a ninth location (NorthPole) that was 0 distance from all the others (so it doesn't change anything).  By starting at this node, I avoid worrying about the starting location.  It also makes it more proper TSP... which involves a cycle, not a path.  This is the standard, "I have to do special cases for ends?  Can I step back somehow and remove them?" thinking (a classic example is using double pointers in C instead of single for walking structures).  Spotting things like this made this puzzle feel a little more special.

And doing collection using `minmax` is nice to handle both at the same time (in doing this code review I got to clean that up, because now I allow myself to use `List::AllUtils` freely).

I also get to think about how I could do things a little more efficient.  Like processing the list better than with `grep`.  In a more intense problem, my old C-hack nature might come out with a bit-map and twiddling (`bits - (bits & (bits - 1))` is cool) to handle the job.  But it's not needed (list of at most 8 and shrinking), so simple and expressive is fine.  This is one of the things that makes search problems interesting... there are always things to at least think about.  Different ways to do things, and to keep in mind for later.   And so I always like seeing them.

PS: Since I talked a lot about it, and the code is presentable, I'll put up a solution this time.  I don't want to commit to doing that every day, nor do I want that to be the focus here.  I thought about doing this as a separate solution post, but then the discussion would just get split or copied.  So I'll make this the solution post.  It's still early, the format of what this is can evolve (I've decided that it'd be handy to have puzzle names in the title).  

https://pastebin.com/VNjML4F4

⇧ **1** ⇩ (56% upvoted) · 💬 **8** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1q804h7/2015_day_9_in_review_all_in_a_single_night/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1q804h7>

---

**💬 Comments** (14 archived; Reddit counted 8) · Sort by: **Top**

---

**[u/Boojum](https://www.reddit.com/user/Boojum/)** · Jan 9, 2026, 08:45 UTC

Yep, 8! here is only 40320.  Easily brute-forceable.  Hyperfine clocks my unoptimized Python solution at about 40ms.

>  For a beginner, they'd probably want to use globals for the min/max stuff, which is fine. Get the recursing down search right first. Later on you can learn the "collecting up".

By "collecting up", I'm not sure if you mean taking the min/max over the subpaths and returning that or not.  But keeping a global best (or threading it through the recursive calls) and tracking the accumulated distance as you go down *does* allow you to prune clearly suboptimal paths.  Branch and bound, etc., especially if you sort or use a heap to order the nodes you'll recurse to next.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1q804h7/2015_day_9_in_review_all_in_a_single_night/nykbtim/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_nykbtim)</sub>

> **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Jan 9, 2026, 10:13 UTC
>
> Yeah, pruning is definitely a consideration in other problems.  I've used it many times.  Especially ones without a clear bottom.
>
> But here the bottom is shallow and solid.  You don't have to worry about that and there isn't much to prune anyways.  Things are short enough that "debugging" the recursion with printing things isn't going to be completely overwhelming.  Which makes it an opportunity to experiment, to play around, and see how recursion goes (also practice debugging recursion).  And ultimately do things without contaminating the global space.  Where you handle information flow in both directions.
>
> That's what I see this puzzle as being able to teach (teaching something is an important part of a great puzzle)... but the recursion is enough of a lesson for those that don't have that yet.  There are plenty of leaf counting recursive puzzles that are even better for teaching how to collect results.  So when you get to more complicated jobs and they get big enough and you need to start memoizing, you can more easily mentally grasp how things collect in a recursive algorithm and how you can use that.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1q804h7/2015_day_9_in_review_all_in_a_single_night/nyklc04/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_nyklc04)</sub>

---

**[u/maneatingape](https://www.reddit.com/user/maneatingape/)** · Jan 9, 2026, 08:57 UTC

> One trick is that I added a ninth location (NorthPole) that was 0 distance from all the others (so it doesn't change anything). By starting at this node, I avoid worrying about the starting location

Arbitrarily choosing any location as a fixed start and end reduces the permutations to 7! = 5,040.

[Heap's algorithm](https://en.wikipedia.org/wiki/Heap%27s_algorithm) can be used to generate the permutations in an iterative approach.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1q804h7/2015_day_9_in_review_all_in_a_single_night/nykd3l6/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_nykd3l6)</sub>

> **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jan 9, 2026, 11:45 UTC
>
> I used
> Sawada-Williams' sigma-tau algorithm, mentioned at
> https://en.wikipedia.org/wiki/Permutation#Generation_with_minimal_changes, to compute all 8! permutations in my solution
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1q804h7/2015_day_9_in_review_all_in_a_single_night/nykwb1w/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_nykwb1w)</sub>

> **[u/ednl](https://www.reddit.com/user/ednl/)** · Jan 9, 2026, 16:16 UTC
>
> I implemented https://en.wikipedia.org/wiki/Permutation#Generation_in_lexicographic_order in C, operating on an array of indices: https://github.com/ednl/adventofcode/blob/main/combperm.c because I felt lexicographic order would be the most useful in future problems. Successive calls to my function return a pointer to a new permutation of the array. (The combination function also in that file is from Knuth, see the .h file for attribution.) Runs in 115 microseconds on an Apple M4.
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1q804h7/2015_day_9_in_review_all_in_a_single_night/nymaf49/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_nymaf49)</sub>

> **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jan 29, 2026, 19:08 UTC
>
> It took me way longer to realize what you meant by this than it should have. But I sped up my [m4 solution](https://repo.or.cz/aoc_eblake.git/commitdiff/f5675f6c84008434371a125967aa70d24bbfb40a) from 400ms to 115ms by implementing it.  Instead of permuting all 8 items and then adding up 7 directed values (a->b->...g->h, but not h->a), you instead pin one item and calculate TWO values per permutation: a sum of 8 values (a->b...->h->a) in a loop, and the longest (for part 1) or shortest (for part 2) of those 8 values to break it back into an optimized directed sum.  When doing 8! combinations, you are ultimately computing min((a->h), (b->h->a), (c->h->b), ... (h->a->g)); whereas with the 7! combos plus casting out the longest, you are computing (a->h->a - min((a->b), (b->c), (c->d), ... (g->h), (h->a))), but the end result is the same.  So, despite doing more than twice as much work during each combination (summing 8 values AND finding the minimum among those 8, compared to the old way of just summing 7 values), you get a net gain in performance because you are visiting 8 times fewer combinations.  Couple that with the observation elsewhere in this thread that for symmetric loops (same cost clockwise or counter-clockwise), you can solve this in just 2,520 permutations ([it's always fun when I can spot ways to speed up maneatingape's code](https://github.com/maneatingape/advent-of-code-rust/pull/27)).
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1q804h7/2015_day_9_in_review_all_in_a_single_night/o2gor3o/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o2gor3o)</sub>
>
> > **[u/maneatingape](https://www.reddit.com/user/maneatingape/)** · Jan 30, 2026, 01:05 UTC
> >
> > Nice improvement!
> >
> > Day 9 benchmark 33% faster
> > Day 13 benchmark: 19% faster
> >
> > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1q804h7/2015_day_9_in_review_all_in_a_single_night/o2io7x6/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o2io7x6)</sub>

> **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Jan 9, 2026, 09:17 UTC
>
> Yeah, I've done Heap's for other problems.  
>
> Arbitrarily choosing a location when doing spanning trees saves me nothing here... I'd be doing 8 of them.  All the extra point really does is push that into the recursion... making things more elegant.  Which was what I was trying for.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1q804h7/2015_day_9_in_review_all_in_a_single_night/nykf9zx/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_nykf9zx)</sub>

> **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Jan 9, 2026, 16:42 UTC
>
> Re-reading the problem I wonder if there's a potential optimisation for the permutation approach (I also just cycled through all permutations): since the journey distance A->B->C is the same at C->B->A then you can omit checking half of the permutations.
>
> Anyone know of a way to directly generate permutations without also generating their reverse?
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1q804h7/2015_day_9_in_review_all_in_a_single_night/nymgfla/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_nymgfla)</sub>
>
> > **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jan 13, 2026, 11:53 UTC
> >
> > Looking at the comparative pictures in https://en.wikipedia.org/wiki/Permutation#Generation_with_minimal_changes, the second half of the Steinhaus–Johnson–Trotter algorithm on 4! Is the lexical reverse of the first half. I'm not sure if that carries forward to 8!, but if so, you could indeed cut out the second half of your generator
> >
> > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1q804h7/2015_day_9_in_review_all_in_a_single_night/nzc60mn/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_nzc60mn)</sub>
> >
> > > **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Jan 13, 2026, 13:00 UTC
> > >
> > > Good spot, although I think if I'm reading the key right it's actually the Single Track ordering which has that property. In Jörg Arndt's book he states that it's a guaranteed property:
> > >
> > > >The reversals of the first half of all permutations lie in the second half, the reversal of the k-th permutation lies at position n! − 1 − k
> > >
> > > [\[Resources\]](https://www.jjj.de/fxt/)
> > >
> > > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1q804h7/2015_day_9_in_review_all_in_a_single_night/nzcflb7/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_nzcflb7)</sub>
> > >
> > > > **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jan 13, 2026, 13:39 UTC
> > > >
> > > > Yeah, looking at it more, single-track also has the nice property that the second half covers all reverses, and additionally makes it easier to map the first half to the second half.  But I've now convinced myself by induction that SJT has the property of letting you stop at n!/2 iterations; it's just that the mapping between reverse entries is not quite as trivial.  For example, with n=5, entry 0 reverses to 64, 1 to 63, 2 to 62, 3 to 61, 4 to 60, before moving on to the next group of 5 where entry 5 maps to 69.  Still, since SJT can be described recursively as alternating whether n is inserted forward or reverse in all positions of an output from n-1, then as long as n-1 is partitioned into two halves, n will be as well, whether n is even or odd (but each larger even n scrambles the mapping between halves a bit more).
> > > >
> > > > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1q804h7/2015_day_9_in_review_all_in_a_single_night/nzcm4x3/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_nzcm4x3)</sub>
> >
> > > **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jan 13, 2026, 21:21 UTC
> > >
> > > Success! By swapping from Sawada-Williams to Steinhaus-Johnson-Trotter (with Even's enhancements for O(1) rather than O(n) effort per iteration) in order to do only half the permutations, I was able to [speed up my m4 runtime](https://repo.or.cz/aoc_eblake.git/commitdiff/b8778ce5b510de5cde8ce22e24f7e77d08d207af) from 630ms down to 490ms, even though my SJT implementation is slightly slower per iteration because of its complexity.  I still haven't played with single-track permutations, to see if it is any better than SJT at implementing.
> > >
> > > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1q804h7/2015_day_9_in_review_all_in_a_single_night/nzf9snl/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_nzf9snl)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jan 9, 2026, 13:17 UTC

>I figure everyone got the same 8 names referencing various game places

One of my 8 place names was AlphaCentauri - I'm impressed that Santa includes interstellar travel on his big night.  Does that mean this puzzle foreshadows the entire 2019 space odyssey?

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1q804h7/2015_day_9_in_review_all_in_a_single_night/nyla4ak/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_nyla4ak)</sub>
