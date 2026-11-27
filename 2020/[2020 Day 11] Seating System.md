# \[2020 Day 11\] In Review (Seating System)

`Other`

Having landed, we now find ourselves not far from the goal at the bottom of the map, it's just a short ferry ride away.  But we first need to wait for the ferry, and while doing that we decide to predict the best place to sit.

2020 was the year John Conway died.  He made contributions to many areas of mathematics, but is probably most famous for his contributions to recreational mathematics.  In particular cellular automata with the Game of Life.  And so I've always thought it a nice tribute that AoC in 2020 included multiple cellular automata, one of them with his name on it.

This one has a bit of a unique geometry... it looks like a grid, but the floor (`.`) squares never change, and so can be views as holes.  Making the actual geometry a lace-like graph.  For part 2, the geometry changes again by including connections over the holes... like the lace has had its holes darned.

Still, for my initial solution, I didn't do anything fancy.  Just treating it as a grid and double buffer passes over it.  The grid is finite and relatively small, and the number of iterations until it stabilizes is only in the 80-100 range.  So brute forcing is already pretty fast.

I did follow that up with adding a curses visualization to it.  Which reveals that the pattern stabilizes from the corners in, with a center blob that flashes.  And I remember seeing that and looking up the frequency rates for the [Bucha effect](https://en.wikipedia.org/wiki/Flicker_vertigo) and PSE, and increasing the delay.  In quickly added that note to my post, and later that day the mods made it clear that you should provide photosensitivity warnings for visualizations like this.  Flicker vertigo is something I am a bit susceptible to.

It wasn't until after the 2020 AoC that I did something a bit different.  And that was because all the automata encouraged me to make a Smalltalk class to generalize them.  And this space was a unique challenge compared to the others.  I did create the graph or "neighbour memo" to define the Space for both parts.  Normally just defining the the neighbours is enough for that class, but this one provided one additional wrinkle:  cells become alive with 0 neighbours.  And the algorithm that class I wrote uses makes the assumption that the frontier of active cells are around living cells (when a cell is declared live, it broadcasts that to the neighbours which then add one to their count of living neighbours and get made active).  So I needed to override a couple methods to rework what an active cell was.  Basically you want active cells to be defined as cells that haven't stabilized yet.

Cellular automatons are always a nice problem... they tend to be accessible and easy to code, even if your method is slow (this is part of why the Game of Life took off).  But they also allow for people that want to dig into optimizing them a lot of opportunity to try different things.

⇧ **3** ⇩ (100% upvoted) · 💬 **3** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1u2rus9/2020_day_11_in_review_seating_system/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1u2rus9>

---

**💬 Comments** (5 archived; Reddit counted 3) · Sort by: **Top**

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jun 11, 2026, 10:32 UTC

Both my solutions were around 80 generations to stabilize. I got faster performance by only considering live cells into the next generation - an empty seat is live if none of its seat neighbors are pinned full, and a full seat is live as long as it has at least the threshold (4 or 5, by problem part) neighboring seats still live. I tracked seats as two bits: live and occupied (4 states total, with state 0 shared by both unchanging floor tiles and pinned empty seats).

Unlike Game of Life days where SWAR operations on packed-bit representations can speed up the generations by doing parallel computations with bitwise math, the part 2 layout is not really set up for easy bit lanes. I did precompute the neighbor list for each seat (each seat stores the 8 neighbor addresses to read per generation) rather than crawling the grid to find neighbors on each generation. But with my 4 states, I did get a nice performance boost in m4 when I created a cache mapping from the 8-or-less-byte string of 1, 2, and 3 states of the neighbors (with 0 states omitted to share some common layouts) into the next state. Only 262 common neighbor layouts were encountered (out of 64k possible 8-byte strings in a 4-letter alphabet).

This was my first m4 solution of 2020 that is too computationally involved to complete in under a second, but I did get it down to 3 seconds this month compared to the 6 seconds it took back in 2020, now that I've had more experience optimizing runtime compared to when I first solved it.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1u2rus9/2020_day_11_in_review_seating_system/or0c9uk/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_or0c9uk)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Jun 12, 2026, 05:50 UTC

As I have mentioned before I have a soft spot for Game of Life style problems, so I started yesterday on an attempt to write a fast Rust version: I immediately decided to map the chair config into BORDER,EMPTY,CHAIR,TAKEN as a two-bit number, then I added a dirty flag and a neighbor count, while copying between two copies of the map.

Next I bit the bullet for part2 and added an array of 8 16-bit values to each cell, storing the index of all the neighbors.

Finally I separated processing into two stages, first checking all dirty cells and saving the address of those that actually changed, secondly going through that list and update all the neighbor counts.

However, since I'm still an order of magnitude (6 ms) slower than [u/maneatingape](https://www.reddit.com/user/maneatingape/) I have more insights to discover! 😄

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1u2rus9/2020_day_11_in_review_seating_system/or6e5mn/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_or6e5mn)</sub>

---

**[u/ednl](https://www.reddit.com/user/ednl/)** · Jun 11, 2026, 08:43 UTC

> the number of iterations until it stabilizes is only in the 80-100 range

You mean your answers to both parts were in that range? If so, that's quite a spread; mine were 2000-2500.

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1u2rus9/2020_day_11_in_review_seating_system/oqzzaa9/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oqzzaa9)</sub>

> **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Jun 11, 2026, 08:56 UTC
>
> That's where my answers are too.  Iterations is the number of generations you need to run to get there.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1u2rus9/2020_day_11_in_review_seating_system/or00rcm/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_or00rcm)</sub>
>
> > **[u/ednl](https://www.reddit.com/user/ednl/)** · Jun 11, 2026, 10:42 UTC
> >
> > Oh, ha. Yes, the answers are the number of seats, not the generations. I only looked at the number in my solution, not what it represented...
> >
> > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1u2rus9/2020_day_11_in_review_seating_system/or0dkrv/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_or0dkrv)</sub>
