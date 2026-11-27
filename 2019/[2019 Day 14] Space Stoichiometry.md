# \[2019 Day 14\] In Review (Space Stoichiometry)

`Other`

Today we're at Saturn to do some ISRU and mine the rings (if it's Saturn you must visit the rings) and manufacture fuel.  Lots of fuel.  For part 2, we're going to be using an input of a trillion ore.  The number is there to copy-paste to help make sure you get the right trillion (this isn't long scale) and the right number of 0s.  It is the sort of number that's so big you really want to express in a better way in the code so it's clear what the number is later (and so you can easily see it's the right number).  A trillion is also nice in that for locales that use myriad dividers, it also ends up with just a 1 in front... 1_0000_0000_0000 (1-chou in Japanese... the chou character also means omen/portent).

As the title suggests this isn't going to be simple reactions... there's going to be ratios.  Multiples of reactants producing multiple products.  It makes things a bit more complicated, so it's a sign that we've definitely moved into the harder problems now.  And a trillion being thrown around is another one.

I remember doing this one.  I started with a recursive approach and eventually decided against it after making a bit of a mess, so I tossed it and started over.  I thought I'd gone immediately to a job queue, but apparently that was the follow-up Smalltalk solution.  The Perl one is clearly the first as it's a good deal messier (it could use some clean-up), and it does it with a simpler looping over the ply.  Make a list of what's wanted, fill what you can, submit what you need.  Loop until there's nothing wanted left.  It's a simple approach, and multiple orders in the same ply for the same thing get combined for the next one.  The sort of thing that someone that's started over would write.

One thing that's really nice about this problem is the lots of examples of increasing complexity.  Including two short simple ones that are fully explained.  Although it doesn't give results for those two for part 2.  And looking at the numbers in the part 2 example list and doing the division, I saw what I expected to see... you get close just by interpolating.  And come up short, like expected, as there's efficiencies of scale (multiple little chunks combine to save ore when making more fuel).  And so, I remember using the part 1 script to interpolate and find the answer by hand.  It only takes a few iterations.  It took longer to write the code to automatically do that later.

This problem is clearly inspired by the rise of factory games at the time.  Factorio and Satisfactory were both in early access in 2019.  With Factorio preparing for release in 2020.

⇧ **5** ⇩ (100% upvoted) · 💬 **5** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1tcvasr/2019_day_14_in_review_space_stoichiometry/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1tcvasr>

---

**💬 Comments** (5 archived) · Sort by: **Top**

---

**[u/ednl](https://www.reddit.com/user/ednl/)** · May 14, 2026, 11:46 UTC

As a non-native English speaker who grew up when American cultural imperialism wasn't as strong yet, the existence of the short scale alongside the normal ("long") scale blew my mind.

> the first recorded use of the terms short scale (French: échelle courte) and long scale (French: échelle longue) was by the French mathematician Geneviève Guitel in 1975. The short scale was never widespread before its general adoption in the United States.

Gah! https://en.wikipedia.org/wiki/Long_and_short_scales

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tcvasr/2019_day_14_in_review_space_stoichiometry/olqsmef/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_olqsmef)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · May 14, 2026, 12:45 UTC

On my first attempt at solving this in m4 (which has only 32-bit math), I did not have a full-fledged 64-bit math library yet.  So my approach was to use part one to see how much ORE was used to produce 1 FUEL, then run 1000 cycles of adding 1 billion ORE to the leftovers from the previous round and then producing ORE/part1 more FUEL, at which point I did not need any 64-bit math, just patience (took over 20 seconds of runtime).  My git history then shows some refinements as I encountered a different input file that overflowed signed 32-bit math (swapping the order of settling out leftover ORE only at the end, to instead settling out to below one billion during every one of the 1000 iterations, to avoid leftovers accumulating over the magic MAX\_INT), more efficient m4 constructs (cut from 20s to 10s while still using the same algorithm), exploiting a topological sort so that I could determine more accurate ratios (rather than dividing ORE/part1 and then iterating until none of the leftover intermediate ingredients could be used, I could now directly spot the ratios needed between ingredients along the build path), and implementing a 64-bit long division routine on top of my reusable math64.m4 library (instead of 1000 iterations of a billion each, I only need 1 directly going for that trillion).  All told, I currently have the solution running in 70ms, quite a bit faster than my first cut.

My git notes also mention that since the amount of FUEL per initial ORE is monotonic but not linear (there are jumps where FUEL goes up by a larger amount based on being able to use leftover intermediate ingredients, but where those jumps also average out over larger input values), that a gradient search got me to the right point in just 3 or 4 iterations (pick a value for FUEL, compute the actual ORE used, and then use the delta between actual and 1 trillion along with the current ORE/FUEL ratio to refine the next guess for FUEL), compared to a binary search (pick a FUEL, and based on ORE being too high or too low, pick the next FUEL halfway between the previous two guesses, needing up to 21 iterations for my answer of around 1.5 million).

My

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tcvasr/2019_day_14_in_review_space_stoichiometry/olr2uoz/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_olr2uoz)</sub>

> **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · May 15, 2026, 11:46 UTC
>
> My initial Perl version took a few steps using the previous guess and trying to fill it with the ORE/FUEL ratio from part 1.  For Smalltalk, I just used the rate from the last guess:
>
>     ore := rules oreRequired: guess.
>     guess := ((target / ore) * guess) floor.
>
> Hits the answer on all the tests and my input in 2.  One of the nice things here about Smalltalk, is that I don't have to worry about floating point in there.  Division by integers promotes to Fraction.
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tcvasr/2019_day_14_in_review_space_stoichiometry/olxlbx8/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_olxlbx8)</sub>

---

**[u/TheZigerionScammer](https://www.reddit.com/user/TheZigerionScammer/)** · May 14, 2026, 13:04 UTC

As a chemist this was one of my favorite problems on the site, even though the actual chemistry is made up. But what my solution did was divide the reactions into tiers based on my many steps it took to get to that reaction, so any reaction that just took ore was tier 1, any reaction that just took or and/or a tier 1 product as reactants was tier 2, etc. and iterated over all the tiers.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tcvasr/2019_day_14_in_review_space_stoichiometry/olr6dxj/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_olr6dxj)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · May 14, 2026, 19:59 UTC

I should probably celebrate this one?

Turns out both my perl and Rust solutions are MIA, and I have only vague memories of how I solved it back then, so now I get to look at it with fresh eyes: :-)

The immediate first idea is to backtrack, so start with the target and figure out how to get each of the components, memoizing each partial answer (along with any left-over intermediate products), this seems both doable and less likely to suffer from combinatorial explosion than going with a BFS from the starting reactions.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tcvasr/2019_day_14_in_review_space_stoichiometry/oltnx1c/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oltnx1c)</sub>
