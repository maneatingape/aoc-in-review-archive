# \[2024 Day 20\] In Review (Race Condition)

`Other`

Today we're back in the computer near the CPU.  While the Historians search, we get challenged to a race by a program as part of the race condition festival, with the prize being a mutex.

The input is a 141x141 randomly generated maze.  What makes this one different is that all the dead ends have been filled in, except two.  Those two ends are the start and end of the race route.  In my input, they're slightly more than 20 apart (by Manhattan), and there's a big filled in section between them (much like the test case given in the description).

Since there is just one path, the rules of the race include the ability to cheat once, by ignoring collision detection for a number of picoseconds (2 for part 1, 20 for part 2).  Our task though isn't to actually find the best cheat available.  That's actually very easily done by looking at the input.  The start and end are so close, and the path from the start in mine immediately heads to a spot very near the end with a single wall to jump to it.  Instead we want to innumerate the number of cheats that save at least 100 picoseconds.

My initial quick solution for part 1 was to use BFS to find the path (I hadn't looked so closely to notice the lack of dead ends yet) going backwards from end to the start (although that's not really important, that was the choice I went with).  Along the way I create a hash map of the points on the path to the number of picoseconds to the end.  With that I just try jumping 2 squares in each direction from each point on the path and seeing if it's a valid cheat (is it in the hash and sufficiently closer to the end).

Once I saw what part 2 was, I could move on to designing something for it.  First thing was moving to the path finding getting me a list of the points from start to end (ultimately taking advantage of the lack of dead ends to gain some speed).  Here, the time we're at a point is encoded in the index of the list.  And with this, the grid can be tossed, as this comment says:

    # Done with grid, now using just the path:

And with that, I went with brute forcing things.  Two loops, one for the start of the cheat and the other for the end (which needs to be far enough away to consider checking:

    foreach (my $i = 0; $i <= $#path - ($targ + 2); $i++) {
        foreach (my $j = $i + ($targ + 2); $j <= $#path; $j++) {
            my $dist = abs($path[$i][0] - $path[$j][0]) + abs($path[$i][1] - $path[$j][1]);

            # Check allowed distance, and that we didn't lose too much time.
            if (($dist <= 20) and ($j - $i - $dist >= $targ)) {
                $part2++;
                $part1++  if ($dist == 2);
            }
        }
    }

And part 1 falls out as a special case.

It's not very fast, but it is simple.  And as I've said, 2024 I was quite sick in November and went into this year with a mindset of being willing to just take easy solutions so I could get to bed earlier.

⇧ **6** ⇩ (100% upvoted) · 💬 **12** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1xakayf/2024_day_20_in_review_race_condition/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1xakayf>

---

**💬 Comments** (12 archived) · Sort by: **Top**

---

**[u/Boojum](https://www.reddit.com/user/Boojum/)** · Oct 20, 2026, 07:27 UTC · edited Oct 20, 2026, 07:31 UTC

Rather than brute force it, if you've stored the distance, i.e. index, along the path (or the distance to the end, in your case) by coordinate instead of the coordinate by index, then you can just check within a diamond centered around each step that's somewhere on the path.

In my code I had:

    for dy in range( -r, r + 1 )
    for dx in range( -r + abs( dy ), r - abs( dy ) + 1 )

for iterating the offsets within the diamond, where `r` was the radius, 2 or 20.  (I could have clipped that to the grid boundary, but didn't bother.)

<sub>⇧ **6** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xakayf/2024_day_20_in_review_race_condition/phumhc0/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_phumhc0)</sub>

> **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Oct 20, 2026, 08:50 UTC
>
> I also went with the point to point comparison along the length of the path, this was definitely a day where off-by-one was a strong possibility so I picked the approach that I thought would be easier to debug.
>
> There's an interesting cut-off point for which approach actually counts as brute-forcing, since path-to-path checks are O(n\^2) on the path length and diamond checks are O(r\^2) on the diamond radius. For my input the shortest path is \~9,500 steps, so the switch-over point between the approaches is a diamond radius of \~70. I'm undecided whether it would have been neat or annoying if Eric had put the Part 1 and Part 2 constants on either sides of the cut-off :)
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xakayf/2024_day_20_in_review_race_condition/phuvily/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_phuvily)</sub>
>
> > **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Oct 20, 2026, 09:40 UTC
> >
> > The thing about the path-to-path checks is that there's more information there so there's potential for something smart.  When you're going along looking at destinations, each one is one move away from the previous... so you might be able to do things with precalculation and detecting when things step out of range, to prune or jump over sections.  Stuff that might take it out of brute forcing... because the reason I didn't do just extend the part 1 diamonds is because I considered that brute forcing and wanted something that felt less like brute forcing.
> >
> > <sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xakayf/2024_day_20_in_review_race_condition/phv13mo/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_phv13mo)</sub>
> >
> > > **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Oct 20, 2026, 15:23 UTC · edited Oct 20, 2026, 15:27 UTC
> > >
> > > That's what made my path-to-path check faster than a half-diamond search. The key observation to reduce the number of comparisons made is that if the points at time\[0\] and time\[100\] are separated by Manhattan distance D, and that distance D is larger than 20, than the next soonest time that can possibly have a D of 20 or less is at time\[100+D-20\]. By skipping ahead on the path where possible, my code ends up checking only around 2.2 million start/end pairs from the path, rather than the full-blown (9369-100)\*(9368-100)/2=4.3 million possible pairings of my path with 9369 points, when separated by at least 100 steps of time.
> > >
> > > <sub>⇧ **4** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xakayf/2024_day_20_in_review_race_condition/phwmgbx/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_phwmgbx)</sub>
> > >
> > > > **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Oct 20, 2026, 15:31 UTC
> > > >
> > > > Neat, that's a great observation!
> > > >
> > > > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xakayf/2024_day_20_in_review_race_condition/phwo159/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_phwo159)</sub>
> > >
> > > > **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Oct 21, 2026, 05:24 UTC
> > > >
> > > > Yeah, I was thinking about it today, and the potential for maybe precalculating the next time the path crosses the same diagonal... with some hope of jumping with that when you leave the diamond.  But that doesn't necessarily get you back to the diamond (just to the "half" with it).  And so I was thinking about how to potentially get closer from there, and realizes that if I'm testing a point that's too far out, and I know the distance only changes by 1, then jumping by the excess would probably do at least some partial good.  And testing that... more than 12x faster.  It is pretty much instant now.
> > > >
> > > > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xakayf/2024_day_20_in_review_race_condition/19rf3zzn80vpf/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19rf3zzn80vpf)</sub>
> >
> > > **[u/Boojum](https://www.reddit.com/user/Boojum/)** · Oct 20, 2026, 10:11 UTC
> > >
> > > Yeah, I think there's potential for a good hybrid solution, since, as you say each one is one move away from the previous.  Instead of checking the current position against either the full path *or* the full diamond, if you've got iterable hashed sets, you could maintain an active set of just the points on the path that are within the diamond, and add or remove them incrementally with each step as the frontier moves.  I.e., if you take a step to the east:
> > >
> > >        -+
> > >       -..+
> > >      -....+
> > >     -......+
> > >      -....+
> > >       -..+
> > >        -+
> > >
> > > remove any path cells at the `-` positions from the active set and add any path cells at the `+` positions.  Then check the current position against everything within that active set.  So still kind of a path-to-path check, but more path-to-active-path-subset.
> > >
> > > Could be interesting to try.
> > >
> > > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xakayf/2024_day_20_in_review_race_condition/phv4s6k/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_phv4s6k)</sub>
> > >
> > > > **[u/maneatingape](https://www.reddit.com/user/maneatingape/)** · Oct 20, 2026, 11:09 UTC
> > > >
> > > > Optimizing the diamond shape for part two is the approach I took:
> > > >
> > > >       #        .
> > > >      ###      ...
> > > >     ##P## => ..P##
> > > >      ###      ###
> > > >       #        #
> > > >
> > > > Since we sweep left to right, top to bottom the missing squares have already been checked by previous passes.
> > > >
> > > > <sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xakayf/2024_day_20_in_review_race_condition/phvciz6/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_phvciz6)</sub>

> **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Oct 20, 2026, 09:06 UTC
>
> That's basically what I did for part 1 (where I was indexing the hash by coordinates... point to distance), only extended to bigger diamonds.  That's pretty much brute force too.  
>
> I switched it up because brute forcing pairs of points that are both always on the path and far apart seemed a better than scanning destinations that aren't valid because the destination is a wall, obviously too close on the path, backwards, or out of bounds.  I never check those, all the pairs I check have a strong potential to be shortcuts.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xakayf/2024_day_20_in_review_race_condition/phuxald/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_phuxald)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Oct 20, 2026, 11:41 UTC

One of the year's more CPU-intensive solutions in m4; my current best runtime is around 9 seconds. Part 1 is easy to do alongside part 2.

My initial solution was 19 seconds with a pseudocode of '
foreach Manhattan distance 2..20: foreach grid point: if source is on path: scan along the rightmost two diagonals of the distance-sized diamond around that point for viable destinations'. With no change in the amount of comparisons, I then sped it up by rearranging my loop order to make the innermost loops occupy fewer m4 macros, down to 13 seconds with '
foreach defined grid point: foreach Manhattan distance 2..20: scan two diagonals of grid'. Both variants scanned around 9400 path points times up to 418 Manhattan neighbors, and tracing showed about 3.9 million calls to see if the two points were both on path before 1.7 million calls to see if that cheat saved 100 or more picoseconds.

But my best algorithm did a hybrid pairwise scan, along the lines of 'foreach defined grid point: scan path from d+102 to end for pairs, by computing Manhattan distance, but any time distance > 20, skip ahead distance-20
points of the path'. It avoids having to determine if the destination is a wall, and the skipping forward can jump by quite a bit over the portions of the path that are well outside the Manhattan diamond. Tracing showed only 2.2 million Manhattan distances computed, and only 1.1 million checks for whether the cheat saved more than 100 picoseconds.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xakayf/2024_day_20_in_review_race_condition/phvh43u/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_phvh43u)</sub>

> **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Oct 20, 2026, 20:33 UTC
>
> I did (very briefly...) consider doing part1 and part2 at the same time but guesstimated that since p1 only check \~1% of the p2 pairs, the extra code to verify if a pair was inside p1 would add more or less the same overhead as doing two full passes.
>
> I actually duplicated the entire code (copy-pastaed), then replaced +-2 with +-20, in hindsight extracting this into a separate function would probably cause clang to inline both calls, so effectively giving the exact same result with half as many code lines... :-(
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xakayf/2024_day_20_in_review_race_condition/19regamh5hg1w/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19regamh5hg1w)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Oct 20, 2026, 10:15 UTC · edited Oct 20, 2026, 10:35 UTC

One of the few I remember so well that I don't have to check my code!

First Perl version did BFS from both ends, generating two sets of numbers, even though that's not needed if we don't have any dead ends.

Ditto Rust, but I spent a bit more time pondering ways to improve the shortcut finding.

I ended up brute forcing it, trying all target cells within a 2/20 Manhattan distance, incrementing the count if the savings was 100+.

EDIT: I actually extended the grid by 19 '#' cells in all directions, just to allow me to disregard the boundaries when looking for shortcuts. I also used a flat map, so I had to convert a few times back & forth between linear position and (x,y), basically once per line in the diamond shape. This was easier than to try to increment the linear pos by STRIDE-1 when stepping down along the top half, then STRIDE+1 for the second part.

My shortcut finder was still very much brute force in that I scanned all cells inside the grid, if on the forward BFS path (dist != u16::MAX), try all inside diamond offsets into the reverse BFS path. Both of these distance grids were initialized to grid = vec!\[u16::MAX;gridsize\], then the BFS would set the non-wall cells to the distance instead.

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xakayf/2024_day_20_in_review_race_condition/phv581g/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_phv581g)</sub>
