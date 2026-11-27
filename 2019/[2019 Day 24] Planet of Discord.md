# \[2019 Day 24\] In Review (Planet of Discord)

`Other`

Landing on Eris (née Xena), we find it infested with bugs.  The fact Eris is 5x5 is not surprising.  Five is a sacred number in Discordianism.  And Eris is truly a planet of Discord, it made the IAU come up with a new definition for planet which changed the status of Pluto and Ceres.  I suppose there's also an element of irony in "5 by 5" in that a signal being strong and clear wouldn't help us... signal delay is why we need to deal with the problem ourselves.

And so we get a cellular automaton.  Part 1 is on an extra small grid... it's 25-bits, and you want the first repeat, and the answer is those bits in reverse at that point.  If you add sentinels then they need to be stripped, so I didn't for this one.  Other than that, I just went double buffer with a hash for finding the repeat.  Nice and simple.

Part 2 changed the geometry, and we're back to infinite recursive doughnoughts.  This complicates the neighbourhood.  But since there's only 24 different cells, it's easy to build a table of their neighbours... (y, x, depth), with depth being a delta (-1, 0, or 1) to add to the current depth, and y and x being direct indices.  That way all the special casing is done once at the start.  Not that that's crucial,  At 200 generations, things have only expanded 100 layers in each direction and there's only 24 cells per.   That's easy to just statically declare and do whatever type of automaton method you like, and still be reasonably fast.  So it's a pretty accessible problem for day 24.

I don't really have a lot to say about this one... I do like cellular automata, and the geometry is interesting for this one.  But I didn't really do anything special.  I do have a Smalltalk version in the directory that was done after 2020, which had a number of cellular automata that year and so I wrote a class to generalize the solutions.  That allows me to do this:

    auto := Automaton space:    (Eris load: input)
                      dieRule:  [ :neigh | neigh ~= 1 ]
                      liveRule: [ :neigh | (neigh = 1) | (neigh = 2) ].

    ('Part 2: %1' % {auto runTurns: 200}) displayNl.

The Eris class is a sub-class of the virtual class Space that requires its subclasses to define the geometry by supplying a `#neighbours:` method and load the input by sending `#setAlive:`.  And then Automaton will use that to track active cells and apply the rule blocks.  It's not necessarily the fastest... it just generalizes the problems to a simple interface.

⇧ **2** ⇩ (100% upvoted) · 💬 **3** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1tm9avr/2019_day_24_in_review_planet_of_discord/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1tm9avr>

---

**💬 Comments** (5 archived; Reddit counted 3) · Sort by: **Top**

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · May 24, 2026, 14:06 UTC

This one is small enough and with enough special cases that bit-at-a-time brute force is not bad. But I'm still interested in trying a SWAR solution, where all 25 bits at a level can be computed in parallel with bitwise operations

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tm9avr/2019_day_24_in_review_planet_of_discord/onltc9z/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_onltc9z)</sub>

> **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · May 25, 2026, 03:31 UTC
>
> Today, I had fun with m4's text-based equivalent of SWAR: translit(). I cut my runtime from 1.7s down to 360ms with this hand-written gem for computing all 25 bits in one translit, compared to my old code that had a 25-iteration loop of eval() over each bit in isolation.
>
>     define(`map1', `translit(`zA00BF`'zB0ACG`'zC0BDH`'zD0CEI`'zE0D0J(
>       )zFA0GK`'zGBFHL`'zHCGIM`'zIDHJN`'zJEI0O(
>       )zKF0LP`'zLGKMQ`'zMHLNR`'zNIMOS`'zOJN0T(
>       )zPK0QU`'zQLPRV`'zRMQSW`'zSNRTX`'zTOS0Y(
>       )zUP0V0`'zVQUW0`'zWRVX0`'zXSWY0`'zYTX00`'', 'dquote(ALPHA)`, `$1')')
>     # map2(outer, value, inner) -> value
>     define(`map2', `_$0(`$2', translit(``HLNRabcdefjkoptuvwxy'', 'dquote(
>       ALPHA`'alpha`')`, `$1.$3'))')
>     define(`_map2', `translit(`zAhlBF`'zBhACG`'zChBDH`'zDhCEI`'zEhDnJ(
>       )zFAlGK`'zGBFHL`'zHCGIabcde`'zIDHJN`'zJEInO(
>       )zKFlLP`'zLGKafkpuQ`0'zNIejotyOS`'zOJNnT(
>       )zPKlQU`'zQLPRV`'zRuvwxyQSW`'zSNRTX`'zTOSnY(
>       )zUPlVr`'zVQUWr`'zWRVXr`'zXSWYr`'zYTXnr`'',
>       'dquote(ALPHA`hlnrabcdefjkoptuvwxy')`, `$1.$2')')
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tm9avr/2019_day_24_in_review_planet_of_discord/onq16jl/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_onq16jl)</sub>

---

**[u/ednl](https://www.reddit.com/user/ednl/)** · May 25, 2026, 13:08 UTC

My fast evolve function in C for part 1:

    static u32 evolve(u32 prev)
    {
        const u32 U = prev >> DIM;               // row 6 (shifted in) was already zero
        const u32 D = prev << DIM & 0x01ffffe0;  // reset row 6 (and 1) = 0000 0001 1111 1111 1111 1111 1110 0000
        const u32 L = prev >> 1   & 0x00f7bdef;  // reset right column  = 0000 0000 1111 0111 1011 1101 1110 1111
        const u32 R = prev << 1   & 0x01ef7bde;  // reset left  column  = 0000 0001 1110 1111 0111 1011 1101 1110
        u32 next = 0, bit = 1;
        for (int i = 0; i < LEN; ++i, bit <<= 1) {
            const u32 nb = ((U & bit) + (D & bit) + (L & bit) + (R & bit)) >> i;
            if (nb == 1 || (nb == 2 && !(prev & bit)))
                next |= bit;
        }
        return next;
    }

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tm9avr/2019_day_24_in_review_planet_of_discord/ons429a/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ons429a)</sub>

> **[u/ednl](https://www.reddit.com/user/ednl/)** · May 26, 2026, 10:07 UTC
>
> Similarly for part 2:
>
>     static u32 evolve2(const u32 prev, const u32 outside, const u32 inside)
>     {
>         // Same as evolve1() but also reset centre location
>         const u32 U = prev >> DIM & 0x01ffefff;
>         const u32 D = prev << DIM & 0x01ffefe0;
>         const u32 L = prev >> 1   & 0x00f7adef;
>         const u32 R = prev << 1   & 0x01ef6bde;
>         const u32 add[INDICES] = {
>             [ZERO] = 0,
>             // Add outside to border rows/cols (udlr as seen from inside)
>             [OUT_U] = outside >>  7 & 1,  // above centre
>             [OUT_D] = outside >> 17 & 1,  // below centre
>             [OUT_L] = outside >> 11 & 1,  // left of centre
>             [OUT_R] = outside >> 13 & 1,  // right of centre
>             // Add inside to central locations (udlr as seen from outside)
>             [IN_U] = __builtin_popcount(inside & 0x01f00000U),  // bottom row = 0000 0001 1111 0000 0000 0000 0000 0000
>             [IN_D] = __builtin_popcount(inside & 0x0000001fU),  // top    row = 0000 0000 0000 0000 0000 0000 0001 1111
>             [IN_L] = __builtin_popcount(inside & 0x01084210U),  // right  col = 0000 0001 0000 1000 0100 0010 0001 0000
>             [IN_R] = __builtin_popcount(inside & 0x00108421U),  // left   col = 0000 0000 0001 0000 1000 0100 0010 0001
>         };
>         u32 next = 0;
>         for (u32 bit = 1, i = 0; i != LEN; bit <<= 1, ++i) {
>             const u32 nb = (((U & bit) + (D & bit) + (L & bit) + (R & bit)) >> i)
>                 + add[index[i][0]]
>                 + add[index[i][1]];
>             switch (nb) {
>                 case 2: if (!(prev & bit))
>                 case 1:     next |= bit;
>             }
>         }
>         return next;
>     }
>
> where `index[25][2]` are indexes into the `add` array as defined above: max 2 additional counts per bit, from outside or inside. Not as fast as I hoped. Part 1 was in the low microseconds but the whole program now runs in 1.07 ms on an Apple M4. [Source](https://github.com/ednl/adventofcode/blob/main/2019/24.c)
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tm9avr/2019_day_24_in_review_planet_of_discord/ony1e79/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ony1e79)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · May 27, 2026, 20:58 UTC

This one I only solved in Perl, using a array of strings for part1, then I converted to using a bitmap per layer in part2, with bitslice operations and table lookups.

Fairly slow due to lots & lots of substr() operations, nearly a second to solve both parts.

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tm9avr/2019_day_24_in_review_planet_of_discord/oo8y7o3/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oo8y7o3)</sub>
