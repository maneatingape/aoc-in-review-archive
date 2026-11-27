# \[2021 Day 7\] In Review (The Treachery of Whales)

`Other`

A giant whale has apparently mistaken our sub for a squid and decided to eat it.  Fortunately a group of friendly crabs (also in submarines) has come to rescue us by blasting a hole into a underground cave system.  We just need to help them align to do it, while minimizing their fuel cost.  And so we get a nice little optimization problem.

The input is a list of 1000 horizontal positions, ranging from 0 to about 2000.  They do seem skewed towards lower values... the two most common values in my input are 0 and 1.  The difference between the two parts is in the fuel usage function.

For part 1, it's linear cost... 1 unit per position.  And it doesn't come as much of a surprise that the optimal point is the median.  Because if you're at the median and shift it, more than half cost 1 more and the others cost 1 less... for a net increase.  Even sized lists have two numbers in the middle... for my input they're the same (and the only two at that position).  But, if they weren't, then any position between the two (inclusive) would work... because each step there, half cost 1 more, half cost 1 less, for no net change.

For part 2, each step costs 1 more unit than the last... which is the sum of 1 to n, or the nth triangular number.  Which is a quadratic function (that comes up a bunch in AoC: n(n+1)/2).  Making things proportional to Euclidean distance, like calculating center of mass, doing least squares/minimizing variance, etc... there are a lot of ways to see that this is going to be related to arithmetic mean (in University, I learned least squares at least 6 times, as each part of math has its own angle to get there).

Of course, one of the issues with the mean is that it's often not part of your set... not a problem here, but not being an integer is.  So I checked a small range around it.  As I wasn't sure about the effects discrete physics might have... but in the end, it's really is just either the floor or the ceiling (neither is in my data set).  I seem to recall someone actually writing a paper on this one.

But with part 1 being linear, and part 2 being quadratic, that got me thinking about going back a step.  What if, like in space, the subs take 1 unit to start drifting and 1 to stop.  Constant fuel cost.  Well, then the answer is to simply move as few subs as you can.  Which means you want the mode.

And so I've always loved this probably because it presents this nice little relationship between mode, median, and mean as different orders of the same thing.  Going beyond their definitions being "these are common ways people think when they think average".

⇧ **4** ⇩ (84% upvoted) · 💬 **9** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1upmd3r/2021_day_7_in_review_the_treachery_of_whales/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1upmd3r>

---

**💬 Comments** (9 archived) · Sort by: **Top**

---

**[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Jul 7, 2026, 10:28 UTC

I must have been going through some leetcode problems at the time I solved this one; my solution definitely has that sort of flavour. I ended up with an O(n) solution for part 1 using left-to-right and right-to-left prefix sum arrays:

        vector<int64_t> crabCounts(maxPosition + 1);
        for (int64_t crab : positions)
        {
            crabCounts[crab]++;
        }
    
        vector<int64_t> increaseBy(maxPosition + 1);
        {
            increaseBy[0] = crabCounts[0];
            for (size_t pos = 1; pos < crabCounts.size(); pos++)
            {
                increaseBy[pos] = increaseBy[pos - 1] + crabCounts[pos];
            }
        }
    
        vector<int64_t> reduceBy(maxPosition + 1);
        {
            reduceBy.back() = 0;
            for (size_t pos = crabCounts.size() - 1; pos > 0; pos--)
            {
                reduceBy[pos - 1] = reduceBy[pos] + crabCounts[pos];
            }
        }
    
        vector<int64_t> fuelUsed(maxPosition + 1);
        {
            int64_t fuel = 0;
            for (size_t pos = 0; pos < crabCounts.size(); pos++)
            {
                fuelUsed[pos] = fuel;
                fuel = fuel + increaseBy[pos] - reduceBy[pos];
            }
        }

Just looking at it on paper I'm unsure which would be quicker: 3 passes through a \~2,000 element array versus sorting a 1,000 element array. (Could be 2 passes tbh, since you could calculate the increaseBy in the same pass as the fuelUsed delta)

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1upmd3r/2021_day_7_in_review_the_treachery_of_whales/ow23dy1/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ow23dy1)</sub>

> **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jul 7, 2026, 11:09 UTC
>
> Sorting 1000 random items generically is O(n log n), or about 10\*1000 comparisons since 1000 is just under 2<sup>10</sup>. This particular data set is amenable to radix sorting, which is O(buckets), and since 2000 buckets is close to 1000 items, you have enough density for O(n) sorting. Your crabCounts array IS a radix sort. And you don't need 3 passes through 2000 buckets - if desired, your first pass through can create a denser list so that all later passes only go through 1000 items (or fewer if you use weighted items rather than visiting duplicates).
>
> As to using prefix sums to find the median in O(n), you can do a bit better than 3*2000 iterations. (Askalski's solution)[https://github.com/Voltara/advent2021-fast/blob/main/src/day07.cpp] uses a similar prefix array over counts and sums to find the median in O(n) effort, but did it without a decreaseBy array. If I counted right, he did 1000+2048+2048+11+1 operations to get to the median, at which point it is O(1) use of the prefix arrays already created to get to the part1 answer.
>
> It is also possible to use quickselect to find the median. On random data, quickselect is O(n) where quicksort is O(n log n) (the two algorithms use the same divide and conquer of splitting the array around a pivot - the difference is that quickselect ignores the half of the array that can't contain the goal). For 2000 buckets, that gets the median in about 4000 comparisons.
>
> <sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1upmd3r/2021_day_7_in_review_the_treachery_of_whales/ow294zb/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ow294zb)</sub>
>
> > **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jul 7, 2026, 14:16 UTC
> >
> > I still managed to [improve](https://github.com/maneatingape/advent-of-code-rust/pull/96) on maneatingape's solution. Since we know there are more than half of the crabs with 3 digits or fewer (if exactly 500 were 3-digit and 500 were 4-digit, the file size would be 4500; but my input is 3863 bytes), a short-circuiting bucket crawl will find the median in fewer than 1000 buckets. So 1000 writes to populate the counts array, less than 1000 to find the median, then 1000 operations to compute the part 1 score, is less work than computing a full prefix sum array.
> >
> > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1upmd3r/2021_day_7_in_review_the_treachery_of_whales/ow37om9/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ow37om9)</sub>
> >
> > > **[u/ednl](https://www.reddit.com/user/ednl/)** · Jul 7, 2026, 16:16 UTC
> > >
> > > Was your 6 µs better than [/u/maneatingape](https://www.reddit.com/user/maneatingape/) 's version and now you improved it? Because it now says 4 µs in his table. I have 1.12 µs on an M4: https://github.com/ednl/adventofcode/blob/main/2021/07.c
> > >
> > > I use two arrays to store the parsed values: 1x 1000 just the values in input order, 1x 2000 counts of values. Also sum them during parsing, so the mean is one divide after that. It could be 1 more; I don't check for rounding error. Then walk & sum the count array to 500, last index (minus 1) is the median, this COULD also go wrong but I think every input has 2 identical values at 500 and 501? Did I take too many shortcuts to have a general solution?
> > >
> > > https://github.com/ednl/adventofcode/blob/main/2021/07.c
> > >
> > > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1upmd3r/2021_day_7_in_review_the_treachery_of_whales/ow3zanz/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ow3zanz)</sub>
> > >
> > > > **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jul 7, 2026, 22:04 UTC
> > > >
> > > > My laptop (Intel core i7, 4 years old) is a bit slower than his. Prior to this week, his solution used sort\_unstable (11µs on my machine); we switched it to select\_nth\_unstable (down to 7µ and then I further tried radix sort instead of select\_nth\_unstable (down to 6µs on my machine). But that fraction of a µs saved for the cost of the extra code to do radix sort rather than sticking to select\_nth\_unstable was not enough of a percentage win for maneatingape to apply it (his justification, which I can agree with since it is his repo and not mine: when the runtime savings is less than 10%, adding lines of code is harder to maintain to justify the bigger wall of text).
> > > >
> > > > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1upmd3r/2021_day_7_in_review_the_treachery_of_whales/ow6appp/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ow6appp)</sub>
> > > >
> > > > > **[u/ednl](https://www.reddit.com/user/ednl/)** · Jul 7, 2026, 22:53 UTC
> > > > >
> > > > > Thanks. Yes I later figured this was exactly what you described in another comment. The core of my solution is 25 lines of C, probably shorter in Rust; that doesn't seem like very much for what could be a 2x improvement (for his M2, probably 2 µs at most, down from 4).
> > > > >
> > > > > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1upmd3r/2021_day_7_in_review_the_treachery_of_whales/ow6kp39/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ow6kp39)</sub>

> **[u/ednl](https://www.reddit.com/user/ednl/)** · Jul 7, 2026, 16:55 UTC
>
> I do one pass of the input to parse (1000), less than half-pass of a 2000 wide counts array, then one pass (1000) of the parsed input to calculate the two fuel costs. https://www.reddit.com/r/adventofcode/comments/1upmd3r/2021_day_7_in_review_the_treachery_of_whales/ow3zanz/
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1upmd3r/2021_day_7_in_review_the_treachery_of_whales/ow48h6x/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ow48h6x)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jul 7, 2026, 12:22 UTC

My m4 solution to get the star began with the obvious brute force solution of trying the score at every possible integer until the score no longer decreased; despite being brute force, it completed in under 800ms. Analyzing that solution, my part1 was O(n\^2), although I did start at the mean instead of 0 (by computing the mean in O(n) as a side-effect of the parse); and because I already had the mean, my part 2 was an almost instant one-line change.  When I later optimized to find the median in O(n) effort, my part1 solution sped up to the same level of effort as part2, with both solutions now being found in 30ms.  It's always interesting when part 2 is faster to compute than part 1.

My approach to finding the median was to do a radix sort (1000 writes), then start crawling 2000 buckets but stopping as soon as the cumulative count reached 500; from there, I had another 1000 operations to compute the fuel used (I did not create a prefix-sum list for that, but just reused my original unsorted list of points).

(Once again, reddit has decided that I'm not allowed to find this post while logged in, even though I can find it just fine while anonymous and then paste in the URL)

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1upmd3r/2021_day_7_in_review_the_treachery_of_whales/ow2ku1p/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ow2ku1p)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jul 7, 2026, 19:11 UTC

Another day, another golfed m4 solution. In just 313 bytes, but 1m45s runtime, this turns the file I into the answers to both parts. Assuming that your input is like mine with the median < mean.

    define(_,`ifelse(index($1,+),0,`,$2,(+shift($@))',$2,!0,`_($1+1_(,$3,_(2+!,$1,
    0_$6)),!0,8**9,$6)',$4,!0,`_($1+1,!1,$3_(,$5,_(1+,$1,0_$6)),$6)',$4,!1,$3+$5,
    $1,,`,!eval($2<$3),eval($3+($2-$3)*($2<$3))',$1,-,`eval($2+$3*($4$3)/2)',`_(
    $1,$2,_(-,$3,($2-$4)*(1-2*($4>$2)),$1)_$5)')')_(0,!0,8**9,,,(+,include(I),!1))

I especially love how I was able to cram in the score calculation for both part 1 and part 2 into the same fallthrough arm of the conditional, by using "2+!" vs. "1+" as the parameters for the two parts. m4 chewed through more than 17.9G of data and 1.4 million calls to \_ on my input.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1upmd3r/2021_day_7_in_review_the_treachery_of_whales/ow578nq/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ow578nq)</sub>
