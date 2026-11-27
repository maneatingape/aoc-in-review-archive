# \[2021 Day 6\] In Review (Lanternfish)

`Other`

Still following the bottom (which is sloping down now), we run into a group of lanternfish, and wonder about their numbers and spawning.  And so we get to the famous trope-namer puzzle.

It's not the first of the "Lanternfish" puzzles, but it is the simplest and so more people understand what its about.  Which is that you bunch of things you want to count, where they and their offspring stay independent of the others while following rules to move them from state to state(s).  And so can just track the numbers at each state, and move them all together to their targets.

And you could do that here.  But the states are times in the lanternfish breeding cycle (and the input provides a list of them with times of 1-5).  So they just decrease until they hit zero, which splits to time 6 and 8 (the back).  Which is like they're queuing up.  And so, you can just use a queue to move the front to the back to handle almost all the phase transitions (except the split to time 6).  In Smalltalk, that can be:

    80 timesRepeat: [fish addLast: (fish removeFirst); at: 7 inc: (fish last)].

Time is 7 for the split because base-1 indexing.  And note the use of a cool feature of Smalltalk... the cascade.  Smalltalk's syntax is all about passing messages, and `;` allows you to send additional messages to the same receiver.

Of course, another way to do this queue is with a ring buffer.  There, moving things from head to tail is done just by incrementing the head:

    $fish[($head + 7) % 9] += $fish[$head++ % 9]  foreach (1 .. 80);

All of which really suggests that there's closed form solutions to find.  First we create a matrix for taking a column vector of a state to the next state:

    my @matrix = (
        [0, 1, 0, 0, 0, 0, 0, 0, 0],
        [0, 0, 1, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 1, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 1, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 1, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 1, 0, 0],
        [1, 0, 0, 0, 0, 0, 0, 1, 0],
        [0, 0, 0, 0, 0, 0, 0, 0, 1],
        [1, 0, 0, 0, 0, 0, 0, 0, 0]
    );

Then I wrote a quick matrix multiplier, and a divide and conquer power calculator using that to get the 80th (and 256th) powers:

    # Part 1 Matrix:
    [252,20,210,37,120,84,45,126,11]
    [56,252,20,210,37,120,84,45,126]
    [210,56,252,20,210,37,120,84,45]
    [165,210,56,252,20,210,37,120,84]
    [121,165,210,56,252,20,210,37,120]
    [330,121,165,210,56,252,20,210,37]
    [57,330,121,165,210,56,252,20,210]
    [210,37,120,84,45,126,11,126,9]
    [20,210,37,120,84,45,126,11,126]

And you can just multiply that with the stating state for the answer.  But it's all constants, so we can simplify further.  The values that apply to a particular end value are all from the same column, and so we just need the column sums:

    [1421,1401,1191,1154,1034,950,905,779,768]

The dot product of that with the starting vector is the answer.  But we can go further, because 4 of the starting values are guaranteed 0:

    say "Part 1: ", 1401 * $fish[1] + 1191 * $fish[2] + 1154 * $fish[3] + 1034 * $fish[4] + 950 * $fish[5];

    say "Part 2: ", 6206821033 * $fish[1] + 5617089148 * $fish[2] + 5217223242 * $fish[3] + 4726100874 * $fish[4] + 4368232009 * $fish[5];

There you go, closed solutions for the specific values we want.  For a quick approximate value from just the total number of starting fish, `fish_n = fish_0 * 5.3864 * 1.091 ^ n` is an interpolation of the growth curve.

And so an iconic problem that well deserves its status.

⇧ **7** ⇩ (89% upvoted) · 💬 **12** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1uomdlo/2021_day_6_in_review_lanternfish/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1uomdlo>

---

**💬 Comments** (12 archived) · Sort by: **Top**

---

**[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Jul 6, 2026, 08:28 UTC

I'd seen that it was a regular meme on this sub before I did this one, so I was expecting an absolute nightmare. In the end I think I was relatively well prepared for this one. Still quite pleased with the neat population update, even if it can't compete with the closed form solution:

        for (int day = 0; day < days; day++)
        {
            Population newPopulation;
            newPopulation.Timers[8] = lanternfishTotals.Timers[0];
            newPopulation.Timers[7] = lanternfishTotals.Timers[8];
            newPopulation.Timers[6] = lanternfishTotals.Timers[7] + lanternfishTotals.Timers[0];
            newPopulation.Timers[5] = lanternfishTotals.Timers[6];
            newPopulation.Timers[4] = lanternfishTotals.Timers[5];
            newPopulation.Timers[3] = lanternfishTotals.Timers[4];
            newPopulation.Timers[2] = lanternfishTotals.Timers[3];
            newPopulation.Timers[1] = lanternfishTotals.Timers[2];
            newPopulation.Timers[0] = lanternfishTotals.Timers[1];
            lanternfishTotals = newPopulation;
        }

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1uomdlo/2021_day_6_in_review_lanternfish/ovuco8i/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ovuco8i)</sub>

> **[u/ednl](https://www.reddit.com/user/ednl/)** · Jul 6, 2026, 10:29 UTC
>
> That's *almost* the closed form solution! It's one matrix multiplication, the only step missing is pre-calculating the 80th/256th power.
>
> Alternatively, it's a queue with full rotation of the data. I implemented the queue with implicit rotation. The only element that changes is 6, or 7 if you sum index 7+0 first, and where that is shifts by one every step. So,
>
>     #define CYCLE 7
>     #define DELAY 2
>     #define LIFE (CYCLE + DELAY)
>     int day = 0, i = 0, j = CYCLE;
>     for (; day < DAYS1; ++day)
>         age[j++ % LIFE] += age[i++ % LIFE];
>     // [print sum]
>     for (; day < DAYS2; ++day)
>         age[j++ % LIFE] += age[i++ % LIFE];
>     // [print sum]
>
> What's faster depends on how fast mod and cache are. Maybe your version could be faster by saving index 0, memmoving the rest down, inserting 0 at the top and adding to 6. Or maybe that's already what the compiler does.
>
> <sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1uomdlo/2021_day_6_in_review_lanternfish/ovuqvof/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ovuqvof)</sub>
>
> > **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jul 6, 2026, 12:33 UTC
> >
> > I just tested on maneatingape's repository: switching from runtime to compile-time computation of the generational impact more than halved the runtime, from 750ns down to 310ns.  [https://github.com/maneatingape/advent-of-code-rust/pull/95](https://github.com/maneatingape/advent-of-code-rust/pull/95) Of course, with runtime numbers already that small, I won't be surprised if this patch gets closed without being applied.
> >
> > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1uomdlo/2021_day_6_in_review_lanternfish/ovv9rw2/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ovv9rw2)</sub>
> >
> > > **[u/ednl](https://www.reddit.com/user/ednl/)** · Jul 6, 2026, 12:57 UTC
> > >
> > > I saved another 0.06 µs (heh) by grabbing 8 bytes at a time, but that introduces another assumption about the input, namely that the file size is divisible by 8.
> > >
> > >     const char *const end = input + fread(input, 1, FSIZE, f);
> > >     for (const char *c = input; c != end; c += 8) {
> > >         uint64_t data;
> > >         memcpy(&data, c, 8);  // safe way instead of UB from pointer alignment
> > >         age[data       & 0xf]++;
> > >         age[data >> 16 & 0xf]++;
> > >         age[data >> 32 & 0xf]++;
> > >         age[data >> 48 & 0xf]++;
> > >     }
> > >
> > > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1uomdlo/2021_day_6_in_review_lanternfish/ovve0sr/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ovve0sr)</sub>
> > >
> > > > **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jul 6, 2026, 12:59 UTC
> > > >
> > > > All input files I've seen are 600 bytes in length (ie. 300 fish, 299 commas, and 1 newline). Your assumption appears safe.
> > > >
> > > > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1uomdlo/2021_day_6_in_review_lanternfish/ovveh5r/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ovveh5r)</sub>
>
> > **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Jul 6, 2026, 13:41 UTC
> >
> > Since I had the grow-only-array approach from [2018 Day 9](https://www.reddit.com/r/adventofcode/comments/1sgie4x/comment/ovehqqx/) fresh in my head, I gave that a go and it seems to work okay:
> >
> >         vector<int64_t> buffer(days + 9);
> >         for (size_t i = 0; i < 9; i++)
> >         {
> >             buffer[i] = /* starting values */
> >         }
> >     
> >         int64_t* head = &buffer[9];
> >         for (int day = 0; day < days; day++)
> >         {
> >             int64_t prev = head[-9];
> >             head[-2] += prev;
> >             *head++ = prev;
> >         }
> >
> > That'll be handy for me on Pico where %s are expensive.
> >
> > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1uomdlo/2021_day_6_in_review_lanternfish/ovvmn3s/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ovvmn3s)</sub>
> >
> > > **[u/ednl](https://www.reddit.com/user/ednl/)** · Jul 6, 2026, 14:33 UTC
> > >
> > > Ah yes, this size isn't an issue. I had this as non-mod alternative:
> > >
> > >     int day = 0, i = 0, j = CYCLE;
> > >     for (; day < DAYS1; ++day, ++i == LIFE && (i = 0), ++j == LIFE && (j = 0))
> > >         age[j] += age[i];
> > >
> > > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1uomdlo/2021_day_6_in_review_lanternfish/ovvxnpd/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ovvxnpd)</sub>

> **[u/fiddle\_n](https://www.reddit.com/user/fiddle_n/)** · Jul 6, 2026, 20:40 UTC
>
> On the meme/nightmare comment…
>
> The AoC puzzles that are of type “this is an exponentially growing problem and Part 2 is just Part 1 longer but if you do it naively you will be screwed” are usually not amongst the hardest, but they are amongst the memorable/memeable. And lanternfish is a Day 6 puzzle so it was exposed to much more people than these puzzles usually are.
>
> <sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1uomdlo/2021_day_6_in_review_lanternfish/ovybdja/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ovybdja)</sub>

> **[u/TheZigerionScammer](https://www.reddit.com/user/TheZigerionScammer/)** · Jul 7, 2026, 13:55 UTC
>
> It could have been a nightmare if you weren't prepared. I crashed my computer trying to solve part 2. That's one of the reasons it was so memorable.
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1uomdlo/2021_day_6_in_review_lanternfish/ow338ch/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ow338ch)</sub>

---

**[u/ednl](https://www.reddit.com/user/ednl/)** · Jul 7, 2026, 04:21 UTC

Inspired by [/u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/) manual loop unrolling, I made an unrolled version of my queue with implicit rotation which avoids any mod or boundary checks: https://github.com/ednl/adventofcode/blob/main/2021/06.c

I also calculated the sums of columns 1 to 5 of the 256th power of the state evolution matrix ([/u/musifter](https://www.reddit.com/user/musifter/) already gave the 80th) and used that as constants: https://github.com/ednl/adventofcode/blob/main/2021/06alt.c

Funnily enough the runtimes are not much different because they are dominated by parsing the file which is the same for both. The queue version with 256 additions is still a little slower than the closed form version with 10 multiplications and 8 additions. Times in nanoseconds:

         queue  closed
    Pi5    597     518
    M1     567     525
    M2     405     377

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1uomdlo/2021_day_6_in_review_lanternfish/ow0tw6s/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ow0tw6s)</sub>

> **[u/ednl](https://www.reddit.com/user/ednl/)** · Jul 7, 2026, 09:11 UTC
>
> By the way, I also tried to calculate the powers of the matrix inside the timed portion of the program because that felt fair, but it was way slower: about 1.2 µs. (I just used the naive N<sup>3</sup> algorithm.) In C, I see no way of doing this in compile time like e_blake showed in his pull request linked in another comment, so I just used the 2x 5 resulting numbers as constants (defines).
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1uomdlo/2021_day_6_in_review_lanternfish/ow1u2ia/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ow1u2ia)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jul 6, 2026, 10:58 UTC

When I first saw this, I was reminded of the 2015 day 10 recurrence relationship, where I had already written a matrix multiplication O(ln n) solution, so I immediately started with that approach. A 9x9 array is small enough that my answer to part 2, with only 8 matrix multiplies, took my m4 code only 160ms. But your idea of taking it one step further and collapsing the two matrices of interest into closed-form O(1) formulas was one I hadn't considered before today.

That said, 9x9 is so much smaller than day 14's 100x100 or 2015 day 10's 91x91. On those days, the coefficient of effort to compute O(ln n) matrix products becomes much more noticeable (my code uses the naive O(M<sup>3</sup>) matrix multiply for an MxM matrix, and not the current best-known algorithm discovered in 2023 of O(M<sup>2.371552</sup>) with its own set of complexity coefficients). So I also copied my later optimization from 2015 of treating a sparse matrix by just doing the full O(n) iterations with a much lower O(M) work per iteration to sum from old values to new rather than visiting all MxM entries of the matrix; and doing that here, the answer pops out much faster in just 40ms (ie. 256*9 beats 8*729). And even later I used the megathread observation that since only one of the 9 ages adds any population, you can use a circular array and modular indexing to only increment one value per iteration, for O(1) instead of O(M) work per iteration (m4 runtime down to 10ms).

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1uomdlo/2021_day_6_in_review_lanternfish/ovuuu2r/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ovuuu2r)</sub>
