# \[2023 Day 5\] In Review (If You Give A Seed A Fertilizer)

`Other`

Today we get the island with the gardener, who confirms the obvious... that Island Island is the water source.  The problem is that it needs sand to filter the water, and the source of that has stopped (welcome to the Grand Material Continuum).  There's a ferry leaving soon in that direction, but in the meantime we're asked to help with the food production by working out planting locations.

And so the input is multiple sections.  The first is a list of seeds (which will be treated as ranges in part 2), followed by a series of mapping tables.  The tables are given in the order.  The mappings in them are not.  Mappings are given by three numbers, the start of the destination, the start of the source, and the length of the range to map.   Not all source ranges are listed, and those that aren't are assumed to be identity mappings.  In my input, all the tables have a range that goes to 2<sup>32</sup> , except soil-to-fertilizer.  The mappings in the test don't go out that far... the maximum there appears to be 100 (which only 2 have explicit mappings for).

And that difference was really the whole of today's problem for me.  This is the part 2 that took the second longest amount of time for me in this year, and it was almost entirely in debugging the test case (and working it out by hand... probably with a bunch of time procrastinating and grumbling).  Because the missing ranges at the tails... they matter in the test, but the one in the input doesn't matter at all.  Same with the internal implicit identity mappings... if I remove all handling of these from my solution, the test blows up and returns nothing... but the input just smoothly gives the right answer.  And so the test case for this one is a much better test of the solution than the input (that's happened before, but this time was an extreme case of it).  In fact, with my Smalltalk solution... the test even caught an off-by-one in it that my actual input fails to.  The fact that I discovered that, after hours of getting the things perfectly correct, that I could gut my code into something completely wrong and still pass the input left a bit of a bad taste.  I can't help feeling that either the input should have been better, or the problem and test adjusted to match that simplicity.

Maybe I should have just brute forced it... sure it's 2 billion points and going to take a while, but I could have gone to bed early.

But I didn't, and ultimately even the correct solution isn't that complicated... I just had some bugs and it wasn't stuff I really cared for to begin with.  Part 1 was quickly done because you need to process single points... which can only ever involve one of the ranges, and then you're on to the next table.  And so for Smalltalk I could just this to the bottom to catch the identity maps:

    typeMap addLast: (Mapping new: '0 0 4294967296').

Mapping just being an subclass of Interval that adds a destination field.

For part 2 though, ranges can cross many ranges, and you don't want them to stumble on an additional different mapping.  And so I just processed the mapping tables to fill in the blanks and complete them.  Finding gaps in 32-bit tables is not a new thing in AoC.  After which I can take intersections of the ranges against those to get the subranges to map for the next step.  Process all the ranges through all the tables and then find the minimum.

This is not one of my favourite AoC problems.  It's not actually bad though... it's just feels like it could have been made better.  Some input might actually have tested and required working code, unlike mine.  Sure, getting the answer is all that's technically required, but I do like when that "proof of work" is more of a proof that things work.

⇧ **3** ⇩ (81% upvoted) · 💬 **7** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1w7syor/2023_day_5_in_review_if_you_give_a_seed_a/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1w7syor>

---

**💬 Comments** (7 archived) · Sort by: **Top**

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Sep 5, 2026, 19:08 UTC

I finished the sorted/single-stage merge Rust version, added an extra range (u32:MAX,u32MAX,0) as a guard after reading in and sorting each set of maps. Runtime is 8.1 us, so just like yesterday about twice as fast as the more general [u/maneatingape](https://www.reddit.com/user/maneatingape/) code.

PS. I did not check the Ape time until after I had finished my optimized Rust port. :-)

[https://github.com/TerjeWiigMathisen/aoc/blob/master/2023/day05/src/main.rs](https://github.com/TerjeWiigMathisen/aoc/blob/master/2023/day05/src/main.rs)

<sub>⇧ **5** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1w7syor/2023_day_5_in_review_if_you_give_a_seed_a/p80xhua/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p80xhua)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Sep 5, 2026, 07:41 UTC

I never noticed that the input was so easy, my code handles all unmapped inputs explicitly with a separate pass at the end of each remapping. For part2 I recognized the pattern needed, it reminded me of previous puzzles where we needed to discover overlaps and split along boundaries.

I just checked my personal times, I seem to have passed 1/3 of the people who submitted part1 before me, but while solving that part I had repurposed enough of part1 that the surviving code did not solve part1 anymore!

I had to re-implement that (still in Perl) yesterday, total runtime was 2ms, but while doing so I realized that I had left a lot of performance on the table:

a) Do both part1 and part2 at once, just with two different seed setups (or make part1 use part2 logic with range lengths of 1?), sort both.

b) Read in the next mapping (down to the next line ending in "map:"), re-arrange it to be (src, len, dst) and save as a vector, then sort it by src.

c) Do a single merge pass: If the next input range is lower than the first map, pass it along as-is, if it overlaps split into multiple ranges on the boundary. The part1 input never needs splitting of course.

d) Sort the results

e) Repeat b, c, d until done.

This should be an order of magnitude faster than my current repeated loops across unsorted ranges and maps!

My guess is that the usual offenders here are already using more or less the same algorithm?

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1w7syor/2023_day_5_in_review_if_you_give_a_seed_a/p7xmb2g/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p7xmb2g)</sub>

> **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Sep 5, 2026, 08:29 UTC
>
> The one thing I was thinking of improving in a revisit is to merge the active ranges after each stage has done the slicing, but looking at Ape's solution it looks like the input is small enough that the fast choice is to just to keep processing all of the sliced ranges but use the simplest data structure possible.
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1w7syor/2023_day_5_in_review_if_you_give_a_seed_a/p7xru25/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p7xru25)</sub>
>
> > **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Sep 5, 2026, 08:58 UTC
> >
> > Nice to hear that I'm on the right track. :-)
> >
> > I never look at other solutions until I'm satisfied that my own code is pretty good.
> >
> > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1w7syor/2023_day_5_in_review_if_you_give_a_seed_a/p7xv17c/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p7xv17c)</sub>

> **[u/ednl](https://www.reddit.com/user/ednl/)** · Sep 5, 2026, 09:48 UTC
>
> Not me. This was an on-the-day solve and too much work the way I did it in C to think of something else, and I haven't revisited (except yesterday to exclude the file read from the timing).
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1w7syor/2023_day_5_in_review_if_you_give_a_seed_a/p7y0pwu/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p7y0pwu)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Sep 5, 2026, 11:53 UTC

This one cost me some mild hair-pulling. 2016 day 20 is a similar puzzle involving u32 ranges, but m4 lacks u32 (eval operates under i32 rules). My initial approach was to use my bigint library for 64-bit math cobbled together on top of m4 primitives, but that was slow (10x speed hit or more to break everything up into smaller chunks for every operation). Dealing with an artificial split in ranges that cross MAX_INT is better, but still a lot of bookkeeping. So the fastest approach is to take all input and subtract 0x80000000 so that < compares relative orders correctly, then once I have the smallest answer, add 0x80000000 back before printing. And that worked great on GNU m4 - runtime under 50ms.

Except that BSD m4 had a bug (since fixed, because I reported it) - it printed a garbage value for any eval() that computes 0x80000000 (hint: when using -val to convert a negative to positive before printing in C, you should assign the result to an unsigned variable; BSD had used a signed variable, which meant INT_MIN would trigger a read out of bounds when indexing `array[var%10]`, since it is the one value where -val is still negative). And since this puzzle has ranges that start at 0, AND ranges that end at UINT-MAX, can't just remap 0 to 1 up front without risking a broken mapping down the conversion chain. Also, BSD m4 outputs an overflow warning any time eval parses a positive integer that wraps around to negative result (the conversion is correct but the warning is annoying), so my initial parse still has to break the input tokens into two halves before using eval to add the scaled left half to the right. Getting the problem to work cleanly on BSD m4 took me longer than getting my stars; I ended up doing my range merge/splits on expressions rather than integers, where 0 was special-cased as the expression -(0x7ffffffff+1).

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1w7syor/2023_day_5_in_review_if_you_give_a_seed_a/p7yh4ny/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p7yh4ny)</sub>

---

**[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Sep 5, 2026, 11:30 UTC

Surprised no-one has done a GPU solve for this one, or maybe they did and I missed it. Initialising the driver and uploading the shaders would take longer than the reference time processing ranges on the CPU, but it would still be neat actually doing ~2 billion seeds in a few milliseconds.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1w7syor/2023_day_5_in_review_if_you_give_a_seed_a/p7ydogm/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p7ydogm)</sub>
