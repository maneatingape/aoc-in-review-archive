# \[2017 Day 6\] In Review (Memory Reallocation)

`Other`

Today we're helping a debugger with that classic problem of infinite loop detection.

The input is a list of 16 numbers representing the number of blocks in the memory banks.  Each cycle the largest gets redistributed around in order, leaving that bank empty.  At least for the input.  In the test case there's 4 banks and a 7 so things go around multiple times (putting some stuff back).  This never happens in my actual input (a case of the test testing more than the input requires)... the max value in the initial state is 14, and no bank ever has more than 15 (so never more than 4 bits).  Not that I bothered to use that fact.  I took divmod and distributed the 0s for the div with the 1s for the mod.  I used a hash (of the numbers joined together) for detection and stored the time for part 1 (because that's a natural thing to do... it might be interesting, it might be useful for debugging or something).  So when part 2 came along it was just adding one line to output the difference.  It was useful.

The thing runs so fast that I've never really looked looked at.  So I finally decided to look at the pattern at least... and yeah, given that we're going to be splitting something that's almost the number of banks each time (but not more)... you see the wavy pattern you'd expect.  A somewhat decreasing sequence (there's some entropy from the initial state that smooths out a bit, but is still a bit there when we get our loop) that's shifting to the right and rotating around until eventually it hits a duplicate state.

So for a beginner the lesson will be the loop detection here.  The actual generation isn't intensive or complicated at all.

⇧ **1** ⇩ (67% upvoted) · 💬 **9** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1rm7hm7/2017_day_6_in_review_memory_reallocation/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1rm7hm7>

---

**💬 Comments** (10 archived; Reddit counted 9) · Sort by: **Top**

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Mar 6, 2026, 11:16 UTC

Some of the input files DO reach 16 or even 17 blocks in a bank. A solution that was hard-coded to only handle a max of 15 is not universal. https://github.com/maneatingape/advent-of-code-rust/pull/48 , https://www.reddit.com/r/adventofcode/comments/7hvtoq/comment/dquaosl/

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1rm7hm7/2017_day_6_in_review_memory_reallocation/o8y47at/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o8y47at)</sub>

> **[u/ednl](https://www.reddit.com/user/ednl/)** · Mar 6, 2026, 11:24 UTC
>
> Yep, like mine. That torpedoed my idea of using a u64 of 16x 4 bits to represent the state.
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1rm7hm7/2017_day_6_in_review_memory_reallocation/o8y543s/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o8y543s)</sub>
>
> > **[u/maneatingape](https://www.reddit.com/user/maneatingape/)** · Mar 6, 2026, 12:24 UTC
> >
> > [u/e\_blake](https://www.reddit.com/user/e_blake/) implemented a clever workaround, the greater than 15 cases only happens a handful of times (~20) so you can handle it with a slower but general algorithm, then use bit packing for the other 99% of cases.
> >
> > <sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1rm7hm7/2017_day_6_in_review_memory_reallocation/o8yczs7/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o8yczs7)</sub>
>
> > **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Mar 6, 2026, 12:30 UTC
> >
> > You can still use u64 for cycle detection - you just have to manually skip past the problem states that can't be hashed. In my scraping of the megathread, every leaked input pattern I found which hit 16 or 17 did so only a few times before iteration 200 as the initial entropy smoothed out, and were back to max 15 within 2 cycles of each anomaly; meanwhile no input files appeared to repeat cycles until after 1000, where every cycle in the loop avoids overflow. So the end solution that I helped maneatingape land on still sticks with a u64 state encoding for speed over the bulk of the problem.
> >
> > <sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1rm7hm7/2017_day_6_in_review_memory_reallocation/o8ydw8q/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o8ydw8q)</sub>
> >
> > > **[u/ednl](https://www.reddit.com/user/ednl/)** · Mar 6, 2026, 14:46 UTC
> > >
> > > Cycle, bank, blocks for every block>15 in my sequence:
> > >
> > >     2 5 16
> > >     3 7 17
> > >     15 13 16
> > >     16 14 17
> > >     31 13 16
> > >     32 14 16
> > >     47 13 16
> > >     63 13 16
> > >     79 13 16
> > >     95 13 16
> > >
> > > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1rm7hm7/2017_day_6_in_review_memory_reallocation/o8z1sg2/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o8z1sg2)</sub>
> > >
> > > > **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Mar 7, 2026, 07:27 UTC
> > > >
> > > > For my input the first repetition was at just over 5000, and the cycle was just over 1000.
> > > >
> > > > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1rm7hm7/2017_day_6_in_review_memory_reallocation/o93ys9r/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o93ys9r)</sub>
> > > >
> > > > > **[u/ednl](https://www.reddit.com/user/ednl/)** · Mar 7, 2026, 08:16 UTC
> > > > >
> > > > > Quite a difference.
> > > > >
> > > > > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1rm7hm7/2017_day_6_in_review_memory_reallocation/o94409r/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o94409r)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Mar 6, 2026, 12:42 UTC

This is one of the earliest problems with loop detection. It is worth remembering that there are several algorithms for it - hashing is one but requires more storage; two others are Brent's and Floyd's that both work by running and comparing two iterators, using O(1) storage but requiring up to 3x more overall computations of next states. Depending on the size of the cycle, the cost of computing next states, the ease (or lack thereof) of hashing in your language, and the cost of storing states, it can be worthwhile exploring alternative loop-detection algorithms. For this problem, I used Floyd's for my C solution, but hashing for my m4 solution.

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1rm7hm7/2017_day_6_in_review_memory_reallocation/o8yfpr4/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o8yfpr4)</sub>

> **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Mar 7, 2026, 07:23 UTC
>
> Yeah, it is good to remember that.  There have been loop detection problems that are one-to-one and onto reversible mappings.  In which case you don't need a hash because the repeat can only happen on the initial state (there's no way to merge onto the path).
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1rm7hm7/2017_day_6_in_review_memory_reallocation/o93ycn4/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o93ycn4)</sub>

---

**[u/ednl](https://www.reddit.com/user/ednl/)** · Mar 10, 2026, 19:26 UTC

I finally made a [version](https://github.com/ednl/adventofcode/blob/main/2017/06.c) that uses one 16x 4 = 64 bit number to represent the full state, but only after doing more than 94 iterations (last one for my input where blocks>15). The redistribution function for that is now:

    static u64 next(const u64 x)
    {
        u64 tmp = x;
        u32 kmax = 0, vmax = 0;
        for (u32 i = 0; tmp; i++, tmp >>= 4) {
            const u32 nib = tmp & 15;
            if (nib > vmax) {
                vmax = nib;
                kmax = i;
            }
        }
        return (x + addafter[kmax][vmax]) & resetnib[kmax];
    }

where `resetnib[]` is an array with 16 masks to reset nibbles 0-15 (e.g. the first one is `0xfffffffffffffff0`) and `addafter[][]` is a 2D array with 16x16 numbers to add 1 to the right nibbles e.g. if the max value is 9 at nibble 1 then `addafter[1][9]` is `0x0000011111111100` for adding 1 to all nibbles 2-10. [pre-generated arrays](https://github.com/ednl/adventofcode/blob/main/2017/06.h)

I wonder if there is a faster way to determine the max value and its index. This is the best I could do.

Runs in 140 µs on an M4, 429 µs on a RPi5. Not super great but my answers were very high: about 14000 and 2800. I kinda cheated by predetermining the settle period so I could switch early to the faster state calculation, and by not checking for cycles until after the 10,000th iteration. Floyd's and Brent's gave the same time because the cycle comes so quickly after that. Without cheating, i.e. checking from the start, Brent's was about 25-33% faster, pretty significant.

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1rm7hm7/2017_day_6_in_review_memory_reallocation/o9q06go/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o9q06go)</sub>
