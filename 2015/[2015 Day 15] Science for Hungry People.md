# \[2015 Day #15\] In Review (Science for Hungry People)

`Other`

Here's another problem I had forgotten.  Possibly because I don't dunk cookies, so don't need such a recipe.  I did work on my own muffin recipe in 2020 when stuck at home... involving iteration, testing, and spread sheets.  But it didn't involve combinatorial optimization with constraints.

Looking at the code I originally did, I'm not surprised to find brute force.  With only 100 tsp to split between four ingredients (and the fourth is fixed by the other three), the scale isn't huge.  It's also not surprising that I didn't hardcode the number of ingredients.  I wasn't thinking about just coding to the input file way back then.  So instead of nesting a bunch of for-loops manually... recursion!  That should not a surprise... it's nesting the loops, but with a stack so you can stack as much nesting as you need.  I have a hammer, all problems are getting nailed!

I just recurse and pass down the remaining and the recipe.  When I get to the point when there's no remaining tsp to allocate or I'm at the last index... I fill in that last value and score the recipe.  Collect the max.  For part 2, scoring calculates calorie count and returns 0 immediately if not 500 (it speeds things up a lot to avoid the matrix multiplication).

For Smalltalk, I did start a little matrix multiplication method and maybe had ideas about some type of climbing to a maxima at the time.  But it's clear that I just tested the matrix stuff by quickly adding a brute force solution to run it through it's paces, and that ran even faster than the Perl I'd done (clearly that was "good enough").  The Perl was a sloppy mess, and doing all sorts of inefficient things.  Since I now allow myself access in Perl to common modules like List::AllUtils, and had used them to do matrix multiplication on later problems, I took the time to drastically improve the code with the one liner matrix multiplications of sum-pairwise-multiplication:

    my @prod = map { sum pairwise {$a * $b} @_, @$_ } @props;

The property matrix here is a transpose of the input ingredient array, something that is also easy to do in one line.

My Perl brute force now runs much faster than the Smalltalk and is so redeemed.  And it is much shorter and more readable.

Still, I have added a TODO to really try something here.  In doing the reworking the code, I output the progressively better recipes, and it very much looks like it's climbing a hill.  I'm not sure what problems there might be with local maxima, but there are ways to deal with that.

And so, we've got another problem that can be brute forced quickly but allows for doing better.  It's maybe not the sort of problem to just put in front of a beginner, as they might get overwhelmed.  But, we are at day 15, and problems having some teeth should be expected now.

⇧ **1** ⇩ (60% upvoted) · 💬 **3** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1qd7ru3/2015_day_15_in_review_science_for_hungry_people/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1qd7ru3>

---

**💬 Comments** (3 archived) · Sort by: **Top**

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jan 15, 2026, 14:16 UTC

Gradient descent should work for part 1, faster than testing all 176851 combinations (for example, start with the combination 25,25,25,25, then repeatedly check which of the 12 possible +1/-1 neighbor pairings is best, while memoizing to avoid repeated score computation). It may even be possible to skip along the curve (a sequence of repeated +1/-1 swap of the same two ingredients traces a quadratic effect on the total score along that direction; by computing the +1/-1 and +2/-2 effects, you can then try to use a closed-form computation of where that curve should be maximized, rather than visiting every point along the curve). I also saw in the megathread one clever solution for part 1 that first tried to find which vector gave the best result for 4 tsp total with a range of \[0..4\] per ingredient (35 possible), then used that as the starting point for the best vector for 20tsp in the range \[5a-5..5a+5\]\[5b-5..5b+5...\], and then repeat that once more to get up to 100tsp; although I haven't tried to replicate it, it does visit a lot fewer combinations by localizing the search to the right 4d region.

But for part 2, it gets much harder to reason about how to move along a gradient while still preserving the constraints of 500 calories and 100 tsp (my input provided 595 such combinations)  So I figured that brute force was going to be far easier to live with than trying for something fancy; at which point visiting every point can solve both part 1 and part 2 at the same time by tracking two maximums.  With that, my m4 solution is 2.5s, which is not too bad for 176k total score computations.

My ingredient list had calories of 1, 5, 6, and 8 per ingredient; maybe it would be sufficient to just visit every point in a 9\^4 region to map out the calorie delta for each ingredient combo that preserves the total tsp count; then do an initial gradient search for any point with 500 calories (using the offsets that move calories in the right direction), then from there a gradient search for best total score probing only neighbors with offsets that preserve calories (rather than the 12 +1/-1 neighbor pairings for part 1).

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1qd7ru3/2015_day_15_in_review_science_for_hungry_people/nzqc1nr/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_nzqc1nr)</sub>

> **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jan 15, 2026, 19:14 UTC
>
> For grins, I amended my [m4 solution](https://repo.or.cz/aoc_eblake.git/commitdiff/de7a68f1886a257d85ba8f319afe89d225605416) to do part 1 via a gradient search.  Cuts my part 1-only runtime from 2.4s down to 20ms; I went from 176851 points computed down to 101 (plus 68 memo hits).  I'm still playing with whether part 2 can likewise use a gradient search.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1qd7ru3/2015_day_15_in_review_science_for_hungry_people/nzs4x4f/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_nzs4x4f)</sub>
>
> > **[u/ednl](https://www.reddit.com/user/ednl/)** · Jan 16, 2026, 05:17 UTC
> >
> > Here's my gradient solution: https://github.com/ednl/adventofcode/blob/main/2015/15.ipynb
> >
> > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1qd7ru3/2015_day_15_in_review_science_for_hungry_people/nzvat0b/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_nzvat0b)</sub>
