# \[2015 Day 24\] In Review (It Hangs in the Balance)

`Other`

Today's problem involves load balancing for Santa's sleigh, which must be perfect so he can defy physics without ominous "complications".

The problem is another NP-hard... multiway number partitioning.  It's a particularly useful thing, so there are a bunch of good algorithms for it that perform well on many cases.  It's only the worst cases that would be a problem.

The input is a bunch of small odd primes (plus the unit 1 in my input)... making it easy to figure out what packages are involved from the quantum entanglement.  Where the 1 goes can be spotted because you know the total weight you want.  But you don't even need to do totals, because you know the parity... and parity of the sum of odd numbers is the same as the number of them.  So part 1 must have even sized sets to match total/3 being even for my input, and part 2 must have odd sized sets to match total/4 being odd.

This is another TODO catch for me.  I knew there had to be a few in these early years... problems I had quickly "solved" but not properly, and had failed to make proper notes and proceeded to forget.  Looking at this one, it was clear that I decided to sort the list in reverse order so I could get the smallest groups first, to look at them to see what was up.  And I apparently discovered that the smallest group with the smallest quantum entanglement was correct and didn't get around to at least verifying that the remainder makes a partition for the rest.  There is some framework for doing that, but it never got done.

It's probably not surprising that it did just work, though.  The group used for the solution contains most of the big numbers in the input.  There aren't a lot left and they probably get split between the other parts which then get filled out with the remainder which has a lot of small granularity items to fill the gaps and makes it easy to fit (going forward, may I suggest that Santa invest in small ballast items for balancing).  I did count the number of valid sets, and it was like 200k for part 1 and 50k for part 2... small numbers work to add up easily to totals (there was a dice game years ago, called Button Men... Lab Rat and Bunnies were banned because having mostly tiny dice made them brutally accurate).  It's also like the [xkcd on this](https://xkcd.com/287/)... because the first thing I did was look at the cheapest item on the menu (the lowest granularity) and see if the total is a multiple.  It is... they're getting seven orders of mixed fruit.

⇧ **0** ⇩ (40% upvoted) · 💬 **5** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1qlek46/2015_day_24_in_review_it_hangs_in_the_balance/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1qlek46>

---

**💬 Comments** (8 archived; Reddit counted 5) · Sort by: **Top**

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jan 24, 2026, 15:32 UTC

An immediate observation - this feels like day 17, except with 28 items instead of 20, and with the input list being slightly nicer (already sorted, no duplicates) - if you are okay with brute force on both days, then today will be about 256 times slower than day 17, but checking all 2\^28 potential groupings is still within the realm of feasible computation (ie answer in less than 15 seconds) for many languages.  Day 17 only asked "how many groups can be formed", while day 24 asks "of those groups formed, which is best", so there is a bit more effort involved here; on the flip side, if you figure out a solution that is more efficient than brute force here, then you can apply that solution to day 17 to speed it up as well (and in fact, [I did just that](https://www.reddit.com/r/adventofcode/comments/1qf5y8h/comment/o0ivgt8/)).  Also things I note after looking back at my [git history](https://repo.or.cz/aoc_eblake.git/history/HEAD:/2015/day24.m4)...

My original [bash implementation](https://repo.or.cz/aoc_eblake.git/history/HEAD:/2015/advent24.sh) just blindly ran n-choose-k combinations with successively higher k until landing on the first k to produce results, and then picked the smallest result.  4.8s runtime for part 1 (98k products computed), 1.0s for part 2 (20k products).  I assumed that as long as the sum of the inputs is congruent to 0 mod 12, then because all the inputs are co-prime (or 1) there is no way for one particular group to reach the right sum but ruin the partitioning such that the remaining elements can't form the other required weight groups (at any rate, even if I don't have a mathematically rigorous proof of that, it worked for my input, and I figure that Eric would not have had some inputs that were dramatically harder than others) - so I also did what you mentioned of stopping at the first minimum group size, rather than trying to fully partition the remaining items after picking any one candidate group.

For my m4 solution, I had to pull in a library to do 64-bit multiplies (m4 only has 32-bit integer math), which right off the bat makes things slower than in bash.  My initial implementation repeated the enumeration of all n-choose-k options, with one minor tweak: I first counted how many items starting from the heaviest put me past the threshold of even reaching the target sum (so for part 1, 28-choose-4 was out as too small, I started my search at 28-choose-5, and part 1 didn't resolve until 28-choose-6; but part 2 did end up running 28-choose-4 before solving at 28-choose-5).  46s for part 1, 60s for both parts together (yet another day where part 2 runs faster than part 1).

My next observation was that parity matters.  My input did not include 2, so I don't know if my shortcut would have worked on an input that does include 2 - but since all of my numbers were odd, and my part 1 target is even, I could entirely skip 28-choose-5 for part 1; likewise, my part 2 target is odd so I could skip 28-choose-4.  That cut my runtime down to 49s; tracing shows 495,495 QEs computed (28C6 for part 1 + 28C5 for part 2).

At that point, I saw a megathread post that mentioned using dynamic programming to speed up the search, and more or less transliterated that python solution over to m4 (without necessarily understanding it at the time). The idea is that if you are already using DFS to find candidate groups (ie. implementing your n-choose-k by recursion, where figuring out a group of 6 involves picking one item and then running 27-choose-5 on the remaining items; you reach a candidate group when you finally get to 23-choose-1), then figure out if there is a way to prune things so that your recursion has fewer items to visit.  In an O(n\*r) pre-pass, you can set up a list of which weight(s) are viable as the maximum weight needed to reach a given sum.  Start with an array from 0 to target of structs containing a boolean (is this sum possible) and a set (which weights made this sum possible when added to a group of smaller weights), all 0 except for arr\[0\] has its possible flag set. Then, for each of your 28 weights from lightest to heaviest, iterate from target downto weight, and anywhere that arr\[n-weight\].possible is true, then set arr\[n\].possible to true and add weight to arr\[n\].set.  For my target of 503, this was only 14k actions, and those actions are much lighter-weight than a full-blown 64-bit multiply. \[As an example - if your inputs include weights 1, 2, and 3, the end result is arr\[1\].possible=true, arr\[1\].set={1}, arr\[2\].possible=true, arr\[2\].set={2}, arr\[3\].possible=true, arr\[3\].set={2,3}, arr\[4\].possible=true, arr\[4\].set={3}, and so on\]

Now, with that additional information in hand, your DFS recursion can make smarter decisions.  Instead of trying to branch out on all 28 items as your first possible element in a 28-choose-6 pass, you only have to pick from however many items ended up in arr\[target\].set.  What's more, when you recurse to arr\[target-weight\] for your choose-5 step of the recursion, you only need to consider items in arr\[target-weight\].set that are less than the weight chosen in the choose-6 step - since by the way the table was built up, we guaranteed that a given arr\[total\].set only contains weights that were the heaviest in that grouping.  By itself, this change meant that I only had to compute 630 QEs (using 5578 calls to my mul64 wrapper which recurses on itself once values exceed 32 bits), cutting runtime to 27s, but over 1 million calls to my recursive workhorse.  My next optimization was to add memoization and a check that my recursion was not exceeding 6 layers deep, which further cut things to 546 QEs (4946 mul64) via only 11k calls to recur, for a runtime of 0.6s.

That was all years ago.  But thanks to this thread, I have revisited the problem again, and added further speedups.  My original implementation was storing heavyweight sets in arr, and memoizing full-blown lists of weights at each step, the end result of the recursion was a list of all groupings, and only then did I iterate over the list to perform QE computations.  But I found that it was more efficient to reframe my dynamic programming pass into an array of two ints: a bitmask of which group sizes are possible (instead of a boolean), and a bitmask of which item indexes reached a given sum.  Initialize arr\[0\].sizes to 1, arr\[0\].indices to 0; and then for each item, if arr\[n-item\[i\]\].sizes is non-zero, then arr\[n\].sizes |= arr\[n-item\[i\]\].sizes<<1 and arr\[n\].indices |= 1<&lt;i.  Then search(1<&lt;size, sum, max\_index) can filter on end-of-recursion (1<&lt;size==1 and sum==0: return 1), impossible (arr\[sum\].sizes&(1<&lt;size)==0, or no bits remaining in arr\[sum\].indices&((1<&lt;max\_index)-1); return inf), before finally computing a memoized min(search(1<<(size-1), sum-item\[max\_index\], msb(arr\[sum-item\[max\_index\]\].indices&((1<&lt;max\_index)-1))\*item\[max\_index\], search(1<&lt;size, sum, msb(arr\[sum\].indices&((1<<(max\_index-1))-1)))), and computing partial products on the return path.  That cut my runtime to 120ms, performing only 3878 search, 391 of which returned non-inf, and 441 calls to mul64.  Plus, this version works even if the weights are not sorted in ascending order (since my recursion is filtering on whether the index is smaller, rather than whether the weight at that index is smaller).

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1qlek46/2015_day_24_in_review_it_hangs_in_the_balance/o1fu1z4/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o1fu1z4)</sub>

> **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jan 28, 2026, 17:14 UTC
>
> In some [back-and-forth](https://github.com/maneatingape/advent-of-code-rust/pull/25) with [u/maneatingape](https://www.reddit.com/user/maneatingape/), we found a way to further simplify the solution to just dynamic programming, no DFS followup patch needed.  Instead of tracking a bitset of all viable group sizes and a bitset of all final items that reached that size, just track a counter of how many items were last seen to reach a given sum, and the best partial QE so far, with a three-way decision: if arr\[i-weight\].size < arr\[i\].size, then this is the first time we are seeing a smaller size solution at sum i (set arr\[i\].size = arr\[i-weight\].size, and arr\[i\].qe = arr\[i-weight\].qe \* weight); if they are equal, then we have a new QE to consider for the same size (arr\[i\].qe = min(arr\[i\].qe, arr\[i-weight\].qe \* weight)); and if it is larger, then there is nothing to do.
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1qlek46/2015_day_24_in_review_it_hangs_in_the_balance/o28xlvz/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o28xlvz)</sub>
>
> > **[u/maneatingape](https://www.reddit.com/user/maneatingape/)** · Jan 28, 2026, 17:19 UTC
> >
> > This approach also works for part 2 of day 17. (day 24 and 17 are essentially the same underlying DP problem).
> >
> > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1qlek46/2015_day_24_in_review_it_hangs_in_the_balance/o28ylrp/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o28ylrp)</sub>

---

**[u/Morphon](https://www.reddit.com/user/Morphon/)** · Jun 27, 2026, 18:09 UTC

All of the DP-style solutions discussed here made me wistful for a brute-force approach that included verifying the split (not assuming that the lowest QE would leave packages that could be split with even weight into the required compartments). Wrote it up in Smalltalk (Pharo 13). It was much faster than I was expecting.

70ms for part 1 and 6 ms for part 2. (Intel 270k+, 6000mt DDR5)

Implementation details here: [\[2015 Day24\] \[Smalltalk\]](https://www.reddit.com/r/smalltalk/comments/1uh9dda/2015_day_24_both_parts_smalltalk_making_brute/)

I realize that people in this thread were pushing for the fewest microseconds (shout out to [u/maneatingape](https://www.reddit.com/user/maneatingape/) for his incredible Rust repository), so obviously a brute-force method won't compete in that world. But this might be useful info for someone that wonders if they can just "do what the problem asks" fairly naively and still get reasonable execution speed.

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1qlek46/2015_day_24_in_review_it_hangs_in_the_balance/ou64rqt/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ou64rqt)</sub>

---

**[u/ednl](https://www.reddit.com/user/ednl/)** · Jan 24, 2026, 08:16 UTC

I don't understand how you can tell where the one goes.

The parity argument is complicated for my input which also has the even prime. So with the partition sum also even, it's either "even number but has no 2" or "odd number and has 2". So lots of fussy juggling of combinations tailored to my input when the naive but general combinations function also completes in a few milliseconds...

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1qlek46/2015_day_24_in_review_it_hangs_in_the_balance/o1e6mbw/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o1e6mbw)</sub>

> **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Jan 24, 2026, 09:26 UTC
>
> My input has no even numbers, so there was no problem.  Still, unless someone has an input with composite numbers, you can always tell where the 2 is... it's in the ones with even quantum entanglement.  That's what I'm talking about using to pull the values.  If I run that though `factor` I get the packages, but might be missing 1, which I use parity to tell me when it's needed.  The same thing is going to simply reveal the 2 when it's there (there can be no "even number but has no 2", odd * odd = odd).  Only the unit is a problem (because it's not prime).  
>
> And, yeah, it does change things a tiny bit to have 2... but not that much.  You just need to ignore 2s.  They don't change the parity, and then there's only odd numbers remaining (unless some input has a composite)... so the number of non-2s in the list must match the parity.  If it's wrong, you're missing the 1.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1qlek46/2015_day_24_in_review_it_hangs_in_the_balance/o1ee716/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o1ee716)</sub>
>
> > **[u/ednl](https://www.reddit.com/user/ednl/)** · Jan 24, 2026, 10:03 UTC
> >
> > > you can always tell where the 2 is... it's in the ones with even quantum entanglement
> >
> > Where the 1 or the 2 END UP is of no importance. Where they GO is the problem. "QE" (the product) has no target value, only the sum has. So I still don't know how you can tell in advance where the 1 goes, or during the procedure when considering parity. For the sum, it's just another odd number. But I think we mean different things.
> >
> > In C, writing a rigorous combinations function while considering all the special properties of my input and the requirements of the output does change things a lot from using the general combinations functions I had prepared earlier. You don't have to state how simple it all is to convince me.
> >
> > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1qlek46/2015_day_24_in_review_it_hangs_in_the_balance/o1ei63b/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o1ei63b)</sub>
> >
> > > **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Jan 24, 2026, 11:19 UTC
> > >
> > > Yeah, I'm not talking about determining where to put it.  I was just saying that you could "figure out what packages are involved from the quantum entanglement" (QE is the answer, not the input).  The 1 hides from factoring, but I can still load the sleigh by factoring.  Without having to do mental arithmetic... I can just see the package lists and know which has the 1 from the lengths.  In fact, I don't even need to know the total weight of a partition or its parity... the list lengths of the QE factors have to have the same parity (after ignoring any 2).  And since there are at least 3 lists and only one 1, it's clear where it goes.  
> > >
> > > Later problems using primes in inputs, typically don't have the unit involved... making it easy to see where things come from (for debugging or whatever).  This one has a wrinkle, but you can still do it.  There are a lot of problems where you can get the answer but not actually have what you need to do the task.  Here it means that my incomplete solution could still be useful to load the sleigh.  You run it, you factor the answer and put those packages in the small compartment.  Then run on the remainder to split the rest (and that verifies, otherwise we need to backup).  Part 2 might have more problems with that though (hand running a script for 2-deep DFS isn't so bad, 3-deep might be considerably less so), which is probably why I decided to do a proper algorithm (that I never got around to).
> > >
> > > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1qlek46/2015_day_24_in_review_it_hangs_in_the_balance/o1eqioa/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o1eqioa)</sub>
