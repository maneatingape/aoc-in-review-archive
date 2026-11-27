# \[2015 Day 18\] In Review (Like a GIF For Your Yard)

`Other`

It's probably for the best that restrictions were put in place in light displays after we weaponized them.

Today we get the first cellular automaton.  And fittingly, it's Conway's Game of Life.

For cellular automata I normally go one of two ways.  For something small and bounded, like this, I just go with a double buffer.  I use arrays with sentinels (fast access, no bounds checking).  With languages like Perl that wrap around (so that an index of -1 is the last item), you only need them on the right and bottom.  For this one, I actually went with a flat 1D array... you still only need one sentinel between rows (it's just that going left of the edge goes up a level as well), and the row at the end.  You could also do things like hash tables and use non-existent keys, default values, or exception handling for the sentinels... not as fast to access as arrays, but the same idea.  When you step to a neighbour of the cell and look up it's value, it responds correctly (typically "dead") when you go out of bounds, and you do not need to worry about checking the bounds.

The double buffer is just an array of two buffers (index 0 and 1).  Look over every cell in bounds... read from `buff[curr]`, write to `buff[!curr]`, and set `curr = !curr` to swap them at the end of the loop.  Everything is fast (to help make up for iterating over everything)... array access, no bounds checking, buffers allocated once, and swapping is fast.

And you can play with this further if you want.  Two orthogonally adjacent cells share 6 neighbours (when including themselves).  You can use that as a sliding window as you scan to avoid redoing overlapping neighbour counting work.

Double buffer and iterating over everything... it's simple to write, it's easy to get right (you are being meticulous), and for small constrained grids it does a good job.

If things are unbounded and sparse... then I switch to keeping a table of active cells (the ones that can change) with the details needed (alive/dead, number of neighbours) as the value.  This allows quickly cycling though only things that can change, the stuff you need is right there to handle the rules.  And if ends up alive, then you add it to the next iterations table (make it alive, it might be there already with a count) and broadcast it's aliveness to it's neighbours (adding +1 to their neighbours... the counting is reversed).  Which adds them to the table if needed (as dead, but beside at least 1 living neighbour).  This way you're only ever processing the cells that are relevant.  You're not even working a grid... you just need a function that can take a key (that identifies a cell) and turn it into a list of the neighbours' keys.  The geometry could be anything.  It's a bit overkill for this puzzle, but also, you'll note that for bounded cases, you now need to worry about that.

Cellular automata are one of the most fun things from recreational mathematics to play around with as someone learning to code.  They do have that trickiness that you do need to make sure you don't read values you've changed during that iteration.  It's a useful lesson about not stomping on buffers you're trying to read from.

⇧ **3** ⇩ (67% upvoted) · 💬 **3** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1qg0dw6/2015_day_18_in_review_like_a_gif_for_your_yard/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1qg0dw6>

---

**💬 Comments** (6 archived; Reddit counted 3) · Sort by: **Top**

---

**[u/Boojum](https://www.reddit.com/user/Boojum/)** · Jan 18, 2026, 10:15 UTC

Looking back at my solution here, I can see that way back in the early days when I did this I ended up going with the double-buffered 2D array.  My solution was way longer than the fairly terse that I'd like write for it today.

These days, I almost always end up defaulting to the sparse table (or set) of active cells, keyed on the coordinates.  The scatter approach that you mention is interesting, but I prefer the gather approach.  In Python, it's easy enough to just sum things up over a generator comprehension.  And `dict.get()` which takes a default value to return for a dict lookup if the key doesn't exist makes it trivial for that gather to handle inactive or out-of-bound cells.  (Or I could use a `defaultdict` and set the default value for missing keys on dict creation.)

Part of my preference for gather is that I find that I often don't have to worry as much about maintaining invariants correctly.  For example, for Part 2 here, on each iteration with a scatter I might have to keep track of whether the corners were already on or not so that I turn them on and scatter the liveness - but only if they weren't already on!  Whereas with the gather, I just unconditionally set them on at the end of each iteration, and the gather counts them like any other cell since the summation is done as late as possible.  Gathers just feel harder to misuse, and like they just stand up better to the inevitable Part 2 twist.

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1qg0dw6/2015_day_18_in_review_like_a_gif_for_your_yard/o09oq2t/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o09oq2t)</sub>

---

**[u/ednl](https://www.reddit.com/user/ednl/)** · Jan 18, 2026, 10:27 UTC

I solved this in Python with [`convolve2d`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.signal.convolve2d.html) from scipy.signal which makes for a very neat solution of just a few lines. Not slow either, whole program runs in about 40-45 ms EXCEPT FOR THE IMPORT which takes about 650 ms, wow.

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1qg0dw6/2015_day_18_in_review_like_a_gif_for_your_yard/o09q27z/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o09q27z)</sub>

> **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Jan 18, 2026, 11:12 UTC
>
> It doesn't surprise me that a convolution engine would be quick.  It's probably got a compiled library on the backend.  And convolutions should be taking advantage of all the overlaps.  Definitely a good tool for the job.  But yeah, what's up with that import time?
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1qg0dw6/2015_day_18_in_review_like_a_gif_for_your_yard/o09v0na/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o09v0na)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jan 19, 2026, 20:52 UTC

I've tackled these types of puzzles differently over the years.  In 2017, when I first solved this one in bash, I did a double-buffer over a grid of 10,000 variables; runtime 32s for part 1 or part 2 in isolation (or about 500ms per generation).  When I ported it to m4 in 2021, I don't know what possessed me to try it, but I used a grid of 17\*102 integers (packing 6 cells per 32-bit integer, in the locations 0x0fff\_fff0, with each cell occupying 4 bits, and including boundaries for 102x102 cells while only traversing over the middle 100x100).  By doing that, I could compute the neighbor counts for 6 cells in parallel with just 9 integer lookups (grid\[curr\] + (grid\[curr-1\]>>24) +  (grid\[curr+1\]<<24) repeated across three rows (1.5 lookup per cell is a lot better than 8 lookup per cell); and with care, it can even be done in a rolling manner (down to 3 integer lookups per 6 cell counts computed, by subtracting off the row going out of scope before adding in the next row coming into scope).  With some effort back then, I got that down to 3.2 seconds for both parts (or about 16ms per generation).  All-told, I traced 1.03 million eval and 682k define calls in m4 (whereas updating every point in a bare grid on every iteration would be at least 10,000\*100\*2 or 2 million defines).

At this point, I'm still interested in coding up a more typical style for comparing speed and legibility differences between the approaches.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1qg0dw6/2015_day_18_in_review_like_a_gif_for_your_yard/o0jmu94/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o0jmu94)</sub>

> **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jan 19, 2026, 22:47 UTC
>
> [https://binary-banter.github.io/game-of-life/](https://binary-banter.github.io/game-of-life/) is fun reading
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1qg0dw6/2015_day_18_in_review_like_a_gif_for_your_yard/o0kadtu/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o0kadtu)</sub>

> **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jan 21, 2026, 21:57 UTC
>
> Another day, [another implementation](https://repo.or.cz/aoc_eblake.git/commitdiff/c55506b003c7a08f302a00d633fb4f232c155b0f).  This time, I packed 31 cells to an int, for a 4x100 grid (well, 6x102 including my boundary rows for fewer conditionals.  Whereas I was averaging 7 reads, 3 eval, and 2 writes per 6 cells in my cell-per-nibble variation, the new code averages 9 reads, 17 eval, and 1 write per 31 cells (more like per 25 cells, given that one column has only 7 cells; a language with 64-bit math can do even better with just two integers per row, or compile to use SIMD for an entire row at once).  Less work means faster execution: I went from 3.3s down to 2.1s.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1qg0dw6/2015_day_18_in_review_like_a_gif_for_your_yard/o0xpmze/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o0xpmze)</sub>
