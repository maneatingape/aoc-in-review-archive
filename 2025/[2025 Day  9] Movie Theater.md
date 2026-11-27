# \[2025 Day 9\] In Review (Movie Theater)

`Other`

Sliding down a fire pole, we arrive at the North Pole movie theater.  Where we find the Elves decorating with floor tiles.  Which come in three colours: red, green, and "never red nor green". 

The input is a list of coordinates of the red tiles (just short of 500 in my input).  These are 2D with values in the range of about 1800-99000 in my input.  The first thing that stands out is that adjacent pairs in the list share a value in one of the coordinates, and this alternates (and loops at the bottom).  That's even easier to see in the test case given... and is an immediate sign that this is a polygon made up of right angles.  Which is where the green tiles come in (they're the non-red tiles of that polygon... the connecting lines and the filled center).  There are other less obvious properties.

My initial solution for part 1 was to brute force it.  Two nested loops with the "triangle pattern" to compare all pairs of red tiles.  This resulted in the second fastest part 1 of this year for me (day 5 was faster).  Part 2 took much longer.

Part 2 wants the largest rectangle, still with 2 opposite red tile corners), that only has red and green tiles (ie is contained in the polygon).  If you visualize the polygon, you'll see that it is suggestive of a movie theater... oval with a notch for a center aisle.  This can be used to cheese things.  I didn't do that though.  As I've said before, finding if a point is inside a polygon was one of the first tasks I did as a professional programmer, so I'm happy to do it out of nostalgia.

I did some sanity checking (there were `die`s for this originally) and discovered that the input also has no row or column with more than one edge, and that no edges are adjacently parallel.  When reading in I regularized the coordinates in `@lines`, and stored the horizontal and vertical ones in different sets (indexed by row or column):

    for (my $i = -1; $i < $#input; $i++) {
        my @x = minmax ($input[$i][X], $input[$i+1][X]);
        my @y = minmax ($input[$i][Y], $input[$i+1][Y]);

        push( @lines, [[$x[0],$y[0]], [$x[1],$y[1]]] );

        # ASSERT: Assuming only 1 interval in a given row or col (so no list needed)
        # ASSERT: None of these are adjacent and parallel, forming a 0-width channel
        if ($input[$i][Y] == $input[$i+1][Y]) {
            $horz{$input[$i][1]}->@* = @x;
        } else {
            $vert{$input[$i][0]}->@* = @y;
        }
    }

Note the starting at -1 to close the loop.

By sorting the verticals:

    my @vertKeys = sort {$a<=>$b} keys %vert;

I now had the basics to do the standard line-crossing algorithm.  In my case, for simplicity, it was tracing the horizontal line from 0 to the point checking the verticals along the way to see if we crossed them.  There are special cases for when you hit a line exactly to worry about, because it could be one of these four situations:

        |     |               |                |
     -> #-----#    #-----#    #-----#    #-----#
                   |     |          |    |

In the first two, you don't actually change from being inside to outside, but in the last two you do.  One way to do this is to pretend that you're slightly off center.  Say just above the line, in which case the line counts would be 2, 0, 1, and 1... the correct parities.  You could also just check if the lines on the ends go in the same or different directions.

How does this help us?  It's simple and quick to use it to test the other two corners of the rectangle as an early prune (after the prune to see if the area (calculated for part 1) is big enough):

        next if ($area <= $part2); # not a candidate (too small)

        # check if other corners are inside the polygon
        next if (!&inside($input[$i][X], $input[$j][Y]) or !&inside($input[$j][X], $input[$i][Y]));

How effective is this?  Well, I did a special profiling version to count and test things:

    total boxes: 123256
    area pruning: 52943
    corner pruning: 69889

So only a little over 400 boxes actually needed testing for having chunks cut out of them with other edges.  Since things were pruned down so much, I was fine with brute forcing the last bit... testing if any lines intersect the internal box (which must result in some be cut out):

    foreach my $line (@lines) {
        next BOX if (intersect( \@rect, $line ));
    }

It runs in 2s on old hardware.  If I wanted to speed it up there are many places.  Or I could just code up a sweep-line version like my TODO for this says.  That should be really fast.

I do remember having an embarrassing bug with this one... in the area function, but it still got the right answer for part 1.  So I spent a log of time discovering the correct rectangle for part 2 and getting the wrong answer, because I wasn't looking at part 1 code I thought worked.  It wasn't until I finally went to "check EVERYTHING" that I found that, and when I did I got the answer correct immediately.  I don't have access to my commit log right now, but I'm guessing that it had something to do with misplaced parens and/or abs (because the coordinates for part 1 are nicely ordered, but part 2 the order is crossed (the largest X is in one, the largest Y in the other)).

For dc, part 1 was easy and so I managed to keep keep the streak going:

    tr ',' ' ' <input | dc -f- -e'[sm0]sS1[1+d3Rr:yd3Rr:xz1<L]dsLxd;xrd;y1:yr1:xr[d1-[d;xrd;y4Rd;xrd;y4R-d*v1+5R4R-d*v1+*dlm<Ss.r1-d0<J]dsJx+1-d1<I]dsIxlmp'

So maybe I should do a scanline solution for part 2, as that approach should be better for dc.

⇧ **3** ⇩ (71% upvoted) · 💬 **7** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1xrk3uu/2025_day_9_in_review_movie_theater/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1xrk3uu>

---

**💬 Comments** (7 archived) · Sort by: **Top**

---

**[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Nov 9, 2026, 10:13 UTC · edited Nov 9, 2026, 10:28 UTC

I always thought of this one as a Pac-Man shape rather than a movie theatre, but I can see how it can also be a central aisle.

For this one I do a first sweep through all pairs of points, storing the set of 'walls' to the north, south, east and west against each column/row, depending on the type and orientation of each point. Second sweep finds the closest wall for each point and then a final all-pairs sweep calculates all rectangles where the nearest walls for each point is compatible with a rectangle. Total complexity is roughly O(n\^2) + O(n.logn) + O(n\^2), but that was fast enough for a runtime under 1s on the Pi Zero.

I think for the Pico I'm going to have to exploit the known structure of the input and cheese it.

EDIT: Looking at the sizes and running some numbers it turns out I should be able to fit everything in to \~36kb, so maybe I won't need to cheese it after all.

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xrk3uu/2025_day_9_in_review_movie_theater/19sdd73v3ehtt/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19sdd73v3ehtt)</sub>

---

**[u/ednl](https://www.reddit.com/user/ednl/)** · Nov 9, 2026, 10:33 UTC

This was an atypical puzzle where it really, *really* pays if you inspect the input. I noticed the horizontal-vertical alternation and, when scrolling, that the number sizes weave in and out. So there was definitely structure. I dumped it in a spreadsheet, made an XY-graph and decided that this was all part of solving the puzzle. No need to pretend I didn't see it, just get the coordinates at the end of the hallway and look around a bit (but this time programmatically) for a good opposing corner.

I originally brute-forced part 1 with a triangle of all pairs but changed that to "look for a good diameter inside the circle": for all points, try the strictly opposing point = index +N/2, and look around there for an arc of 1/16th of the circle (somewhat arbitrary, from the 4 diameters of a compass).

    const int bw = n / 16;  // bandwidth
    int64_t largest = 0;
    for (int i = bw, k = i + (n - bw) / 2; i < n; ++i) {
        for (int j = i - bw; j < i; ++j) {
            const int64_t area = rectarea(red[j], red[k]);
            if (area > largest)
                largest = area;
        }
        if (++k == n)
            k = 0;
    }

The circle is big enough that (almost) opposing corners don't have to worry about overlapping line segments.

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xrk3uu/2025_day_9_in_review_movie_theater/19sde3ogog0xs/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19sde3ogog0xs)</sub>

> **[u/ednl](https://www.reddit.com/user/ednl/)** · Nov 9, 2026, 10:42 UTC
>
> Oh, and when I got the same answer that I already knew was correct, I didn't bother finetuning the "look around" loop for the start- and endpoints of the series. In the code above, not every combination is tested around i=0 and i=N-1. One solution I thought about was extending the points array by simply copying the first n/16 points to the end, to avoid split loops and/or modulo arithmetic.
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xrk3uu/2025_day_9_in_review_movie_theater/19sdehcd4cv5w/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19sdehcd4cv5w)</sub>

---

**[u/TheZigerionScammer](https://www.reddit.com/user/TheZigerionScammer/)** · Nov 9, 2026, 12:33 UTC

For mine, I had tried several methods that I thought would work filter out rectangles in Part 2 (is there another red tile within the bounding box? Are the two corners facing the same direction? Turns out neither of these are effective.) Without knowing what the shape of the polygon was the only thing I could think of was to detect whether or not one of the lines of the polygon intersected the line of the bounding box. This detection was pretty unwieldy but it worked to find the answer. I had made an optimization though, if the Part 1 answer of two pairs of points is already smaller than the biggest box found to be valid for part 2, then it skips checking the line-crossing algorithm entirely. But I realized that this masked a flaw in my approach, nothing about my detection method prevented the algorithm from passing a bounding box was entirely outside of the polygon instead of inside of it. Luckily there were no fully exterior bounding boxes that were bigger than the answer so it didn't matter.

I think I know what you did with the bug you discuss in the last part of your post, because I think I did it too. My area calculation line in my program is

>Area = ((abs(AX-BX)+1)*(abs(AY-BY)+1))

But I accidentally put the "+1" inside the absolute value function instead of outside of it, which didn't affect the answer in Part 1 because the value of the first coordinates were both larger than the second, but did matter in Part 2 where that wasn't true. Did you do the same thing?

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xrk3uu/2025_day_9_in_review_movie_theater/19sdjg0vq5br6/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19sdjg0vq5br6)</sub>

> **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Nov 10, 2026, 18:47 UTC
>
> That's quite probably what it was.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xrk3uu/2025_day_9_in_review_movie_theater/19sfsdfy589tx/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19sfsdfy589tx)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Nov 9, 2026, 11:52 UTC · edited Nov 9, 2026, 12:41 UTC

Part 1 has the obvious O(n<sup>2</sup>) solution (check every pair of points) and part 2 has an O(n<sup>3</sup>) solution (for each pair of points also scan that there were no other intersections with those four edges). This golfs well, but is slow - I got down to 692 bytes in m4, but an abysmal runtime of 62 minutes (longer than some of the shows to be seen in that theater). The hardest part was accounting for 64-bit products while using only 32-bit math; I split coordinates by /10 and %10.

    define(d,$0efine($@))d(b,c(_(3,$2,$4)_(3,$3,$5)$1))translit(_(,include(I)),-
    d(c,`a(($2-$1+1),($4-$3+1)),_(4,$@,)1')d(e,`_(1,$1,$2,$5,$6),_($7,$3,$4,$5,
    $6)')d(a,`,_($2/10*$1+$2%10*$1/10),_($2%10*$1%10)')d(_,`ifelse($#,1,eval($1+0),
    $1,1,`_(_($4>$2|$4==$2&$5>$3)$@)',$1,01,`$2,$3',$1,11,`$4,$5',$1,3,`_(_($2<$3
    )$@)',$1,03,`$3,$2,',$1,13,`$2,$3,',$1$6,4$7,,$1,04,0,$1,4,`_(_(5,$2,$3,$4,
    $5'defn($7,0$7)`)$@0)',$1,5,`_(6,$2,$3,$4,$5,_(3,$6,$8)_(3,$7,$9))',$1,61,,$1,
    60,0,$1,6,`_(6_($7<=$2|$3<=$6|$9<=$4|$5<=$8),)',$1$7,2$8,$2$3 $4$5,$1$6,2$7,
    `_(2,$2,$3,$4,$5,,0$7,$8)',$1,2,`_(2,e($2,$3,$4,$5b($8'defn($6,$7)`)),0$6,$7,
    $8)',$2,,`d($1,defn())_(2,0,0,0,0,,,$1)',`d($1,`,$2,$3')_(0$1,')'),())

But my fast solution was much nicer, finishing in 140ms. For part 1, O(n log n) is possible. First, an O(n log n) sort is roughly 4500 comparisons (a one-level O(n) radix sort at roughly 100000 bucket checks is not dense enough among the range of points to be a hands-down winner; but a two-level radix sort with base-1000 numbers is better) can order all points into lists of increasing x and increasing y. Next, two O(n) passes can filter out the set of points that can possibly form the top left/bottom right arc, or the top right/bottom left arc. Then, two O(n log n) recursive searches where each step finds the midpoint of the top arc candidates, sweeps along all candidate points in the bottom arc to find the best area for that top point, then subdivide the problem into checking the left half of the top with the right "half" of the bottom, as well as the right half of the top with the left "half" of the bottom. Since each recursion cuts the size of further points to check in half, you avoid the naive O(n<sup>2</sup>) cost of pairing every arc candidate. [This post](https://codeforces.com/blog/entry/128350) goes more into the theory.

And for part 2, cheesing the solution based on the shape of the picture can be done in O(n). While reading the input, it is easy to identify the two points at the end of the "aisle" by the two largest jumps in x; one of those two points forms one of the two corners of the best rectangle. Finding the small set of candidates for the opposite point can be done by sweeping clockwise or counter-clockwise from the point roughly halfway from the aisle points to learn the min/max y value of the first horizontal line that crosses the x value of the aisle, then sweep from the aisle for the best x whose y does not cross the min/max y.

But I also did a sweep line approach, where using the sorted x values can track a per-y-region of possible x lengths to complete a rectangle. The sweep line approach is generic to any collection of 2D points rather than being hard-coded to cheesing the particular shape drawn by our inputs, and clocks in somewhere between O(n log n) and O(n<sup>2</sup>).

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xrk3uu/2025_day_9_in_review_movie_theater/19sdhm7134ywy/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19sdhm7134ywy)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Nov 9, 2026, 17:30 UTC

This one did give me a lot of issues, even after I wrote a function to plot the shape in 1:10 scale ("That's Pacman!") and realized that the max recangle had to be either all above or all below the middle gap.

My Perl code still contains the 8 error messages I got from submitting wrong answers: :-)

My final answer (taking 300 ms) was found after a modified brute force search. It had to avoid any incuts on both vertical ends, so I could skip most of the possibilites.

    1405718496 is too low
    1600371528 is too high
    1425773088 is not the correct answer
    1470693630 is not the correct answer
    1570961824 is not the correct answer
    1577741808 is not the correct answer
    1577920934 is not the correct answer
    1592986320 is not the correct answer

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xrk3uu/2025_day_9_in_review_movie_theater/19sdwp1wz8og4/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19sdwp1wz8og4)</sub>
