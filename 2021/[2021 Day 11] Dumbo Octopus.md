# \[2021 Day 11\] In Review (Dumbo Octopus)

`Other`

Still travelling in the cavern, we run into some bioluminescent Dumbo octopuses, who are sensitive to our submarine's Christmas running lights.  Even after turning them off, we still need to predict their flashes so we can get by them without disturbing them further.

And so we get a cellular automaton type problem.  It's just a 10x10 bounded grid (input is just 10 ten digit numbers, no 0s or 9s to start), they increase in energy level each tick until they hit 10.  Then they flash, adding 1 to their neighbours (diagonals included) and resetting to 0 energy.  This can cause a cascade.  You do need to be careful not to accidentally have an octopus flash more than once in a step and that the ones that flash don't get added to again by another flash.

As the example in the text shows, the starting random pattern quickly turns into regions of the same levels, because of those 0s matching levels up (10s, 11s, 12s, etc all merge into 0s in the next step).  And for part 1, we just want to count the flashes in 100 steps, and part 2 we want to find the point where everything syncs up.

And so for my first approach, I went with doing things as solid as possible.  One pass over the array to increase the energy levels, with any 10s getting added to a job queue (much like day 5 this year, with it's finding of intersections of 2 or more lines, where I counted only when things hit 2 to make sure that they only get counted once).  Then I process that queue, adding and neighbours that hit 10... while keeping a hash of what has flashed to make doubly sure nothing happens twice (it shouldn't because there are only 8 neighbours, but it pays to be safe).  Then I use the flashed list to get the number of flashes and set all those locations to 0 in the grid (so I did get multiple uses out of it).

It is overkill, but I do like getting the answer right on the first submission.  I can play and explore the problem once I have an already guaranteed working solution.  It's like with the Rubik's cube... just learn any solution first (something simple and easy), that way you can explore and mess around and always be able to fix things.

And here, you certainly don't need to separately track what's flashed.  After a step's initial energy increase, no octopus has an energy value of 0, and that's the value you want to set any that flashed to.  So that marks them perfectly... when spreading energy around, skip the ones at 0 (they've flashed).

And since the input was just numbers, of course I did a dc solution:

    dc -finput -e'[q]sqC[r[A~1+3R1+d_4R:gd0<I]dsIx+1+z1<L]dsLxsm[d]sB[d;g0=qddd;g1+r:g;gB=B]sA[d1r:gr1+r]sN[rpr]s10d[lm[lAx1-d0<C]dsCx+FF[C-lAx1+lAx1+lAx9+lAx2+lAx9+lAx1+lAx1+lAxs.z2<S]dsSx0lm[d;gA<N1-d0<Z]dsZx+d4R+3R1+dA0=13RA0>T]dsTxp'

Unlike day 9's digit grid, this one I pulled apart into a flat array.  I added a "sentinel" at the end of each read line (because with a flat array, both directions wraparound onto it)... but not really as sentinels.  I was just invalidating indices that were `0 mod 11` to catch those (along with values too big or too small).  It was simple and safe.  But this version turns them into real sentinel, and increases all the energy values by 1 (so that the default 0s in arrays mark the invalid spots).

Another fun thing about this dc solution is that tracking the flash cascade is done on the main stack while still using it for work.  This is done simply by duplicating the top of the stack when a count hits 11 (`B`).  Which builds the job queue under the current work frame (which is just the index we're currently at, and has just flashed).  There's also an interesting bit where I add an invalid flash... because there might not be any real flashes that step, and it's shorter to do loops with checking at the bottom (tail recursion) in dc.

And since checking and branching is also a pain, the resetting of energy to level 0 is again done with an additional final pass over the full array, finding all values `> 10`, counting and setting them then.  This is another simple approach that's just going to work.

And so we got another nice little problem.  It requires some care.  These problems ran on the same days as this month, so this was a Friday problem.  But it's not really a heavier weekend problem.

⇧ **3** ⇩ (80% upvoted) · 💬 **3** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1utf8ts/2021_day_11_in_review_dumbo_octopus/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1utf8ts>

---

**💬 Comments** (3 archived) · Sort by: **Top**

---

**[u/ednl](https://www.reddit.com/user/ednl/)** · Jul 11, 2026, 09:39 UTC

> the ones that flash don't get added to again by another flash.

This was not spelled out in the assignment and took some very careful reading and interpretation of the example.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1utf8ts/2021_day_11_in_review_dumbo_octopus/owv6bcc/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_owv6bcc)</sub>

> **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jul 11, 2026, 11:31 UTC
>
> To me, the wording was there in the description of the three bullets per step. An octopus flashes if it is greater than 9, but nothing is reset to 0 until all flashes have affected all neighbors. Thus, after the second bullet but before the third you can have an octopus as high as 17 (if it started the step at 8 and all 8 neighbors flashed in addition to the first bullet's increment). Of course, you don't have to model it this way specifically; any other model that produces the same final result works. But I can see where my m4 solution originally went all the way to 17, before I later optimized to write 11 custom incrementers (0-8 just bumped the value, 9 bumps the value to 10 and triggers the bump on all 8 neighbors and adds a reset to 0 to the deferred block to be run after all flashes complete, and 10 does nothing in order to absorb any other nearby flashes - my counter of flashes per step is then the number of deferred resets to 0, with iteration done when that reaches 100 in a step)
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1utf8ts/2021_day_11_in_review_dumbo_octopus/owvkbnl/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_owvkbnl)</sub>

> **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Jul 11, 2026, 11:56 UTC
>
> There is some ambiguity.  I took "an octopus can only flash at most once per step", initially as a rule, not a statement, and coded it that way at first to make sure it was right.  I wasn't sure that there wasn't some weird case I was missing.  Even if intuitively, it shouldn't be one.  It's only after that I checked to see how often that line triggered, and it didn't.  It was a misinterpretation I was willing to make because the code works either way (much like assuming that there might be multiple lows in a single Smoke Basin didn't impact that).
>
> I did understand that things could not be added after a flash energy reset (and this is important so I would have double checked), because we get a point list of phases within the step: first increment all octopuses, then do flashes as long as they continue, and finally set all flashed octopuses energy level to zero (the choice of "set" also helps make it clear for me).  And so I just coded exactly that to make sure things were right.
>
> I can see how it might be misinterpreted, but that would take treating that list instructions for the handling a single octopus in a step.  And the language really tries to emphasize that it's talking about doing everything for all of them before moving to the next phase (its never "this octopus" but always talking about handling each and any octopuses as long as things continue).  Tech writing is hard, but I think this spelled things out pretty well without using explicit pseudocode (and I used it as such anyways).
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1utf8ts/2021_day_11_in_review_dumbo_octopus/owvnxuq/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_owvnxuq)</sub>
