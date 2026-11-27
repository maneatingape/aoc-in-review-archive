# \[2020 Day 24\] In Review (Lobby Layout)

`Other`

With the help of our friendly crab doing navigation, we finally make it to the resort.  Only to fine that there's a living art floor tile display being installed so we can't get to the check-in desk yet.

And so for the penultimate puzzle we get another cellular automaton to round out the Conway tribute.  This one is unbounded on a hexagonal grid.  But first we need to load the data.  The format it's presented in is paths to tiles to flip... with no delimiters as an added "complication".  The quotes are because regex is greedy (by default) so it's not a complication for those of us that used that:

    foreach my $walk (<>) {
        my @hex = (0, 0);
        foreach my $step ($walk =~ m#(e|w|ne|nw|se|sw)#g) {
            @hex = pairwise { $a + $b } @hex, @{$Dirs{$step}};
        }

        $flipped{$hex[0],$hex[1]} = !$flipped{$hex[0],$hex[1]};
    }

The geometry I'm using is my standard go to for my beloved hexgrids... I visualize it as rhombic, but if goes by many names like skewed, trapezoidal, or axial.  The definition can be probably best be seen when I converted the above script to try out `Math::Vector::Real` to see how it would work for
AoC problems and provided a diagram:

    #     y-x    +y
    #        #---#---#
    #       / . /   /
    #   -x #---#---# +x
    #     /   / . /
    #    #---#---# x-y
    #       -y

    my ($y,$x) = Math::Vector::Real->canonical_base(2);
    my %Dirs = ('e'  => $x, 'w'  => -$x,
                'ne' => $y, 'sw' => -$y,
                'nw' => $y - $x, 'se' => $x - $y);

You pick two of the three axis to be x and y, and the possibility (marked with `.`) is the sums of the other two to get there (which is the key thing for any hexgrid geometry representation).

The answer is the sum of values of the %flipped hash.  In my input 22 tiles get flipped twice, nothing gets flipped back again.

For part 2, since it is unbounded, I went with the active list with black tiles broadcasting themselves by incrementing their neighbours.  At the end there's about 11k active tiles, with about 4k of them black.

At the time I just did the rules as written, but looking at it now I decided to try and simplify them with a Karnaugh Map-type analysis:

    # neighbours    0  1  2  3  4  5
    black           b  b  b  w  w  w
    while           w  w  b  w  w  w

We see three simple blocks, >2 is always white, =2 is always black, otherwise no change.  Implementing that though results in things being 25% slower.  Still it is a tighter piece of code.

And so, hexgrids and automata, what's not to love.

⇧ **2** ⇩ (100% upvoted) · 💬 **6** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1ue67y6/2020_day_24_in_review_lobby_layout/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1ue67y6>

---

**💬 Comments** (6 archived) · Sort by: **Top**

---

**[u/UnicycleBloke](https://www.reddit.com/user/UnicycleBloke/)** · Jun 24, 2026, 08:34 UTC

I really enjoyed this puzzle, and learned a little OpenGL to make a visualization:   
https://vimeo.com/496466032. I'll have to dig around to find the code.

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1ue67y6/2020_day_24_in_review_lobby_layout/othn32h/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_othn32h)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jun 24, 2026, 10:54 UTC

My m4 code shows am interesting progression - I solved it on the 24th using 3 dimensions and the invariant x+y+z=0 (what redblobgames calls cubic coordinates), but by the 30th of Dec I had recoded to tracking only two dimensions (the doubled coordinate system) for fewer macro manipulations and thus faster execution, and then finally a swap to tracking all tiles along a 1D number line (since there are only 100 iteration, each generation can only grow the boundary by 1, so I set up a 1:1 mapping of every possible position in the final grid size to a single integer, at which point the same six offsets applied to any cell's location provides its six neighbors) for yet another speed boost.

    define(`
width', eval(150*4))define(`offset', eval(width*150))
    define(`dirE', `define(`x', incr(incr(x)))')
    define(`dirSE', `define(`x', eval(x + 1 - 'width`))')
    define(`dirSW', `define(`x', eval(x - 1 - 'width`))')
    define(`dirW', `define(`x', decr(decr(x)))')
    define(`dirNW', `define(`x', eval(x - 1 + 'width`))')
    define(`dirNE', `define(`x', eval(x + 1 + 'width`))')

I also found it faster to track live cells and propagate to their neighbors, then do a pass over all candidates to see which remain as live cells into the next generation, than to check every grid point (in fact, doing that here is what led me to revisit day 17, where the approach was even more beneficial because of how much sparser 4D life is than hex life).

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1ue67y6/2020_day_24_in_review_lobby_layout/oti45t7/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oti45t7)</sub>

> **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jun 24, 2026, 12:00 UTC
>
> askalski picked an interesting coordinate system - if you set up the right coordinates, you can compute the offset of a given tile purely by the population counts of the four letters on a row (makes for faster parsing than computing a tile's position after each one- or two-byte move):
>
>     x += _mm_popcnt_u64(e & ~(n << 1));
>     x -= _mm_popcnt_u64(w & ~(s << 1));
>     y += _mm_popcnt_u64(s);
>     y -= _mm_popcnt_u64(n);
>
> He then proceeded to use SIMD operations to compute a row at a time.
>
> <sub>⇧ **6** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1ue67y6/2020_day_24_in_review_lobby_layout/otie7eh/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_otie7eh)</sub>

> **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Jun 24, 2026, 21:22 UTC
>
> I've used what I assume is the same approach (doubled coordinates), by using only even coordinates along the x axis, then only odd for the line above/below. I think we've discussed this during a previous year, I found it quite easy to draw on grid paper and so persuade myself that it would work. :-)
>
> I seem to remember [u/maneatingape](https://www.reddit.com/user/maneatingape/) piping in during that previous discussion, leading to several rounds of optimization?
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1ue67y6/2020_day_24_in_review_lobby_layout/otlt4ip/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_otlt4ip)</sub>
>
> > **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Jun 25, 2026, 06:37 UTC
> >
> > Yeah, it's a coordinate system that's good for doing hexgrids on text terminals with curses, because you get row and col coordinates.  Also, with fonts that not square (ie not CJK) it tends to look really nice.  Much better than doing it on square grid graph paper:
> >
> >     . . . . . . . . . . .
> >      . . . . . . . . . . .
> >     . . . . . . . . . . .
> >      . . . . . . . . . . .
> >     . . . . . . . . . . .
> >
> > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1ue67y6/2020_day_24_in_review_lobby_layout/otofolg/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_otofolg)</sub>

---

**[u/Boojum](https://www.reddit.com/user/Boojum/)** · Jun 24, 2026, 18:18 UTC

I tend to favor the x+y+z=0 style approach for hex grids.  Because then I can visualize it as a Q*bert-style plane of staggered cubes.  Plus I find the the extra redundancy helps a bit with error checking.  If x+y+z != 0, then I've definitely broken something.

That said, I used the usual sparse (hashed) grid that I've come to always use for AoC.  I didn't bother with broadcasting on updates, I just used the set of black tiles to build a set of active tiles at the start of each iteration, since that seemed simpler.  All in all, this was pretty straightforward and fun - no puzzle elements we haven't seen before, but an interesting mix of them.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1ue67y6/2020_day_24_in_review_lobby_layout/otknnss/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_otknnss)</sub>
