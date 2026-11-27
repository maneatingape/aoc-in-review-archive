# \[2017 Day 22\] In Review (Sporifica Virus)

`Other`

Today we run into an infinite grid computing cluster infected with a virus.  Or rather [turmites](https://en.wikipedia.org/wiki/Turmite).

And part 1 is the classic one of [Langton's Ant](https://en.wikipedia.org/wiki/Langton%27s_ant).  These are 2D Turing machines which lends itself to chaotic behaviour.  The input is a 25x25 starting array in the middle of our infinite grid.  And you can naturally load that in a hash table for an infinite grid, but you can also throw it in the middle of an large array for faster access (but you might overflow the bounds).  But Langston's Ant (for anyone that's coded it or seen a screen saver of it), makes a very twisty path... it's not going to wander too far, too quickly.  But for part 1, speed isn't really something you need... it's only 10,000 iterations.

Another thing to note is that we don't want a count of infected cells at the end, but the number of cells that get infected.  A cell might become uninfected or re-infected and count again.  It is not the usual question for these things.  But it's easily tracked.

Part 2 does a more complicated turmite... this one has 4 states.  And so, like I normally do when I'm working with state machines, I drew it out.  And eventually that found it's way into the code as a comment:

       Cycle:
    
              1  right   2
               #  --->  F
    
               ^        |
       no turn |        |  180 turn
               |        v
    
               W  <---  .
              0          3
                  left

Because that explains what I discovered and how I implemented it.  Basically, the problem is pretty clear of that they make a 4 cycle.  But the turning rules are somewhat more obscured (probably by choice).  By drawing the diagram, it becomes more apparent... as you go around the cycle the turns also advance: R<sup>0</sup> , R<sup>1</sup> , R<sup>2</sup> , R<sup>3</sup> .  So given that I chose Weak as 0... this way I can have a direction list and just use modular arithmetic for the turning.  Much like how I just increment mod 4 for the state.

    $dir = ($dir + $Grid[$y][$x]) % 4;
    $Grid[$y][$x] = ($Grid[$y][$x] + 1) % 4;

Everything nice and simple, and we increment the counter when infected... which is state 1 (thank you diagram).

And this does a reasonable job in Perl of doing 10 million iterations.  But with a hash that takes like 10 seconds, and changing it to a buffered array got that to 5.  And a 200 buffer is enough for my input, but I still made it 250 for added safety (it's out at the border near the end... a 190 comes up short).

And so we get another puzzle that's a classic recreational math/programming thing.  It was still fun to write a quick Langston's Ant decades after I first wrote one.

⇧ **1** ⇩ (67% upvoted) · 💬 **2** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1s0ir7u/2017_day_22_in_review_sporifica_virus/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1s0ir7u>

---

**💬 Comments** (2 archived) · Sort by: **Top**

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Mar 22, 2026, 11:27 UTC

My input file wandered as far as 242 steps away; starting at 240,240 of an array 480x480 ran out of bounds, but starting at 250,250 of an array 500x500 ran fine. My original solution picked 500,500 out of 1000x1000, because it was easier to see the 2d coordinate while debugging even when flattening it into a 1d array index (moves become +-1  or +-1000).

10 million iterations takes a while in an interpreted language. Maneatingape came up with a way to get faster results: if you subdivide the grid into 2x2 blocks, then the state of a block takes 8 bits. You can enter a block from any of 8 (out of 16) orientations. So a cache of 8*256 entries can tell you the following information: what the block changes to (8 bits), where you are entering the next block (2 bits direction, 2 bits for the quadrant - or compress those 4 bits down to 3 for the 8 out of 16 orientations), how many steps to exit the block (4 bits: can be 0-8 for a 2x2 block), how many infections you caused (2 bits: can be 0-2 for a 2x2 block), and the array offset needed to get to the next block (store directly as 9 bits to move -250,  -1, 1, or 250 in a 250x250 block array mapping to a 500x500 space; or as 2 bits to an indirect lookup table). That fits in 32 bits, and 2k*4bytes is small enough to stay in L1 cache, so you can complete the puzzle in a mere 5 million cache lookups rather than 10 million single-step iterations (although some blocks advance as many as 8 steps, the average advance was about 2).

Even with that algorithmic speedup, my m4 solution still takes around 18 seconds (instead of 24) - there was more overhead per iteration of cache processing than for highly-optimized step-at-a-time. I got things down to 16s on m4 by further expanding the cache to cover 2x3 blocks (12 bits state, 0-4 infections, 0-12 steps, and 10 out of 24 orientations as entries - but still fits in 32 bits per cache entry). But in Rust, the larger cache overflowed L1 cache, so even though it dropped to 4.1 million iterations, it ran slower due to more memory contention.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1s0ir7u/2017_day_22_in_review_sporifica_virus/obtka5t/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_obtka5t)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Mar 22, 2026, 12:02 UTC

I find it interesting that researchers have demonstrated how to setup Langton's ant to emulate a universal Turing machine (using a LOT bigger initial state than our 25x25 grid). It is also fun to see the ant reappear in 2019 day 11 part 1 - but there the ant is hidden in your Intcode input.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1s0ir7u/2017_day_22_in_review_sporifica_virus/obtommx/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_obtommx)</sub>
