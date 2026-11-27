# \[2018 Day 15\] In Review (Beverage Bandits)

`Other`

Today we have Goblins attacking to steal the hot chocolate.  And so we've got a turn and tile based deterministic combat simulation going on.

And here's another case where I had a much better experience than many people.  This sort of thing was exactly up my alley, I know the pitfalls.  I know exactly how chaotic even simple deterministic rules can be.  One slight difference and you're completely off the rails.  It is not something to go lightly into... I made sure that I understood the rules and even made a little flow chart.  When it says that "ties are broken in reading order", I made note not just of that, but that that's the tie breaker of last resort.  So you need to pay attention... for example, when a combatant has multiple targets, it's HP that count first, reading order only comes in if there's still no decision.  And when a Elf has two ways to go to get to a Goblin, it's not reading order on the Elf's moves that count, but the side of the Goblin you're approaching.  So I made test cases for everything... that last one is number 9:

    #######
    #.....#
    #..GE.#
    #.###.#
    #...E.#
    #.....#
    #######

(Free Elf needs to go East not West... both ways take 6 steps, but East ends at the North side of the Goblin.)

Similarly, when I see "After moving (or if the unit began its turn in range of a target), the unit attacks", I recognized this as "turns have two phases... move then attack".  In contrast to attacks being their own turn.  Because I've had experience with both types of systems, I was looking out for which applied.

As for implementation... everything kept simple.  You might think, "when an Elf and Goblin get locked in combat, I can record that for later turns".  But, maintaining that sort of state sanity leads to programmer insanity.  If another Goblin shows up to the North with the same number of HP, it needs to have the Elf register that it's the target.  But if the original Goblin target then gets attacked by another Elf or two, if might have less HP and thus the Elf needs to turn back.  Now instead of just checking the Elf's situation from scratch once on its turn, you're potentially dealing with it multiple times on other actor's turns on the tick.  And if you slip up, your data structure becomes garbage and chaos quickly sends things off the rails.  And debugging this is not going to be fun.  So just don't be fancy, go with the safe and sure.  Check every time... don't try being fancy, it's not worth it.  I went so far as to follow the description extra precisely... when it said, to "identify all open squares in range of each target", I not only did that from scratch every time, but marked them with `?` in the visited array I was using for the search, just like in the description.

And for the search I did a BFS with some twists.  First off, instead of just running a queue continuously, I ran a queue for each ply.  Because that's how the rules go... find all the moves that hit a target square in the least amount of time, and then apply the tie breaking.  So, in KISS policy, only one ply in the queue at any time, then check, then swap in the next ply queue if needed to go further.  And in order to handle things like the test case above, my queue and visit tracking involved not just the position, but the initial side that the search began from.  For example, here's the search for that Elf:

    #######
    #1.222#
    #11GE2#
    #1###2#
    #111E2#
    #11132#
    #######

As you can see, there are three competing searches expanding out from the Elf... the one to the South gets squeezed (this is often the case, because it has the lowest priority).  The other two arrive at target spaces around the Goblin at the same time.  The one in reading order there (to the North), comes from direction 2 (East).  So that's what the Elf does.  Nice and simple, didn't give me any problems other than verifying the test... which is better than debugging.

One thing I notice in the code is a nice little helper function called `check_adj`... it takes a point and a target tile, and returns the adjacent ones that match along with the direction index.  It's a simple little thing, but it got used a lot... finding the target squares for the search, detecting adjacent enemies, and finding moves.

As for part 2... I never really wrote code for it.  It would require reworking the script to be modular and re-startable.  And it was easier to add the code to give Elves extra damage, run the script repeatedly, modifying that to do a hand binary search until I found the magic number.  It was 34, like the last example in the tests in the description.  A number that makes a good amount of sense, in that that reduces the number of attacks an Elf needs in a head-to-head with a Goblin from 7 to 6.  So those break point numbers are going to be the prime targets, but not necessarily the correct ones, because there there are more than 2 actors, and chaos, and edge cases could occur.  So if I was going to code it, I wouldn't make such an assumption, I'd just code a binary search.  As running the simulation doesn't take much time (especially if you add the code to abort the simulation early when an Elf dies).

Personally, I loved this problem... it was stuff I'd done before, and have thought about and discussed with others before (you want to talk geometries and time systems in classic roguelikes, I am there), and so it was something that was practically designed for me.  I would love to see more, but I really doubt it will ever happen, because I know that wasn't the experience of a lot of people for this one.

⇧ **2** ⇩ (75% upvoted) · 💬 **5** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1sm1gdg/2018_day_15_in_review_beverage_bandits/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1sm1gdg>

---

**💬 Comments** (6 archived; Reddit counted 5) · Sort by: **Top**

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Apr 15, 2026, 10:53 UTC

This one is indeed full of corner cases. I got my stars in 2018 in C using a double BFS search for motion (find target by starting from moving unit, but choose direction by starting from destination) - but later rewrote that along the lines of your clever notion of tracking the source direction as part of the single BFS from the source (I used a bitmap, 1 for starting north, 2 for west, 4 for east, 8 south; allowing a square to be reached from more than one path of the same distance while still knowing which starting direction(s) to consider). But when I wrote my m4 solution in 2021, my git history noted that I still found corner case bugs in my C solution that my input didn't trip, but which I had to fix to match the extra unit tests I was writing.

One observation for possibly speeding up operation - the map fits in a 32x32 grid, so you can store it in 32 int32, and do a BFS search with constant 32 applications of bitwise math per round of expanding the frontier, rather than the amount of effort per round of expansion scaling with the number of points in the frontier.

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1sm1gdg/2018_day_15_in_review_beverage_bandits/ogaysef/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ogaysef)</sub>

> **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Apr 16, 2026, 11:04 UTC
>
> Yeah, I essentially got lead to doing the idea of multiple simultaneous BFS, because in Day 6, I did the same.  There is was from multiple starting points, and here it was from the same point in different directions.  
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1sm1gdg/2018_day_15_in_review_beverage_bandits/oghz2oc/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oghz2oc)</sub>

> **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Apr 16, 2026, 16:32 UTC
>
> Making the BFS as fast as possible is important.  With a bit of effort, I managed to cut my m4 runtime from 6.3s down to 4.4s by reworking my BFS code to check a generation counter in pre-existing memory (each BFS increments the generation counter, and a square is only worth visiting if its generation is less than the current count), rather than repeatedly tearing down the memory after each search and building up the next search from scratch.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1sm1gdg/2018_day_15_in_review_beverage_bandits/ogjs794/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ogjs794)</sub>
>
> > **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · May 4, 2026, 13:24 UTC
> >
> > Another tweak to how I sort into reading order and then iterate over that sorted list got me down to 3.5s execution.  Interestingly, since m4 does not have native sort, I was able to experiment with three different ways to sort an indirection array, where later rounds have fewer elements in the array to sort.  Tracing m4 output, my solution performed 352 sorts across the various rounds, where most of the sorts started from a list that was already nearly sorted (130 sorts of 30 units, 63 sorts of 28 units, all the way down to 1 sort of 12 units and 3 sorts of 11 units).  A naive O(n\^2) bubble sort accumulated 49.7M parse effort across 1.6 million macro expansions (including 119833 comparisons but only 6450 swaps) for those sorts; a \~O(n log n) quicksort with a pivot on the median array index (since the input was usually nearly sorted) took 13.6M parse effort across 470k macros, including 45944 comparisons and 24482 swaps (more often swapping the median out and back into range, rather than shifting elements across the chosen pivot); and a O(n) 2-level radix sort on base-32 digits (aka the row and column of each unit) took 9.7M parse effort across 294k macros (18341 assignments into buckets, and 9126 array elements collected).  M4's overhead in implementing quicksort may not be as obvious in other languages, but I was impressed that radix sort held up well here.
> >
> > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1sm1gdg/2018_day_15_in_review_beverage_bandits/ojv20b8/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ojv20b8)</sub>

---

**[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Apr 15, 2026, 13:26 UTC

I enjoyed this one. My primary goal for [my solution](https://github.com/codewhippet/AdventOfCodeWhippet-Public/blob/main/AoC2018/Puzzle15.cpp) was readability, but I also wanted to play around with some ideas on code layout.

Maintaining state, especially in a multi-step process, is one area that typically gets messy and buggy pretty quickly. People either shove the state onto the entities which, as you've pointed out, ends up being a massive source of bugs; or you end up with an absolute mess of function parameters as each step needs more information from the overall context of the process.

For well-written self-contained async tasks going into a task queue the situation is often better because you've got an object that represents the actual process, so data can be parceled up as belonging to that process. But you don't see it often for synchronous, procedural processes. I added in a Turn type as the context for a turn currently in progress and I'm happy to see that it did produce pretty clean code where the structure of the logic doesn't get lost in the details.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1sm1gdg/2018_day_15_in_review_beverage_bandits/ogbog3z/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ogbog3z)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Apr 17, 2026, 06:07 UTC

My Rust code is relatively straightforward, using the lower two bits to remember the direction, so dist < 4 means attack. I wrote a fn do\_round() with the elf hit power as a parameter so that I could use it for both parts.

BTW, this snippet of parsing the input bytes and counting the types might be the most sneaky:

    if b | 2 == 'G' as u8 {
      counts[((b>>1)&1) as usize]
    +=
     1;
    }

I.e 5|2 = 7 and (G-E)>>1 turns that into a single Elf vs Goblin bit.

I just checked my Surface, it took 8ms for Part1 and 50 for Part2 since I did the Q&D solution, just wrapping the Part1 logic in a for hit in 4..=255 {} loop. A binary or maybe Fibonacci search would have found 17 (my answer) a bit faster I think!

3->6->12->24->18->15->16->17  (So 7 rounds instead of 14)

5->8->13->21->16->18->17  (6 rounds)

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1sm1gdg/2018_day_15_in_review_beverage_bandits/ognwnwt/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ognwnwt)</sub>
