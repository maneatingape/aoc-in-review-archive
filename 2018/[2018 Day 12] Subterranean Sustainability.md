# \[2018 Day 12\] In Review (Subterranean Sustainability)

`Other`

And so we arrive in [518](https://en.wikipedia.org/wiki/518), in a geothermal cavern where plants are being grown to make hot chocolate.

Which leads us to a 1D cellular automaton.  For part 1 we just need to run it for 20 generations, but part 2 wants 50 billion, and so being going to be looking for patterns there.

And in my input, the test case, and another I've seen, the loop is a group of 1-cycle gliders than go off 1-step at a time in the positive direction.  All the cases dip a toe into negative indices to make sure you've accounted for it, but not for long.  And in all three cases, the glider happens in less than 200 generations.  So the fact that I did a bit operations for part 2 was overkill... the string version I did for part 1 would have handled it fine.

My test for the repeat is just taking the string from the first plant (thus tracking relative positions and ignoring absolute)... and when it matches the previous line, I grab the shift (which is always +1) and the number of plants... multiply those together with the number of remaining generations, and you get the additional amount that will be added to the sum.  Which gives another way to spot it... the delta in the sums between generations eventually just keeps repeating the number of plants (as each generation adds that to the sum as all the plants shift lock-step one further along).

I did put in a TODO to come up with ways to handle more weird cases... for example,  the input could have gliders going off in both directions:

    initial state: ##.#
    
    .#... => #
    ..##. => #
    ...## => #

But none of that is required, so it never got done.

The glider could also had a longer cycle.  The two inputs and the test I've seen all have different gliders... but its ultimate just a bunch of them moving all the plants one step at a time.  The test input has a bunch of separated `#.#` pairs, mine had a bunch of singletons as gliders (at least 3 apart), and the other input I've seen has dense gliders like `#.##.##.##.##.###...` (with varying amount of `##` pairs, and sometimes no `###` on the end).  This results in some spread in the possible answers between inputs... my input takes longer to get to the glider state at which point it only has 34 plants (it needs to thin things out), but the other one gets to a stable state with 109 plants 66 generations sooner.

There could also have been stuff like puffer trains.  But there isn't... and probably for the best.  The pattern is clearly designed to be simple to recognize and work with.

⇧ **3** ⇩ (72% upvoted) · 💬 **1** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1sj7k51/2018_day_12_in_review_subterranean_sustainability/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1sj7k51>

---

**💬 Comments** (3 archived; Reddit counted 1) · Sort by: **Top**

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Apr 12, 2026, 12:55 UTC

My approach in m4 was a bit interesting - I decided that for windowing 5 bytes at a time, the most efficient approach was to store a stack of one byte elements rather than grabbing a substring out of a larger string. But since stacks are not random access, I doubled up the logic across two stacks. Each iteration of the engine does a forward pass from stack a to b then a reverse pass from b to a - only 10 iterations to part 1, and part 2 ran until the delta between iterations was constant, and added that delta times (25 billion - iterations) to finish the answer.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1sj7k51/2018_day_12_in_review_subterranean_sustainability/ofqsxwf/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ofqsxwf)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Apr 14, 2026, 09:26 UTC

I noticed that the pattern map was complete, i.e all 32 possible 5-cell inputs were included, so it was very tempting to use a 32-entry table lookup and a bitmap representation of the line. This would in fact had made it possible to solve part2 brute force (using 6+ GB of RAM for each of two copies of the line), but I settled for an fxhash lookup table instead. With my input 100 generations was more than needed to find a steady state, with a runtime around 1ms. I could have solved part1 on the way to part2 steady state, but the savings would have been small.

Also in hindsight, since the active cells always moved to the right, it would have been possible to prune away most of the leading array of empty cells. This would have kept the active cell array low enough for just two or three u64 entries. I also considered extending the pattern lookup table to maybe 13 bits wide (8192 entries) looking up 8 new results per iteration. Without checking [u/maneatingape](https://www.reddit.com/user/maneatingape/) I'm guessing he is doing all of these!

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1sj7k51/2018_day_12_in_review_subterranean_sustainability/og3mpit/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_og3mpit)</sub>

> **[u/maneatingape](https://www.reddit.com/user/maneatingape/)** · Apr 14, 2026, 14:30 UTC
>
> I was doing some some of these, but thanks to a [PR](https://github.com/maneatingape/advent-of-code-rust/pull/22) from [u/michelkraemer](https://www.reddit.com/user/michelkraemer/)/ who implemented trimming the `vec`, reducing the time to 50% of the previous solution.
>
> <sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1sj7k51/2018_day_12_in_review_subterranean_sustainability/og50gmm/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_og50gmm)</sub>
