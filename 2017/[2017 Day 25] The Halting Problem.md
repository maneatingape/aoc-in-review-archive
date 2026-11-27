# \[2017 Day 25\] In Review (The Halting Problem)

`Other`

And so, like always, we have twisty passages, leading to the core of the CPU.  Where we find that inside every CPU is a Turing machine (just a regular one this time).  Despite the fact that infinite amounts of tape are prohibitively expensive.

So the input is a text document describing in sentences a six state turning machine with two symbols (and no end state... so the answer to the halting problem for this one is "no").  Which is sufficiently large to be very chaotic... so I didn't assume more about the input than that.  Drawing out the machine in mine shows it's well connected, so I just spent the time mostly doing a nice parse of the input.  The input is in perfected ordered format, so you ignore everything and just grab what you need, but I did the state machine thing with regex matching lines that I grabbed and modified for self documenting.

For the machine, I decided to go with arrays for everything for everything to make it reasonably quick.  Because, when reading in a "Move" line I already wanted special case to immediately pre-process the "right" or "left" into +1/-1.  So why not turn "Continue" value into an array index instead of a letter, and have "Write" modify the value so that Perl thinks of it as number (not a possible string, which can slow things down).

My Turning machine runs on the tape from [-4, 6609]... but I gave it 20000, starting from 10000.  That's probably good for most inputs if not all.

And so we come to the end of 2017.  It has quite a few puzzles that I liked... for example, a VM with multiple processes, hexagonal grids, the recreational classic of Langston's Ant, an inverse CRT-type problem, a Lanternfish-type puzzle, and discrete physics.  Things that will come up again in different forms later.

⇧ **1** ⇩ (67% upvoted) · 💬 **3** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1s3773j/2017_day_25_in_review_the_halting_problem/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1s3773j>

---

**💬 Comments** (3 archived) · Sort by: **Top**

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Mar 25, 2026, 11:33 UTC

Several of the tapes I was able to scrape off the megathread were left-heavy (my own input ranged from -6000 to 50, so my initial offset of 10000 mattered to avoid out-of-bounds on my array), compared to yours being right-heavy. The tape patterns differed wildly, but at a high level, with only 6 states, they share a common theme - two states combine to move right through a sort of unary number (either preserving or inverting bits as it goes - but inverting a repeating 01 sequence acts like shifting the sequence by one position), two states combine to move left, and the remaining states control whether a new bit is appended at that end before reflecting the other direction. Very much a [Schlemiel the painter](https://www.joelonsoftware.com/2001/12/11/back-to-basics/) algorithm. If you print the state of the tape every time direction reverses, the printouts get further and further apart, with longer and longer sequences of 01 or 11 in between the endpoints where growth is happening.

This compresses well. Maneatingape's solution stores the tape in blocks of u128, and memoized the effect of starting in the middle of a block (offset 63) until moving either to the far left (reaching offset 127) or moving off the right (reaching offset 0), at which point the furthest 64 bits are saved on the left or right stack, the remaining bits are shifted by 64, new bits are pulled in from the stack in the other direction, and the process repeats with the center of the tape now at a new offset. Over the repetitive portions of the tape, this advances 64 steps per cache lookup; and at the ends where bits get appended or the direction reverses, it skips by even more steps. Overall, only a few hundred cache states end up being memoized. Much faster than writing one bit per array location.

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1s3773j/2017_day_25_in_review_the_halting_problem/ocdh2ll/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ocdh2ll)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Mar 25, 2026, 11:49 UTC

In terms of Turing machines, since this one has no halt state, it is not a Busy Beaver candidate. But it is interesting that BB5 was only proven last year, as a number larger than the atoms in the observable universe - thanks to the complexity inherent in a Collatz sequence on top of an Ackermann function. If today's machine could halt, since it has six states instead of five, we could still end up with an algorithm that approaches the (size-unknown but huge) BB6. Thank goodness we are only simulating the first few million steps.

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1s3773j/2017_day_25_in_review_the_halting_problem/ocdjden/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ocdjden)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Mar 25, 2026, 12:35 UTC

Thanks for these daily reviews, and a chance for me to revisit older solutions. I guess this post is as good as any to add my observation from m4 programming: 2017 is the ONLY year of Advent of Code where I did not need to pull out my math64.m4 library that implements 64-bit math on top of 32-bit primitives - all 25 problems in 2017 were solvable with just 32 bit math, with the two trickiest being days 15 and 18 (computing the remainder by 0x7fffffff - easier with a 64-bit intermediate, but quite tractable even without BigInt multiply or divide).  Every other year, I've had to whip out my bigint emulations for one or more days, with the highest proportion being 8 out of 12 days in 2025.

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1s3773j/2017_day_25_in_review_the_halting_problem/ocdqw6i/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ocdqw6i)</sub>
