# \[2022 Day 15\] In Review (Beacon Exclusion Zone)

`Other`

In order to track the distress signal we engage a system of sensors and beacons.  Much like day 19 of 2021, but simpler.  Unlike that one we don't have to find the actual coordinates... we get those for each sensor and the closest beacon we can see.  The unlisted information we need is simple the distance between the two (which is Manhattan), which will be useful for establishing the exclusion zones needed to find the answers.

I remember this one because I had a Doctor's appointment early the net morning.  So I did part 1 very quickly... I went though and filled a hash with all the points in a scanner range:

    $hash{$_}++  foreach ($x - $dist .. $x + $dist);

This involved some ugly copy past code to handle the cases for above, below, and on the line.  And after running through everything:

    delete $hash{$_}  foreach (keys %beacons);
    print "Part 1: ", scalar %hash, "\n";

The problem description nicely showed a beacon on the test case line not being counted, so I knew that I should probably assume that the input has that too.

This takes about 8 seconds to run... 4 of which are after it's printed out the result.  That's system clean up of a big a hash for you.

The thing about part 2 is that there was an ice storm that night, and still freezing rain that morning.  And the result was that I took a fall shortly after exiting the house.  I still went to the appointment... I didn't really know how banged up I was until I got there.  There was some nasty bruising, possibly a concussion, and some pain for the next few days.  So when I finally got home, I wasn't really in the best shape to do a good solution.  I had had some ideas on what I wanted to do, involving rotating the diamonds in some way to deal with squares instead.  But I wasn't really in the condition to do that, so I went with the thing that wouldn't require any thought and definitely would work.  I just merged ranges on the raster lines and then looked for the hole.  It takes over 2 minutes to run, but it was simple, and allowed me to submit an answer, and take the rest of the day off.

So this one had been on the TODO list for a long time, and I got to finally do something better with it at the end of July.  So I started just by coding the better scanline just with the diamonds... they change every line of 4 million, but a few are active at any time (moving out and then in), and that results in things only taking about 13 seconds.

But the real solution that I had made the TODO for back on the initial day was to square the diamonds.  Rotate them so the scanline will work effectively (and skip most of the lines).  The problem being that the rotation matrix involves 1/sqrt(2) (the sin and cos of 45 degrees).  And I don't like going outside of integers for AoC.  So the result is using a rotation matrix multiplied by sqrt(2) (and so it scales by that in each direction):

    sub rot { my ($x,$y) = @_; return( [$x + $y, $y - $x] ) }

The trick being that by doing a second one (ie the inverse rotation), results in a scale factor of 2 in each dimension, which is a nice integer that can be divided out then:

    sub rot_inv { my ($x,$y) = @_; return( [($x - $y) / 2, ($y + $x) / 2] ) }

And so I use these to rotate the initial diamonds into squares.  Then I can do a scanline vertically to track the active squares, and then did similar for the horizonal (pretty much exactly what I did for Firewall Rules in 2016, where we also needed to find the missing values in a set of ranges).

And so this one finally has a decent solution.

⇧ **4** ⇩ (84% upvoted) · 💬 **10** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1vowex4/2022_day_15_in_review_beacon_exclusion_zone/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1vowex4>

---

**💬 Comments** (17 archived; Reddit counted 10) · Sort by: **Top**

---

**[u/TheZigerionScammer](https://www.reddit.com/user/TheZigerionScammer/)** · Aug 15, 2026, 16:03 UTC

I had a solution that I thought was clever but wasn't nearly as clever as some of the solutions I found on the megathread. For Part 2 I wrote a function that checks if a given square is within range of any scanner and then checked every square that was one space further than the perimeter of any scanner's range, which worked because if there was only one space not covered by the range of any scanner then it had to be one space further away than the range of at least one scanner. But this still took my program a couple of seconds and some other came up with the line intersection solutions that solved the problem instantly.

At least someone in the megathread responded to my solution saying I taught them how generators worked so that felt good.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1vowex4/2022_day_15_in_review_beacon_exclusion_zone/p3v1i7z/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p3v1i7z)</sub>

> **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Aug 15, 2026, 17:29 UTC
>
> A solution is a solution! Anything under a handful of seconds is perfectly respectable, and running round the perimeter is a neat idea.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1vowex4/2022_day_15_in_review_beacon_exclusion_zone/p3vjx7l/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p3vjx7l)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Aug 15, 2026, 10:47 UTC

I had 3 git commits for this day - a first one stating that I got a wrong answer for part 1 because I started with semi-golfed code to do an O(n) pass to output all the ranges, then manually sorted that output noticed that they mostly overlapped, but forgot to change my code to run the ranges on 2000000 instead of 10 of the example, before getting the star one minute later. My next commit added a golfed O(n<sup>2</sup>) bubble sort and range merger, to automate the work that I had done by hand (my input had 40 lines, although I saw someone else with only 25; for a bubble sort, 40\*40 is a lot bigger than 25\*25, but in practice, with range merging, the sort behaves a lot closer to O(n) either way). Then my third commit for the part 2 star was a day later; less golfed but no less sparse on the comments - it took me reading the megathread for my own comment to reverse-engineer what the part 2 additions were doing, since I didn't leave any documentation in the code comments or my git commit. And since that code completed in 10ms, I never revisited the problem until this week, not even realizing that I had left in my golfed translit range expression that I normally avoid, instead of being portable to BSD m4. But since the golfed code is close to 1000 bytes, it is nowhere near fitting in a punchcard, so I'm not posting it here.

Per the megathread, I was stoked that I solved part 2 in an O(n) pass without reading anyone else's solution, even if I took more than a day to get there. I basically computed four lines for one beyond each of the diamond bounding boxes (what I called the two diagonal lines with +1 slope: x+y+-(r+1), and the two differential lines with -1 slope x-y+-(r+1), where r is the Manhattan distance from the scanner to its beacon), and created a histogram of how many scanners visited each line by using a bitmask 1 for lower, 2 for upper, and only focusing on the lines in the final sets that had a value of 3. For the example problem, this results in diagonals of 13, 15, or 25; and differentials of 11, 3, or -7. A 3x3 pairing means I would then need to test up to 9 different intersections to see which one of those intersections is in range of the 20x20 box and also truly out of range of all scanners - but I never wrote that code, because for my input file, there was exactly one diagonal and one differential line that matched both a lower and upper edge of (at least) two different scanners. So I guessed that the one intersection must be the answer (relies on an unstated assumption that the answer is not on the edge of the bounding box, where it is possible to have an uncovered point with fewer than four nearby scanners) and got my second star without ever solving the example.

It's only now that I'm revisiting the problem that I see my approach matches what you describe as rotating the coordinates by 45 degrees to get the overlapping orthogonal lines, find their intersections, then rotating those back by 45 degrees more for the answer. I never actually thought of my solution in terms of rotations, but now that you mention it, I see how the math lines up - the formulas I came up with by hand for the diagonal lines, and the solution to the line intersections, happen to be identical to the matrix for 45 degree rotation.  And in terms of optimizations, there's several approaches for computing the set of interesting lines. For n of 40, keeping two unsorted lists of up to 40 elements and doing pairwise comparisons is still only 1600 checks for which lines are interesting, and small enough that cache locality may prove faster for that O(n<sup>2</sup>) search, vs. sorting the lists with O(n log n) effort before doing an O(n) two-pointer sorted walk, or spending the memory and computation overhead of creating two hash sets for an O(n) intersection, or even my O(n) approach of one hash map per slope plus a bitmask value where the bitmask itself determines the intersection of a line being used as both upper and lower element of two scanners.

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1vowex4/2022_day_15_in_review_beacon_exclusion_zone/p3thk6i/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p3thk6i)</sub>

> **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Aug 17, 2026, 12:05 UTC
>
> >But since the golfed code is close to 1000 bytes, it is nowhere near fitting in a punchcard, so I'm not posting it here.
>
> My golfed version is now at 681 bytes, fitting in 9 lines for GNU m4 (the megathreads like to mention fitting in a 5-line output for direct listing, so I still won't list it here. A [repo link](https://repo.or.cz/aoc_eblake.git/commitdiff/c8052890f18) instead, although I may be switching to a different online repo as AI bots have been degrading the capabilities of [repo.or.cz](http://repo.or.cz) and I've also learned that political geofencing has meant IP addresses originating from some countries are unable to browse it at all).
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1vowex4/2022_day_15_in_review_beacon_exclusion_zone/p47chil/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p47chil)</sub>
>
> > **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Aug 18, 2026, 18:33 UTC
> >
> > With the insight here, I revisited my golf solution to hard-code exactly one range and one beacon on the line for part 1, and got rid of some bounds checks for lines in part 2 while still ending up with code that solves my particular input. Definitely more fragile, and assumes more about the input files than before, but all's fair in golfing! Runtime is still under 10ms, but more impressively, my solution is now 449 bytes.
> >
> >     define(d,$0efine($@))d(l,i($1<0,-)($1))d(m,i($1>$2,$@))translit(z(0,0,include(
> >     I)),d(i,$0felse(e($1),1,sh$0ft($@)))d(T,`i($7>$8,`m($1,$7+~$8-$3),m($2,$3+$7-
> >     $8)',`$1,$2'),F($3+$4,$7,0)F($3-$4+2*Y,$7,2)')d(Y,2000000)d(z,`i(1$4,e($2+$1-1)
> >     `e(2*(z0+z2)+(z0-z2)/Y)e((z0-z2',`z(T($@,(l($5-$3)-~l($6-$4)),l(Y-$4)'))').:
> >     =-y,(,)d(F,D(e($1+$2),$3,1)D(e($1-$2),$3,2))d(D,`d($2$1,e(0defn(
> >     $2$1)|$3))i(defn($2$1)-2,`d(z$2,($1-$2*Y))')')d(e,$0val($@)))%Y/2,,6)
> >
> > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1vowex4/2022_day_15_in_review_beacon_exclusion_zone/p4gw6j3/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p4gw6j3)</sub>

---

**[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Aug 15, 2026, 13:48 UTC

Your mention of 45 degrees gave me an idea that I'm sure should work, but a rough test seems to suggest otherwise.

Thinking out loud here, the rotating and scaling should be equivalent to protecting everything onto new basis vectors [1,1], [1, -1]. My idea was at first to form line equations in the new space for all of the extents, then compress the space by mapping onto unique x' and y' axis values, fill in the smaller space and look for the empty cell.

Then I thought: if there's one empty 1x1 cell and the input is nice, there should be exactly one pair of values on each of the x' and y' axis which are 1 different and that gives you where the missing beacon is. Runtime would be pretty much two sorts of arrays of size 64.

But a very quick check on one axis, I can't see a pair that's 1 different. So either my idea is incorrect somewhere, or I've just messed up calculating the line equations for the half spaces somewhere.

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1vowex4/2022_day_15_in_review_beacon_exclusion_zone/p3ua7g1/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p3ua7g1)</sub>

> **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Aug 15, 2026, 14:26 UTC
>
> Try 2 different. The odd point out is r+1 from two separate scanners. So if the scanners reach 5 and 7 in your projection, the beacon is at 6.
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1vowex4/2022_day_15_in_review_beacon_exclusion_zone/p3uhkj9/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p3uhkj9)</sub>
>
> > **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Aug 15, 2026, 14:31 UTC
> >
> > My closest pair along the one axis I've tested are \~2,000 apart, so I've definitely messed up something :)
> >
> > At least you've not said "that won't work", so I'll work through this evening and see where I've gone wrong - I was doing it in a rush this morning.
> >
> > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1vowex4/2022_day_15_in_review_beacon_exclusion_zone/p3uie4a/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p3uie4a)</sub>
> >
> > > **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Aug 15, 2026, 15:59 UTC
> > >
> > > My interpretation without rotation: if I have a scanner at (5,6) with radius 3 (Manhattan distance to nearest beacon), then my four diamond points are (2,6), (5,9), (8,6), and (5,3). There are four lines connecting those points, two with slope 1 and two with slope -1. The line from (2,6) to (5,9) is y=x+4 in slope-intercept form; and any beacon just beyond that line would be on the line from (1,6) to (5,10) or y=x+5. And for x0=5 and y0=6, -4 is x0-y0-r, and -5 is x0-y0-(r+1). The other slope 1 line between (5,3) and (8,6) is y=x-2, or just beyond from (5,2) to (9,6) at y=x-3, or solve for 3 as x0-y0+(r+1) If another scanner has x1-y1+r+1 at -5 or +3, then the beacon could share that slope 1 line with scanner 0. The -1 slope lines are similar, with x+y instead of x-y combined with positive or negative (r+1). Once I have the set of 1-slope and -1-slope lines from all four sides, the beacon will be at one of the intersections of those pairwise line combinations. And the inputs are nice enough (nicer than the example) that there was only one such pair for my input.
> > >
> > > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1vowex4/2022_day_15_in_review_beacon_exclusion_zone/p3v0pso/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p3v0pso)</sub>
> > >
> > > > **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Aug 15, 2026, 17:13 UTC
> > > >
> > > > I figured out what mistake I'd made: I pushed out the near and far planes by range\*\[1,1\] and -range\*\[1,1\], the Euclidean distance instead of the Manhattan distance (range\*\[1,0\] & -range\*\[-1,0\]) so all of my dot products were 1-sqrt(2) (\~41%) larger than they should have been.
> > > >
> > > > Correcting that and sure enough, there's exactly one pair on the rotated x-axis that's 2 apart and one pair on the rotated y-axis that's 2 apart.
> > > >
> > > > I suppose I could generalise the solution so that it checks all combinations of pairs that are 2 apart, but I'll bet everyone's input is nice in this regard.
> > > >
> > > > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1vowex4/2022_day_15_in_review_beacon_exclusion_zone/p3vghde/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p3vghde)</sub>

> **[u/ednl](https://www.reddit.com/user/ednl/)** · Aug 15, 2026, 17:59 UTC
>
> Yes on the rotation. My functions:
>
>     // Rotate left by 45 deg + dilation by sqrt(2)
>     // [[1,1],[-1,1]].(x,y) = (x+y,-x+y) = (x+y,y-x)
>     Vec rotleft(const Vec v) {
>         return (Vec){v.x + v.y, v.y - v.x};
>     }
>     // Rotate right by 45 deg + contraction by sqrt(2)
>     //    [[1,-1],[1,1]].(x  ,y  )/2 = (x-y    ,x+y    )/2
>     // or [[1,-1],[1,1]].(x+y,y-x)/2 = (x+y+x-y,x+y-x+y)/2 = (2x,2y)/2 = (x,y)
>     Vec rotright(const Vec v) {
>         return (Vec){(v.x - v.y) >> 1, (v.x + v.y) >> 1};
>     }
>
> And my annotations of how to search for "1 between":
>
>     //           S                            S'
>     //                        |       %
>     //                        |     %   .   .   .
>     //   |                    |       %   #   #   r
>     // - + - - % % - -        |     %   .   #   #
>     //   |   % % .       =>   + - - - % - # - S - #
>     //   | % % . # .          |     %   .   #   #
>     //   % % . # # # .        |       %   l   #   #
>     //   % . l # S # r        |     %   .   .   .
>     //   |   . # # #          |       %
>     //   |     . #
>     //
>     // NB: y increases downwards!
>     // So, the ranges of sensors s1 and s2 are 1 apart if:
>     //   s1.l'.x - 1 == s2.r'.x + 1
>     //   s1.r'.x + 1 == s2.l'.x - 1
>     //   s1.l'.y + 1 == s2.r'.y - 1
>     //   s1.r'.y - 1 == s2.l'.y + 1
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1vowex4/2022_day_15_in_review_beacon_exclusion_zone/p3vqfg8/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p3vqfg8)</sub>

> **[u/ednl](https://www.reddit.com/user/ednl/)** · Aug 18, 2026, 11:35 UTC
>
> I'm now revisiting day 15 and for my input, the ranges for part 1 all overlap! So I'm left with only 1 range (x1,x2) and I could just as well have determined the minimum and maximum x values of the ranges touching y=2000000. Of course that doesn't even work for the example. But is it also true for your inputs? Cc. OP and some regulars [/u/musifter](https://www.reddit.com/user/musifter/) [/u/e\_blake](https://www.reddit.com/user/e_blake/) [/u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)
>
> I'm tempted to just go with it because it works for *my* input and that's what counts. Also I had already implemented the "rotate, look for squares 1 apart" strategy for part 2 which also doesn't work for the example (comes up with multiple solutions when not doing extra checks).
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1vowex4/2022_day_15_in_review_beacon_exclusion_zone/p4ed5vn/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p4ed5vn)</sub>
>
> > **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Aug 18, 2026, 13:27 UTC
> >
> > My input (and I suspect everyone's) has beacons outside 0 to 4 million, but all scanners are inside the square. Logically, a gap in ranges is possible only when you have scanners on both sides of the gap that did not overlap. So, given all scanners are in bounds, there are no gaps left of 0 or right of 4 million. And part 2 guarantees that there is at most 1 gap between 0 and 4 million, but only if the y coordinate of your part 2 answer is 2 million. So yes, it is a valid optimization to just track min-max rather than doing range merging. Just remember to not count any beacons on the line (and here, I suspect every input has at least one such beacon, but I don't know if anyone has more than one).
> >
> > <sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1vowex4/2022_day_15_in_review_beacon_exclusion_zone/p4exuib/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p4exuib)</sub>
> >
> > > **[u/ednl](https://www.reddit.com/user/ednl/)** · Aug 18, 2026, 13:37 UTC
> > >
> > > Ah yes, thanks. My input had only 1 unique beacon on the line but repeated 4 times, so I did:
> > >
> > >         if (by == Y) {  // beacon on horizontal line of interest?
> > >             for (int i = 0; i < m; ++i)
> > >                 if (beacon[i] == bx)
> > >                     goto dupe;
> > >             beacon[m++] = bx;  // save unique x-coordinate
> > >         }
> > >     dupe:;
> > >
> > > (with room for 2 in an attempt to seem interested in a general solution). Source https://github.com/ednl/adventofcode/blob/main/2022/15.c
> > >
> > > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1vowex4/2022_day_15_in_review_beacon_exclusion_zone/p4ezvn8/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p4ezvn8)</sub>
>
> > **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Aug 18, 2026, 14:16 UTC
> >
> > Not only does that also work on my input, I think Eric might have been super extra nice with the input.
> >
> > If you were to do maxX - minX for the minimum X and maximum X out of the ranges intersecting with the target line, you would have an off-by-one error and be too low by 1. Except there's a single detected beacon in the target line within that range which lowers the answer by 1 and makes that calculation work.
> >
> > Do you likewise have a single beacon on that row?
> >
> > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1vowex4/2022_day_15_in_review_beacon_exclusion_zone/p4f8d18/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p4f8d18)</sub>
> >
> > > **[u/ednl](https://www.reddit.com/user/ednl/)** · Aug 18, 2026, 14:25 UTC
> > >
> > > Yep: https://www.reddit.com/r/adventofcode/comments/1vowex4/2022_day_15_in_review_beacon_exclusion_zone/p4ezvn8/
> > >
> > > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1vowex4/2022_day_15_in_review_beacon_exclusion_zone/p4fach5/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p4fach5)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Aug 15, 2026, 14:50 UTC

I don't remember this one at all, I can see that I wrote two totally different versions, [aoc.pl](http://aoc.pl) and [aoc-tail.pl](http://aoc-tail.pl), where the latest tried to use fork() to multi-thread the searching, but it seems to fail.

The first solution was one of my slowest, taking 44 (!) seconds, but at least it does work. :-)

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1vowex4/2022_day_15_in_review_beacon_exclusion_zone/p3umbzx/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p3umbzx)</sub>
