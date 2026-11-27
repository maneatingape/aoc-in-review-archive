# \[2020 Day 17\] In Review (Conway Cubes)

`Other`

While flying to our next destination, the North Pole MIBs contact us for help with one of their imaging satellites.  Namely the experimental energy source made up of "Conway Cubes".  And as the name suggests, what we're in for today is higher dimensional Game of Life (full tribute to Conway in effect).  First 3D and then 4D.  And the thing about adding dimensions is that you get exponentially more room for stuff.  Which leads to one of the paradoxes of SF stories... sometimes space is too full (always a convenient nearby star) and sometimes it's too empty (more stars fit in a 3D bubble than you'd think).

Compared to the previous automaton this year, this one is unbounded and doesn't have holes.  And the rules are the same as the Conway's Game of Life.  Just with more dimensions, but the input is just a 2D slice.  Which does mean that the spread of the cells into higher dimensions is going to be symmetrical (as shown very clearly in the examples).  And you can certainly use that.  It's in my TODO notes... but I haven't gotten around to it.   It would save a bunch of time.  It's just that my solutions are fast enough without it.  We're only asked for 6 generations.

On the day I just wrote the quick nested hash table version (you could do this in an array, as things can only expand 1 tile out per generation so you have a nice bounding box) for part 1 to see what part 2 was:

    foreach my $coord (keys %Grid) {
        my ($cz, $cy, $cx) = split( $;, $coord );
        my $neigh = 0;
        foreach my $z ($cz - 1 .. $cz + 1) {
            foreach my $y ($cy - 1 .. $cy + 1) {
                foreach my $x ($cx - 1 .. $cx + 1) {
                    $neigh++ if ($Grid{$z,$y,$x});
                }
            }
        }
        ...

Really ugly, I count the current cell and adjust the rule for living cells.  Doing the programmer efficient (simple and guaranteed to work) approach has a key benefit... visualizing and debugging stuff greater than 2D can be a bit of a pain.

Then I saw part 2, and wrapped a `$w` loop around that and made it `$Grid{$w,$z,$y,$x}`.  Which, on old hardware (even for 2020) ran in 5 seconds.  I know that I was trying to get to bed early that day (and the next) for some reason.  And I was happy to take the quick win and make a TODO.

I did revisit this with a Smalltalk version using the Automaton class I wrote.  But never got around to implementing that broadcast approach in Perl until now.  It's a nice and simple approach:

    for my $time (1 .. 6) {
        my %next;

        foreach my $cell (keys %active) {
            if ($Grid{$cell}) {
                $Grid{$cell} = 0  if ($active{$cell} < 2 or $active{$cell} > 3);
            } else {
                $Grid{$cell} = 1  if ($active{$cell} == 3);
            }

            if ($Grid{$cell} and $time < 6) {
                $next{$cell} //= 0;  # Make sure we count as active

                # Broadcast we're alive by incrementing neighbours
                my ($cz, $cy, $cx) = split( $;, $cell );
                $next{$cz + $_->[0], $cy + $_->[1], $cx + $_->[2]}++  foreach (@Neigh);
            }
        }

        %active = %next;
    }

It could still use some work, but it runs more than an order of magnitude faster (barely a pause after hitting enter, so not really demanding further attention).  Because the number of active cells is actually quite small.  Here's the number of active cells (living or adjacent to living) at the end of each iteration:

    [1] 2479
    [2] 5813
    [3] 11370
    [4] 16513
    [5] 28635
    [6] 0

The last iteration has none, because we don't need to track it for the last generation and can save that time.

Next up is handling the symmetries.  I just wanted a clean general version first.  But I don't have time for more today, so this one stays on the TODO list a little longer.

⇧ **3** ⇩ (100% upvoted) · 💬 **2** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1u81x3p/2020_day_17_in_review_conway_cubes/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1u81x3p>

---

**💬 Comments** (5 archived; Reddit counted 2) · Sort by: **Top**

---

**[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Sep 18, 2026, 15:11 UTC · edited Sep 18, 2026, 15:36 UTC

This one has taken the most debugging by an absolute mile for all of the 2020 solutions I've re-worked. My original solution used a std::map to keep track of active cells and also for the update step for active cells to push neighbour counts into surrounding cells. This worked fine on PC and was only \~25ms, but it used just over 2Mb of memory so it needed an overhaul.

I started off by channeling [u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/) : encode the 4D vectors into a single u32, packed into bytes and offset each element by 0x80 to preserve negatives. Pre-cached neighbour offsets are split into one value to add and one value to subtract (e.g. an offset of \[1, -1, 0, 0\] is carried out with += 0x01000000 and -= 0x00010000). That worked well for the active cells which peak to \~2,500 and so can be stored in a 4,096 element hash set. Double-buffered that's only 32kb, so well within limits.

The problems started when replacing the structure tracking neighbouring counts for inactive cells. It turns out that at peak we're processing \~27,000 neighbouring cells, only a tiny fraction of which ever become active. I tried doing without that structure, calculating the neighbour count of all neighbours directly in the update loop, but that was a significant performance hit. Exploring 80 neighbours for every 80 neighbours of an active cell adds up quite quickly.

Luckily the largest space the puzzle will process is a volume 22x22x15x15 and I could afford a single \~106kb buffer of bytes, using tightly packed indices to address into it.

At first I tried to preserve the negatives by adding in an offset to the existing co-ordinates before calculating the buffer index but that proved to be a pain in the neck to debug, so I ended up just offsetting the starting cells so that we never go below 0 on any axis. That worked, but it was a complete faff the get the conversion between the bit packed and tightly packed indices watertight; the code was way too complex.

Eventually I swapped everything over to tightly packed indices across the board, but that *also* took a lot of debugging thanks to \~2-3 stupid copy & paste typos. Final result is \~4ms for part 2 on PC, which I'm pretty happy with considering I don't really chase bleeding-edge performance, and a memory footprint of  under 140kb.

I did take a look at [u/maneatingape](https://www.reddit.com/user/maneatingape/)'s solution after I'd finished and it looks like I spent a lot of time re-discovering a few of the finicky implementation details that they also use: using 22x22x15x15 to tightly pack indices, and offsetting everything to avoid negatives.

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1u81x3p/2020_day_17_in_review_conway_cubes/pal4p4a/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pal4p4a)</sub>

---

**[u/ednl](https://www.reddit.com/user/ednl/)** · Jun 17, 2026, 07:50 UTC

I did this one in Python which has a very useful [`convolve()`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.signal.convolve.html) function in the package `scipy.signal`. It was relatively easy to make a function with a `dim` parameter and extend the puzzle: dim=5 for part 3, etc. Although I stopped at dim=7 because the time ballooned. Results table with: dimension, slightly altered answer, time in seconds:

    3    380  0.001
    4   1920  0.005
    5  12345  0.075
    6  66666  1.157
    7 432100 20.230

The general function, where `init` is the input data as a 2D-array of 0s and 1s:

    def cycle(init, dim, gen=6):
        state = init.reshape([1] * (dim - init.ndim) + list(init.shape))
        kernel = np.ones([3] * dim, dtype=np.uint8)
        for _ in range(gen):
            nb = convolve(state, kernel)
            state = np.pad(state, ((1,1),), mode='constant') & (nb == 4) | (nb == 3)
        return np.sum(state)

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1u81x3p/2020_day_17_in_review_conway_cubes/os55cnu/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_os55cnu)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jun 17, 2026, 11:33 UTC

My git notes show that I solved this on release day by exploiting the symmetry (part 1 counts a cell with a positive z index twice, and skips negative z, part 2 similarly skips work for nonzero w), but still took 22s runtime in m4 with my solution visiting every grid point. Then after solving day 24 with a sparse grid, I revisited this solution on the 27th to use a push model (track the live cells, update their neighbors, and collect the next round's batch of live cells) rather than a pull model (for every grid point, check all neighbors), cutting my runtime below 1.5s. I still plan to see if flattening from 4D to 1D can improve runtime further (with just 6 iterations, the set of 1D addresses possible is not too large).

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1u81x3p/2020_day_17_in_review_conway_cubes/os5xftx/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_os5xftx)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Jun 20, 2026, 07:18 UTC

I'm a bit late here, I had to search for [u/musifter](https://www.reddit.com/user/musifter/) to find the messages about 17++:

Original Perl just had my classic %grid with "$x,$y,$z" as keys, then for Rust I took advantage of the known (very small!) generation count and pre-allocated a Vec&lt;u8> large enough to contain the input image plus 7 extra cells in each direction. Each u8 has the current cell value in the top bit and the neighbor count in the lower bits.

The logic is quite nice since generating the next generation just means scanning for cell values that will change, and when found update all neighbors:

            let cell = g3.grid[i];
            if cell >= 128 {
                if (cell | 1) != 131 {
                    // This cell dies, decrement neighbor counts
                    for dz in -1..=1 {
                        for dy in -1..=1 {
                            for dx in -1..=1 {
                                let adr = (i as i64 + dz * g3.zstride + dy * g3.ystride + dx) as usize;
                                new3.grid[adr] -= 1;
                            }
                        }
                    }
                    new3.grid[i] -= 128 - 1;
                }
            } else if cell == 3 {
                // Currently dead, 3 neighbors turns it active
                for dz in -1..=1 {
                    for dy in -1..=1 {
                        for dx in -1..=1 {
                            let adr = (i as i64 + dz * g3.zstride + dy * g3.ystride + dx) as usize;
                            new3.grid[adr] += 1;
                        }
                    }
                }
                new3.grid[i] += 128 - 1; // Reverse the neighbor update of the cell itself
            }

Part2 was identical, just adding a for dw in -1..=1 {} around the update logic.

Somewhat note worthy: In order to stay alive the count must be 2 or 3, but this means that (count | 1) must be 3, so a single test against (3+128=131) suffices. 😄

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1u81x3p/2020_day_17_in_review_conway_cubes/osq359c/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_osq359c)</sub>

> **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Jun 21, 2026, 07:32 UTC
>
> BTW, it bothers me that [u/maneatingape](https://www.reddit.com/user/maneatingape/) is 2-3x faster than me, so I've been trying to figure out how to close the gap: SIMD for the win?
>
> Same memory layout, but each x line is exactly 32 bytes wide, starting centered of course.
>
> For each line do the following SIMD ops:
>
> load the line, compare against splat(3) to locate cells to be born. The mask &1 is the value to subtract from each neighboring cells in order to increment the neighbor counts, while mask & 127 is the update of the cell.
>
> At the same time, compare against 128 to get currently active cells, OR with 1 and compare against 131 for survivors, the rest die. Now we combine the neighbor update counts and store to memory, then add back in twice, but shifted one byte up/down.
>
> At this point we can apply the updates across all (y,z,(w)) lines and the central cell update on the original line.
>
> It is of course possible that SWAR is sufficient...
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1u81x3p/2020_day_17_in_review_conway_cubes/oswk7y0/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oswk7y0)</sub>
