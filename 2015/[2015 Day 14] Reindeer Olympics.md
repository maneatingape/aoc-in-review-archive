# \[2015 Day #14\] In Review (Reindeer Olympics)

`Other`

And so we find the Reindeer Olympics occurred 2015.  And this is at a point when Rudolph is allowed to play in the Games (and he got gold part 1 in my input... silver in part 2).  First race is a time trial to see how far they can go in a period of seconds.  Second is a point race.  Maybe in 2027, they'll run a Madison.

We're given performance details to parse on the reindeer and are free to simulate and calculate however we like.

For my first solution in Perl, I just went for the closed form.  If the race was a nice integer multiple of a reindeer's fly+rest cycles, it'd be easy... which is encouraging.  But, of course, the race has prime length, so you need to calculate the remainder in the final block and add it... which actually isn't too bad (and made for a nice short `dc` solution too).  Once you have the function, you can apply it to any time and use it to handle every second for part 2 (in order you care).

Or you can just simulate the deer.  This is what I did for a change of pace in Smalltalk.  I got sold on it when I realized that I could create a Reindeer class with a method to advance a deer actor by a second called `tick`... and so have `deer tick` in the code.  Some people do AoC to "sharpen their saw"... practice efficiency and robustness like it's production code.  Me, I get enough of that... AoC is an opportunity to make art, do whatever feels cool or simple or lazy, and sometimes be silly.  Although the code is still nice... `tick` is a simple little state machine, switching from fly to rest as appropriate and updating position.  And I do like writing state machines... so it was fun.

But that's not the only way to simulate.  Often with simulations, the first thing I think of is a priority queue... so I can just jump to the next event (however long that is... this would be good for much longer races where reindeer are flying and resting for billions of seconds).  Start the queue with all reindeer flying on 0, and resting on 2503 (to stop any flight they might be doing and end the race).  You could definitely make it work.   But here we want every second anyways.

So I think this is a very approachable problem for beginners.  I know as a kid, I might have worked out a version of the closed form (maybe with some messy special casing)... I learned to understand and love `%` pretty quick (a good intuitive feel for modulo numbers can go a long way in AoC).  But, what I'm absolutely sure of is that I would have attacked a turn based simulation for hours if needed and been happy.

⇧ **5** ⇩ (86% upvoted) · 💬 **4** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1qcebj4/2015_day_14_in_review_reindeer_olympics/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1qcebj4>

---

**💬 Comments** (4 archived) · Sort by: **Top**

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jan 14, 2026, 13:26 UTC

One gotcha to be aware of - the number of points awarded can be larger than the number of seconds, due to the potential for ties (the example with two reindeer for 1000 seconds shows that).  I found it easier to do two passes over the reindeer each second (compute positions, and then award point(s)), rather than trying to write a one-pass function that accumulates not only the winning score but the list of one or more reindeer that need to be awarded a point.  With a sub-second runtime and a relatively low number of cycles to emulate, I didn't feel at all bad about brute-force emulation of every second, rather than trying to be more complex by implementing a priority queue to compute scores only at points in time where the number of moving reindeer change.  That said, this post series did trigger me to revisit my [m4 solution](https://repo.or.cz/aoc_eblake.git/commitdiff/d9368256d2a7f3cbe8638356a3ed8eec6bbf5668) and write it more efficiently to go from 530ms to 195ms by using a better means of acting on every reindeer.

The day's Easter Egg mentioned coprime cycle times - but thankfully this puzzle doesn't run into the billions of iterations like some in later years.  In those later puzzles, you can indeed utilize coprime cycle times to optimize using things like Chinese Remainder Theorem; but it's nice to remain blissfully unaware of that in this puzzle.  That said, my 9 reindeer have a collective cycle time of 74759818377280187 before they are all starting to fly at the same second, which is a larger number than Eric's usual goal of fitting in 2\^53 (for the sake of languages that use IEEE floating point as their numbers), and which makes the race duration of 2503 feel puny in comparison.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1qcebj4/2015_day_14_in_review_reindeer_olympics/nzj9oq4/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_nzj9oq4)</sub>

> **[u/warlock415](https://www.reddit.com/user/warlock415/)** · Jan 14, 2026, 16:30 UTC
>
> I'll dig up my code for this later, but I recall sorting the list of reindeer every second to capture the leader(s) and feeling vaguely dirty about it.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1qcebj4/2015_day_14_in_review_reindeer_olympics/nzkam6p/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_nzkam6p)</sub>

---

**[u/Boojum](https://www.reddit.com/user/Boojum/)** · Jan 14, 2026, 18:26 UTC

I also took the simulation approach, with a loop running a single tick per second and a little state machine and state vector for each deer.  At 2503*9=22527 updates, it just wasn't worth bothering with a priority queue, timing wheel, or similar.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1qcebj4/2015_day_14_in_review_reindeer_olympics/nzl0n5v/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_nzl0n5v)</sub>

---

**[u/ednl](https://www.reddit.com/user/ednl/)** · Jan 14, 2026, 19:04 UTC

I thought this was a gotcha the wrong way around. For part 1 I did make that closed form function dist(reindeer,time) but then for part 1, you have to evaluate it at every second.... So I could just as well have done a per-second emulation!

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1qcebj4/2015_day_14_in_review_reindeer_olympics/nzl92ub/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_nzl92ub)</sub>
