# \[2021 Day 20\] In Review (Trench Map)

`Other`

The scanners have returned an image of the trenches, but it needs enhancement.

And so we get a rather formal cellular automata, where the rules are defined with a table for each possible state in the [Moore neighbourhood](https://en.wikipedia.org/wiki/Moore_neighborhood).  No counting of living neighbours like with Life, the same number of neighbours can do different things.  Making today's problem a superset of the Game of Life type automata... you can supply the rules for Life to this and have it do that.

I remember reading this one and thinking, "Okay, infinite grid... everyone's input has`.` as the first character.  Right?"  And I quickly checked... "Okay, so that's today's problem.  Say no more.".  Because a generic cellular automata is a bit simple for this late.  Not that the complication of having a `#` for the 0-rule that's going to flip on an infinite number of cells is that much harder.  It basically means that the pattern you want is one of a dictionary with a default value that you can control... everything in undefined infinity is just this one thing (we handle an infinite number of things with 1 rule done once).  Some languages have direct support for dictionaries like that.  With Perl we can use the defined-or operator, `($Grid{$y,$x} // $Border)`.  And with Smalltalk there's `ifAbsent:` or`ifNil:` (depending on if you use a Dictionary or an Array).  And if the language offers nothing else, you can just put the access behind calling a function that handles the default.  Or you could write just for the input (and not the example) and just assume it's toggling and just use the step count % 2.

For my first implementation, I just went with the quick and dirty... read from one hash and build the next, for each (y,x) in bounds scan the 9 points and build the key:

    $idx = ($idx << 1) + ($Grid{ join($;, @$neigh) } // $Border);

And finally, a `$Border = $Map[0x1FF * $Border];` to handle the infinite expanse.

Which is good enough for getting the answer, but is a bit slow for Perl... and so is not going to be reasonable for Smalltalk.  And so did a little optimization with using the overlap... just with a window of the columns while scanning the current row.  Because the previous cell on the row looked at two of the ones you want... so we can just shift the window over one and slide in the next value.  Reducing the number of accesses to the collection and speeding things up to tolerable (20s).

In June, when I started looking at 2021 again, I saw that and decided to complete it (like my TODO said).  Because the same trick for overlap between columns can be used with the overlap between rows.  It's probably easiest to just show a quick Perl transcode of that:

    foreach my $t (1 .. $MaxIter) {
        $xStart--; $xEnd++;
        $yStart--; $yEnd++;
    
        my @rowWin = ($Border * 0x1FF) x $RowSize;
        foreach my $y ($yStart .. $yEnd) {
    
            my $win = $Border * 7;
            foreach my $x ($xStart .. $xEnd) {
                $win = ($win << 1) & 7;
                $win |= ($Grid[$curr][$y+1][$x+1] // $Border);
    
                $rowWin[$x] = (($rowWin[$x] << 3) & 0x1F8) | $win;
                $Grid[!$curr][$y][$x] = $Map[$rowWin[$x]];
            }
        }
    
        $Border = $Map[$Border * 0x1FF];
        $curr = !$curr;
    }

The `$win` stuff is the 3-bit window of columns as we scan the row... but here it's now scanning the next line (conveniently the bounding box moves into the previous border) .  The only bit not overlapping that needs access to calculate the next (y,x) is the one right at end at (y+1, x+1).  Then the `$rowWin` is tracking the full row of 3x3 squares as we move down the rows.  So I just shift by 3 (kicking the row two above out) and OR the next row's bits in.

I also moved things to a double-buffer using arrays... thus `$curr` and `!$curr`.  Of course, in Smalltalk, it has 1-based arrays, which make a mess of everything here, and the toggle is no exception (`next := buffer at: (bidx := 3 - bidx)`), but I'm also using references for `curr` and `next` into the double buffer to save on an access layer (because they're a lot more expensive in Smalltalk).

Another a bit of fun I had with this one is implementing printing the count for odd steps.  Basically digging out a way to return infinity in Perl (`Math::BigInt->binf()`).  For Smalltalk, I just add a `+∞` when printing those counts (because I still wanted to see the non-border counts).

I really liked this one.  Especially how the input chose to subvert expectations.  Normally AoC inputs tend to be overly nice, and here it went the trickier option to give us something more to do.

⇧ **3** ⇩ (81% upvoted) · 💬 **6** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1v1i2ao/2021_day_20_in_review_trench_map/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1v1i2ao>

---

**💬 Comments** (7 archived; Reddit counted 6) · Sort by: **Top**

---

**[u/TheZigerionScammer](https://www.reddit.com/user/TheZigerionScammer/)** · Jul 20, 2026, 12:12 UTC

[I think this summarizes how this one went down at the time.](https://www.reddit.com/r/adventofcode/comments/rkhzkw/2021_day_20_how_i_imagine_he_must_feel_reading/)

I remember seeing another one about Eric being the Grinch smirking with a devilish smile at the camera after releasing this puzzle but I can't find it.

<sub>⇧ **4** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1v1i2ao/2021_day_20_in_review_trench_map/oynpta7/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oynpta7)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Jul 20, 2026, 16:16 UTC

I was a little bit confused this morning when I reread my original (Perl) code ("infinite blinkers"?), but then I looked at the initial rule and realized that all-zero -> 1 and all-one -> 0.

My solution simply monitored the current active extents after each generation, using a hash of "$x,$y" for cell storage (it cannot grow by more than two), then handled that inner region by picking up substr(), converting to octal and merge the three lines to get an index to lookup the result.

    for (my $iter = 0; $iter < 2; $iter++) {
        %board = gen();
    }
    my $part1 = scalar(keys %board);
    
    for (my $iter = 2; $iter < 50; $iter++) {
        %board = gen();
    }
    my $part2 = scalar(keys %board);

This actually ran in 4 seconds so I was happy with it, but then I also realized that this being a GoL superset, I should solve it with bitmaps.

Next idea: Invert the ruleset result for the first (odd) generation, this way the infinite part stays empty, then on the second (or any even) generation invert the 3x3 source group before looking up the result. This makes it easier to see how the active region grows.

With 50 generations, my input grows to 200 cells wide, so 256 would be a good size to work with, fitting in an AVX register or 4 64-bit chunks. As usual, I would process the map vertically so that I can reuse 6 of the 9 bits each time I drop down a line.

It would also be easy to use the vertical extent tracking to only process the active lines, right?

When I need a Rust challenge I'll come back to do this one properly!

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1v1i2ao/2021_day_20_in_review_trench_map/oyp4tlp/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oyp4tlp)</sub>

---

**[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Jul 20, 2026, 17:00 UTC

I found this one really satisfying. I love how a simple re-framing of whether you're on a light plane storing dark pixels or a dark plane storing light pixels makes the whole infinite storage problem disappear.

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1v1i2ao/2021_day_20_in_review_trench_map/oypf9za/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oypf9za)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jul 20, 2026, 12:28 UTC

This was one of my fastest part 2 solves. My git commit for part 1 even mentions that "I'm sure that part 2 will be 'run N iterations' with a larger N, so my part 1 is geared very much towards extensibility", at which point my next commit was a couple minutes later with only a larger offset to keep the grid from extending into negative points, and an additional line called to run to 3 to 50 complementing the original run from 1 to 2; and the biggest reason there were 2 minutes between commits was that the runtime was over 40 seconds due to the inefficiencies of my initial m4 solution. I later sped this day up to 7 seconds runtime, but suspect that I can get it even faster with techniques I have learned in the meantime.  Certainly a nice break after the difficulties of some of the other days (I still have day 19 hanging over my head at this time in 2021). And especially nice when I've done enough advent of code puzzles to guess correctly where the problem might head in part 2 before actually getting the part 1 star, although I admit that Eric can still pull some surprises on me.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1v1i2ao/2021_day_20_in_review_trench_map/oynspe6/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oynspe6)</sub>

> **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Jul 20, 2026, 13:01 UTC
>
> This part 2 was also one of my faster solves.  Day 19 was just barely faster... that script runs instantly even if part 2 required more code.  The original Perl part 2 for this one takes about 19s on the old hardware (the current version takes just over 1s).
>
> The fastest is day 6 (Lanternfish).... it beat out day 25 (apparently I took time reading and submitting that year).  I did the good solution first, so increase to 256 and its still instant.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1v1i2ao/2021_day_20_in_review_trench_map/oynyp1f/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oynyp1f)</sub>

> **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Jul 20, 2026, 16:18 UTC
>
> If you see my post you'll notice that the only work I did for part2 was to copy/paste the 4 lines for part1, fixing up the for loop indices and replacing $part1 with $part2, so this took almost no time at all. :-)
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1v1i2ao/2021_day_20_in_review_trench_map/oyp5h7t/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oyp5h7t)</sub>

> **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Aug 26, 2026, 01:41 UTC
>
> >I later sped this day up to 7 seconds runtime, but suspect that I can get it even faster with techniques I have learned in the meantime.
>
> Indeed - writing this to do 25 bits at a time via translit sped me up to 900ms (a constant 8 strings per row cuts the work from 1,181,700 individual points each querying a nine-point neighborhood, to instead just 60,400 queries of 9 25-byte strings).  I can't really go any denser: picking the 81 useful positions out of 9\*25 bytes requires 82 ASCII characters that aren't also special to m4.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1v1i2ao/2021_day_20_in_review_trench_map/p5x9ila/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p5x9ila)</sub>
