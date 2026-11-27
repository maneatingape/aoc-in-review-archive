# \[2024 Day 12\] In Review (Garden Groups)

`Other`

Next stop in the search for the Chief Historian, is the gardens we helped get running again last year on Island Island.  Which provides a convenient food stop for The Historians after having searched the infinite mazes of Pluto yesterday.  Having worked out the planting, we're now charged with calculating the cost of fences around the different regions of contiguous crops.  Since the cost is `area * perimeter` (and `area * sides` for part 2), the fences between regions are effectively doubled up even if they aren't literally so (they need to be counted in the cost from the regions on either side of them).

The input is an 140x140 grid of capital letters (A-Z).  Looking at it, you can see that it looks splotchy... like the result of some sort of cellular automaton.  It could also have been done by placing a bunch of random seeds and randomly expanding them to fill the space.

My solution for Smalltalk is largely just a OOP recoding of the initial Perl.  But there is one difference in part 1.  In both, I use BFS to map out the regions, building a list of the plots in it as well as the neighbours (when we overstep... sentinels are naturally added to the sides).  The neighbours also track a list of all the ways they get entered into from that region.  With this in Perl, I count the inner plot edges of the region (those that go between plots of that region's type) when queuing the search.  I use this to get part 1:

    my $perm = 4 * $area - $inner;

Start with all 4 of the sides of all the plots, then subtract all the inners.

In Smalltalk, though... I got it from the other side:

    " Perimeter is the number of ways into a neighbour: "
    perimeter   [^neigh inject: 0 into: [:acc :n | acc + n size]]

The size of the neighbour (`n size`) is the size of the Set of ways it was entered.  This part was quite reminiscent of finding the surface area of the lava blob in Boiling Boulders in 2022.

For part 2, both do it in the same way.  I go through the neighbours, and slide along that edge until I get to the corner.  To mark that edge, the most convenient place is where you stopped (so any duplicates from other neighbours on the edge find the same spot and don't get counted).  We can use the direction the neighbour was entered to get the leftwards direction and make all our sliding go widdershins around the region.  And so the sides of the region are counted by the number of corner posts at their widdershin ends.  Something that's a bit ironic given the Easter Egg text (and it wouldn't have been a problem to count posts along the sides for part 1 either... the Fencepost Problem is an off-by-one error that comes from counting non-looped fences, but looping them makes posts equal to rails).

The problem description comes with a lot of examples, that were really helpful for getting this right.  In particular, the importance of tracking the direction we slid into the corner is covered (same coordinate can have posts from different sides):

    foreach my $d ($neigh{$n}->@*) {
        my $left = V( -$d->[1], $d->[0] );
        my $curr = $pos;

        # Slide widdershins down edge to find the corner:
        $corn += $left  while (exists $neigh{$curr} and grid_at($curr - $d) eq $plant);
        $corners{$curr,$d}++;
    }

So this isn't the most efficient solution (it retraces edges a lot, but the problem isn't big so it's still quick), but it was a relatively simple one to implement.

⇧ **4** ⇩ (100% upvoted) · 💬 **10** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1x3uri6/2024_day_12_in_review_garden_groups/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1x3uri6>

---

**💬 Comments** (10 archived) · Sort by: **Top**

---

**[u/ednl](https://www.reddit.com/user/ednl/)** · Oct 12, 2026, 13:33 UTC

I just updated my old code from a 2D grid with manually added borders and a boolean "seen" grid, to a 1D grid with automatic borders and a bitset as "seen". Got me a fabulous speedup from 104 to ...... 100 µs. Gah. To be fair, I cheated a little before by not counting the line-by-line reading of the input file. But apparently by far the most time is spent assessing neighbours (of course?). This DFS loop is what worked fastest for me.

    unsigned nb = 0;
    if (map[ix - COLS] == plant) { nb |= TOP; push(ix - COLS); } else perim++;
    if (map[ix + COLS] == plant) { nb |= BTM; push(ix + COLS); } else perim++;
    if (map[ix - 1]    == plant) { nb |= LFT; push(ix - 1);    } else perim++;
    if (map[ix + 1]    == plant) { nb |= RGT; push(ix + 1);    } else perim++;
    // Part 2
    switch (nb & TL) {  // TL = TOP | LFT
        case 0: corners++; break;
        case TL: corners += map[ix - COLS - 1] != plant; break;
    }
    switch (nb & TR) {  // TR = TOP | RGT
        case 0: corners++; break;
        case TR: corners += map[ix - COLS + 1] != plant; break;
    }
    switch (nb & BL) {  // BL = BTM | LFT
        case 0: corners++; break;
        case BL: corners += map[ix + COLS - 1] != plant; break;
    }
    switch (nb & BR) {  // BR = BTM | RGT
        case 0: corners++; break;
        case BR: corners += map[ix + COLS + 1] != plant; break;
    }

It still seems quite involved, I don't really like it. I also tried: first setting all 8 relevant bits of `nb`, then 4 switches depending on the different corner bits set, with 3 fall-through cases for `corners++`. That was 20 µs slower. The only faster way I see, maybe, is 256 values `isperim[]` and `iscorner[]` arrays and pre-calculating those for every possible neighbour configuration. That was too much work. It now runs in: M4 100 µs, M1 166 µs, Pi5 323 µs (Ape's M3: 248 µs). https://github.com/ednl/adventofcode/blob/main/2024/12.c

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1x3uri6/2024_day_12_in_review_garden_groups/pffzzhh/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pffzzhh)</sub>

> **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Oct 12, 2026, 20:50 UTC
>
> I think there might be a half-way house to generate an iscorner\[\] table, using a scheme similar to [u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)'s table.
>
> Assuming you only evaluate at cells contained in the patch, it's only a 3-bit LUT for a single corner:
>
>     00  00  01  01  10  10  11  11
>     x0  x1  x0  x1  x0  x1  x0  x1
>
> Which means if you label all surrounding neighbours:
>
>     ABC
>     DxE
>     FGH
>
> The 9-bit number BCEHGFDAB can be shifted and masked into the 4 LUT indices BCE, EHG, GFD, DAB.
>
> Pretty sure there should be a simple mapping to build a larger 256 entry table at initialisation time from the smaller 8 entry table, but I've not quite worked that through yet.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1x3uri6/2024_day_12_in_review_garden_groups/pfiw6rv/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pfiw6rv)</sub>
>
> > **[u/ednl](https://www.reddit.com/user/ednl/)** · Oct 12, 2026, 21:02 UTC
> >
> > Yes, that's what I tried: (recreating from memory)
> >
> >     unsigned nb = 0;
> >     nb |= map[i - C - 1] == p;
> >     nb |= (map[i - C] == p) << 1;
> >     nb |= (map[i - C + 1] == p) << 2;
> >     nb |= (map[i - 1] == p) << 3;
> >
> > etc. (but in one statement) and then
> >
> >     switch (nb & (1<<0 | 1<<1 | 1<<3)) {  // top-left
> >         case 0:
> >         case 1:
> >         case 10: corners++;
> >     }
> >
> > etc. for 3 more corners. That ran in 120 µs, so 20 µs slower. I think what made the difference is the 8 guaranteed reads of the map, instead of at least 4 and only diagonals in specific cases. Also switches are almost never really fast.
> >
> > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1x3uri6/2024_day_12_in_review_garden_groups/pfiz1kb/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pfiz1kb)</sub>

> **[u/ednl](https://www.reddit.com/user/ednl/)** · Oct 13, 2026, 02:21 UTC · edited Oct 13, 2026, 02:38 UTC
>
> Oh wow, I just got a free 22% speedup by changing this
>
>     switch (nb & TL) {  // top-left
>         case 0: corners++; break;
>         case TL: corners += map[ix - COLS - 1] != plant; break;
>     }
>
> to this
>
>     switch (nb & TL) {  // top-left
>         case TL: if (map[ix - COLS - 1] == plant) break;
>         case 0: corners++;
>     }
>
> (for all 4 switches). But it was only faster on the M4 with apple-clang 21: from 100 to 78 µs. M1 with apple-clang 17: slower from 166 to 173 µs, Pi5 with debian-gcc 14.2: slower from 323 to 334 µs. https://github.com/ednl/adventofcode/blob/main/2024/12.c
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1x3uri6/2024_day_12_in_review_garden_groups/pgeh91h/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pgeh91h)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Oct 12, 2026, 08:35 UTC

I agree that this one allowed for many ways to solve it, particularly part2.

Seeing that I needed to count fences from both sides, I imagined that it was actually the inside painting which was expensive, this also made it very natural to use my standard flat map: Extend the input with a guard of non-letters above and below, use the newlines between lines.

For part1 I simply scanned the input once: When I found an uppercase letter I marked it by converting it to lowercase (just add 32), then started a flood fill from that spot. During the flood fill I filled in a parallel fence map which for each new cell started out with (1+2+4+8=up,right,down,left=15) corresponding to the four sides, then for each side where the neighbor had the same letter, erase the corresponding bit and queue up the cell for the flood fill.

This seems very similar to what you did, right?

Part2 likewise consisted of following all the remaining fences and noting where there was a corner, most easily seen by the pattern of this vs other cells, so I used a 4-bit table for this (A is current letter, X anything else):

    AA  AA  AA  AA  AX  AX  AX  AX  XA  XA  XA  XA  XX  XX  XX  XX
    AA  AX  XA  XX  AA  AX  XA  XX  AA  AX  XA  XX  AA  AX  XA  XX
     0   1   1   0   1   0   1   1   1   1   0   1   0   1   1   0

There will be a corner fence in the center of any 4-cell group where there are 3 of one type and 1 of the other, plus those groups with 2+2 on diagonals.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1x3uri6/2024_day_12_in_review_garden_groups/pfer0ys/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pfer0ys)</sub>

---

**[u/TheZigerionScammer](https://www.reddit.com/user/TheZigerionScammer/)** · Oct 12, 2026, 14:50 UTC

For Part 2 what I did was keep two lists of all the horizontal and vertical walls and their coordinates and then when they were all ocated merged them together if they were adjacent to a wall with the same orientation. Unfortunately this didn't work at first because some of the groups had bowties (like in one of the examples) that my code wouldn't detect as two separate sides of the shape so I had to also add the direction the wall was facing to each wall and only merged them if they faced the same direction.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1x3uri6/2024_day_12_in_review_garden_groups/pfgh7p0/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pfgh7p0)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Oct 12, 2026, 16:30 UTC

I didn't comment my m4 solution very well, so now I'm trying to reverse engineer how I did it. My solution takes just three passes over the grid: the first pass sorts all cells into regions based solely on what is left or above the cell, where the same neighbor in both direction adds to a queue of pending joins, and where each region tracks total area and half-perimeter assigned to the region so far, then does a followup sweep of all regions to do first-come-first-serve consolidation of joining neighboring regions that turned out to be the same letter over a larger polygon for a part 1 result. Then two followup passes (one horizontal, one vertical) checks for every boundary between two rows/columns to reduce the computed perimeter any time two cells that were originally signed to distinct regions ended up being joined into the same region. My code even comments that this might not be the most efficient, but it was definitely different than writing a DFS, and I get both stars in less than a second of runtime.  If I get more time, I might edit this comment to demonstrate how the region assignment plays out over the example.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1x3uri6/2024_day_12_in_review_garden_groups/pfh56ra/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pfh56ra)</sub>

> **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Oct 14, 2026, 02:23 UTC
>
>     grid        regions     pending merges  per-row tallies
>     RRRRIICCFF  1111223344                  1:a=4,p=5 2:a=2,p=3 3:a=2,p=3 4:a=2,p=3
>     RRRRIICCCF  1111223334                  1:a=4,p=1 2:a=2,p=1 3:a=3,p=2 4:a=1,p=1
>     VVRRRCCFFF  5511163774  3+6, 4+7        5:a=2,p=3 1:a=3,p=2 6:a=1,p=2 3:a=1,p=1 7:a=2,p=3 4:a=1,p=1
>     VVRCCCJFFF  5518869774  6+8, [4+7]      5:a=2,p=1 1:a=1,p=1 8:a=2,p=3 6:a=1,p=1 9:a=1,p=2 7:a=2,p=1 4:a=1,p=1
>     VVVVCJJCFE  55558a9b7c  9+a             5:a=4,p=3 8:a=1,p=1 a:a=1,p=2 9:a=1,p=1 b:a=1,p=2 7:a=1,p=1 c:a=1,p=2
>     VVIVCCJJEE  55d58899ec  c+e             5:a=3,p=2 d:a=1,p=2 8:a=2,p=2 9:a=2,p=2 e:a=1,p=2 c:a=1,p=1
>     VVIIICJJEE  55ddd899ec  [c+e]           5:a=2,p=1 d:a=3,p=3 8:a=1,p=1 9:a=2,p=1 e:a=1,p=1 c:a=1,p=1
>     MIIIIIJJEE  fgdddd99ec  d+g, [c+e]      f:a=1,p=2 g:a=1,p=2 d:a=4,p=2 9:a=2,p=1 e:a=1,p=1 c:a=1,p=1
>     MIIISIJEEE  fgddhd9iec  e+i, [c+e]      f:a=1,p=1 g:a=1,p=1 d:a=3,p=2 h:a=1,p=2 9:a=1,p=1 i:a=1,p=2 e:a=1,p=1 c:a=1,p=1
>     MMMISSJEEE  fffdhh9iec  [e+i], [c+e]    f:a=3,p=3 d:a=1,p=1 h:a=2,p=2 9:a=1,p=1 i:a=1,p=1 e:a=1,p=1 c:a=1,p=1
>
> With union find on the pending merges, region 1 (R) has area 4+4+3+1=12 \* perimeter (5+1+2+1)\*2=18. Region 2 (I) has area 2+2=4 \* perimeter (3+1)\*2=8. Region 3+6+8 has area \[2\]+\[3\]+\[1+1\]+\[2+1\]+\[1\]+\[2\]+\[1\]=14 and perimeter (\[3\]+\[2\]+\[2+1-1\]+\[3+1-1\]+\[1\]+\[2\]+\[1\])\*2=28; etc. Of the 18 regions initially detected, merging consolidates it down to 11.
>
> In short, while parsing the grid, I assigned a cell the region of its north neighbor if that was the same, else of its west neighbor if that was the same, else started the next sequential region. Area for a region goes up by one for each cell seen; while half-perimeter goes up by 0, 1, or 2 depending on whether the north and west neighbors are the same region (doubling that covers the south and east boundaries). If the west neighbor is the same letter but a different region, then I track the pending merge; each repetition of the same pending merge subtracts another from the half-perimeter of the resulting merge. Thus, my part 1 was a sweep line approach.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1x3uri6/2024_day_12_in_review_garden_groups/pgm0lbs/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pgm0lbs)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Oct 12, 2026, 22:12 UTC · edited Oct 12, 2026, 22:20 UTC

I'm still looking at ways to use SIMD, with a single pass over the input data, and that seems complicated!

It is easy to create 26 copies, one for each uppercase letter, and then calculate the cost for all regions found this way, but it seems like an awful lot of extra reading. :-(

The alternative is to create 26 bitmaps directly, comparing each input line against all letters, so that each 140-col line becomes a 160-bit/20-byte compressed version, but with 26 versions so effectively about 3x larger than the input.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1x3uri6/2024_day_12_in_review_garden_groups/pgd5ire/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pgd5ire)</sub>

---

**[u/maneatingape](https://www.reddit.com/user/maneatingape/)** · Oct 12, 2026, 23:58 UTC

I think that the fastest possible approach is to use a sweep line solution, merging regions using union find. This would be substantially more complex than my current solution, so I've not attempted it.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1x3uri6/2024_day_12_in_review_garden_groups/pgdq2j7/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pgdq2j7)</sub>
