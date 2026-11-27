# \[2021 Day 25\] In Review (Sea Cucumber)

`Other`

So we've reached the bottom of the Mariana Trench, but still need to touchdown on the seafloor to find them.  Only we need to wait for some sea cucumbers to move out of the way and leave us some space.

And so we get the [Biham-Middleton-Levin](https://en.wikipedia.org/wiki/Biham%E2%80%93Middleton%E2%80%93Levine_traffic_model) traffic model automaton to simulate.  Two types of sea cucumber, those that go right and those that go down.  They take turns in phases, but within those, the sea cucumbers of that type move simultaneous.  Dumbo Octopus also had simultaneous with phases (and Snailfish numbers also had handling phases correctly) so it's not something entirely new.  And like the Octopuses, we want to find when it stabilizes.

I haven't really done anything fancy with this since my original.  I just did the thing:

    do {
        $moved = 0;
    
        # Move > herd
        my @new_grid = ();
        for (my $y = $Y_SIZE - 1; $y >= 0; $y--) {
            my $ahead = $Grid[$y][0];
            for (my $x = $X_SIZE - 1; $x >= 0; $x--) {
                if (!$ahead and $Grid[$y][$x] == 1) {
                    $new_grid[$y][($x + 1) % $X_SIZE] = 1;
                    $new_grid[$y][$x] = 0;
                    $moved++;
                }
    
                $ahead = $Grid[$y][$x];
                $new_grid[$y][$x] //= $ahead;
            }
        }
    
        @Grid = @new_grid;
    
        ... (copy-pasta with x-y transposed, using 2s instead of 1s)
    
        $time++;
        print ::stderr "[$time]  moved: $moved    \r"  if ($time % 50 == 0);
    } until (not $moved);

You can see a couple tweaks in there for a little speed, with the `$ahead` and converting the input into numbers.  Other than choosing to scan backwards (in the opposite direction of movement... which makes sense with things that are "jamming") there really isn't anything special here.  There's lots of potential for improvement with the way the buffering is done and the tracking of moving and blocked.  But this does the job in 6-7s on old hardware.

And personally, I think that makes for a good day 25 puzzle.  It was Christmas, you don't want to throw something really new and tricky.  Something where you can just code the thing and it works (but maybe not the best) makes it accessible (so people that have dropped out in the last bit can come back for the "strike party"), and everyone gets a little break.  So they can get on with the day, or working on whatever remaining puzzles they haven't finished.  With only 12 days now, I think the last day is much more free to be some big.

And so we come to the end of another year.  At this point, things have largely settled down, and the years are consistent with quality.  This one does provide something that 2020 notably lacked... it has a couple of heavy searches for people to play with.  In addition to that, it steps difficulty up in general (like a 3D jigsaw instead of 2D).  If 2020 is a good choice for someone to do as a first year, this is certainly a good follow-up.

⇧ **7** ⇩ (100% upvoted) · 💬 **3** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1v646v4/2021_day_25_in_review_sea_cucumber/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1v646v4>

---

**💬 Comments** (7 archived; Reddit counted 3) · Sort by: **Top**

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jul 25, 2026, 11:24 UTC

I enjoyed 2021. Thanks to day 19, I didn't complete it until early January, but managed to solve everything in m4 without reading the corresponding megathreads first (not reading ahead on other answers got harder as I got further behind in solving the later days, but still wanted to contribute my thoughts to the threads of the earlier days). When I got my 50th star, my cumulative runtime for the year was several minutes, but by mid-January, I had made enough optimizations from megathread hints to run the year in under a minute. I've also enjoyed making another batch of optimizations this year.

For this particular puzzle, I eventually optimized to a liveness queue rather than a full grid visit. When one cucumber moves, I add the two spots left and above as a candidate location to check in the next two half-phases. For m4, that's still a lot of bit-at-a-time gruntwork taking 6 seconds of runtime, but much faster than full minute of visiting every cucumber or even every grid point on every move.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1v646v4/2021_day_25_in_review_sea_cucumber/oznw2gk/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oznw2gk)</sub>

> **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jul 30, 2026, 22:01 UTC
>
> For grins, I did an alternate m4 implementation using packed bits (m4 only has 32-bit math, so I did 5 columns of up to 30 bits each). To my surprise, my input file (answer near 350) was still faster with my live-tracking queue (around 4.1s, vs. packed representation at 4.7s); but I found a different input file (answer near 550) that had more churn up front before finally settling, which took 7.0s live and only 6.5s packed. I'm still a bit surprised that this many years into advent of code, some of Eric's inputs still end up with that much variability in effort required.
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1v646v4/2021_day_25_in_review_sea_cucumber/p0rb1so/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p0rb1so)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Jul 25, 2026, 21:52 UTC

My solution was similar, that is brute force Perl. I was just happy to finish the year, and that I had solved all the previous days so that I got the 50th star.

Just a small activity hash would have helped a lot!

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1v646v4/2021_day_25_in_review_sea_cucumber/ozr9iuu/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ozr9iuu)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Jul 26, 2026, 21:34 UTC

I've started a Rust version that uses a pair of bitmaps (hi:lo) for each line, with open mapped to 00, east -> 01 and down -> 10.

The grid is doubled so that east moves copies from the first to the second page and down moves the grid back.

Activity is detected by XOR old vs new, all activity is OR'ed together so any modified cells will be detected.

The cruft shows up in stuff like having to limit each chunk to 62 bits, leaving room before and after, then having to copy these bits across the boundaries. Down moves are much simpler!

I wanted to use AVX registers, they work fine for down moves, but the bit shifts for east are a little bit of a hazzle: I would have to combine shuffles of u64 elements with shift operations.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1v646v4/2021_day_25_in_review_sea_cucumber/ozxyptf/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ozxyptf)</sub>

> **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Jul 27, 2026, 09:45 UTC
>
> Good luck! I did have a think whether this could be done efficiently with bitwise operations, but the boundary and wrap handling on the east movements put me off. If you can grind through that I'm sure it'll run pretty damn fast.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1v646v4/2021_day_25_in_review_sea_cucumber/p012bua/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p012bua)</sub>
>
> > **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Jul 27, 2026, 11:51 UTC
> >
> > I've realized that we really need 4 interleaved bitmaps!
> >
> > I believe the key insight for East is that any four bits equal to '>.' == 0100 will end up as '.>' == 0001 which is the input XOR 0101, so we can detect 0100 and flip that, but then we also need to detect the case where that 0100 happens on an odd boundary, in which case it will be xx0100xx with x for don't care bits:
> >
> > Name the bitmaps a,b,c,d:
> >
> >     flip_even = b & !(a|c|d);
> >     b ^= flip_even; d ^= flip_even;
> >     flip_odd = d & !(a|b|c);
> >     b ^= flip_odd; d ^= flip_odd;
> >
> > Notice that in both cases it is the b and d bits that gets flipped, and flip\_even and flip\_odd can never both be true so we can combine and simplify:
> >
> >     let flip = !a & !c & (b^d); // Both a &c must be 0, while b & d must differ!
> >     b ^= flip; d ^= flip;
> >     anyflip |= flip;            // Detects if any flips occured
> >
> > That is a total of 8 logical ops which can be executed in just 3 cycles of latency.  
> >
> > <sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1v646v4/2021_day_25_in_review_sea_cucumber/p01k7dw/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p01k7dw)</sub>
> >
> > > **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Jul 27, 2026, 12:57 UTC
> > >
> > > Oops! It wasn't that easy of course. :-(
> > >
> > > The odd flips need to have the a & b bits shifted right by 1, so that we are comparing the right pair of characters.
> > >
> > > flip\_\_odd = d & !((a >> 1)|(b>>1)|c);
> > >
> > > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1v646v4/2021_day_25_in_review_sea_cucumber/p01vwv8/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p01vwv8)</sub>
