# \[2018 Day 18\] In Review (Settlers of The North Pole)

`Other`

Today we watch the Elves rapidly collecting lumber.  And so we get to do a cyclic cellular automaton.

These can produce pretty wavy patterns like those in a [BZ reaction](https://en.wikipedia.org/wiki/Belousov%E2%80%93Zhabotinsky_reaction).   And we start to see the pattern taking shape even in the example in the problem description.  It's also somewhat similar to [Wa-Tor](https://en.wikipedia.org/wiki/Wa-Tor)... trees expand into clearings, lumber yards will form a shell around their edge eating away at them until ultimately they starve themselves out and become clear.

And I really didn't anything particularly novel with this.  Just a simple double buffer.  And for cycle detection in part 2, I just hashed on the entire grid.  I also took the simpler option of not actually directly jumping to position 1 billion (it's nice to have a language that allows spacing in number literals like 1\_000\_000\_000, so it's easier to see they value in the code than in the description).  When I discover the cycle I just jump to that same spot just before 1 billion and do the last few iterations.  Typically for these I don't do that... I do the little extra work.  But the code on this one was clearly quickly done and has a lot of little inefficiencies.  It still runs in 4 seconds on old hardware, so I probably didn't feel like it needed any real improvement.  But I probably should add this one to the TODO, because it could be a lot better.

⇧ **3** ⇩ (100% upvoted) · 💬 **6** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1soubkt/2018_day_18_in_review_settlers_of_the_north_pole/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1soubkt>

---

**💬 Comments** (8 archived; Reddit counted 6) · Sort by: **Top**

---

**[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Apr 18, 2026, 21:04 UTC

Looking back at my original solution it looks like I just threw memory at the problem. It's a small enough area and a short enough cycle that I could throw all of the raw frames into a map until I got a duplicate. That takes \~500 steps for my input, so it's only just over 1Mb of memory and I get the benefit of just having what will be the 1,000,000,000th frame available in memory as soon as I know what the cycle length and offset is.

For the Pico I'm going to have to store MD5s of the frames and simulate up to the correct cycle offset. Although given how slow MD5s are proving to be on the RP2040, I might see if there's a faster hash that's still collision-free on this puzzle.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1soubkt/2018_day_18_in_review_settlers_of_the_north_pole/ogyq0oj/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ogyq0oj)</sub>

> **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Apr 18, 2026, 21:21 UTC
>
> No need to store hashes if you use one of the other cycle finding algorithms, such as Floyd's tortoise/hare. It requires running more steps (roughly 1500 iterations for the hare to detect around cycle 1000 that the tortoise matched around 500), but then you only need memory to store two copies of the grid (5000 bytes).
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1soubkt/2018_day_18_in_review_settlers_of_the_north_pole/ogyt5zq/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ogyt5zq)</sub>
>
> > **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Apr 18, 2026, 22:26 UTC
> >
> > I've never really given the tortoise and hare algorithm a proper go before now, I think I might see how it compares on this one. I have a suspicion that the frame buffer compare might not be the fastest; skimming through the map of unique states earlier there were a lot of frames with the same or similar first rows so the equality testing might be a bottleneck.
> >
> >
> > Well, maybe not a bottleneck compared to MD5, but I'll be giving lookup3 a try as well.
> >
> > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1soubkt/2018_day_18_in_review_settlers_of_the_north_pole/ogz53ru/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ogz53ru)</sub>
> >
> > > **[u/ednl](https://www.reddit.com/user/ednl/)** · Apr 18, 2026, 23:04 UTC
> > >
> > > I used the review of 2017/6 https://www.reddit.com/r/adventofcode/comments/1rm7hm7/2017_day_6_in_review_memory_reallocation/ to also finally look into proper cycle detection. This is what I made, more or less straight from Wikipedia: https://github.com/ednl/adventofcode/blob/main/2017/06.c
> > >
> > > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1soubkt/2018_day_18_in_review_settlers_of_the_north_pole/ogzbqi0/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ogzbqi0)</sub>
>
> > **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Jul 31, 2026, 22:06 UTC
> >
> > An update you might find interesting now that I've finally started in on this one:
> >
> > The full Floyd algorithm, for my input, requires \~2,400 updates to find the cycle length and cycle start, plus another \~20 updates to find the target state.
> >
> > Running just the first collision finding part of Floyd takes \~1,400 updates, plus another \~160 updates to find the target state.
> >
> > The full Brent algorithm requires \~1,500 updates to find the cycle length and cycle start, plus another \~20 updates to find the target state.
> >
> > The first part of Brent's, just finding the first collision, takes only \~510 updates, plus another \~15 updates to find the target state.
> >
> > I haven't done any timed runs yet, but it looks like Brent's is going to win hands down on my input, even with the additional \~9 buffer copies.  
> >
> > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1soubkt/2018_day_18_in_review_settlers_of_the_north_pole/p0ymvq8/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p0ymvq8)</sub>

> **[u/ednl](https://www.reddit.com/user/ednl/)** · Apr 18, 2026, 23:00 UTC
>
> This worked for me:
>
>     int sum[3] = {0};
>     for (int i = 1; i <= N; ++i)
>         for (int j = 1; j <= N; ++j)
>             sum[area[i][j]]++;
>     return sum[TREE] * sum[YARD];
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1soubkt/2018_day_18_in_review_settlers_of_the_north_pole/ogzayzp/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ogzayzp)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Apr 18, 2026, 11:10 UTC

This one was interesting to me for seeing how far I can abuse m4 macro names as a hash table, for the cycle detection. Instead of trying to reduce things down to an integer, I created a 2501-byte macro name for each minute encountered (a common prefix letter then an integer for each grid point), expanding to the minute where it first appeared. GNU m4 had no problem with it, but in BSD m4, passing genname() as $1 to eval(now-$1) choked because the generated name was too long for the eval parser. But thankfully eval(now-defn(|`$1')) worked.

I still want to revisit this one to see if I can compute and store multiple bits in parallel for a speedup, rather than one macro per grid location.

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1soubkt/2018_day_18_in_review_settlers_of_the_north_pole/ogvm166/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ogvm166)</sub>

> **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jun 29, 2026, 11:58 UTC
>
> Bingo - storing the grid as 50 rows, then passing those to 50 translit() calls to splat out all windows of three adjacent cells to a sum-of-three computation to build up 50 columns one byte at a time, followed by passing all 50 columns to translit() calls to splat out all windows of three adjacent sum-of-three to build up 50 rows of next generation one byte at a time, ended up being much faster. I cut my runtime from 5.6s to 3.0s, with room for more speed if I can figure out a more efficient hash between rounds.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1soubkt/2018_day_18_in_review_settlers_of_the_north_pole/ouhj5dv/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ouhj5dv)</sub>
