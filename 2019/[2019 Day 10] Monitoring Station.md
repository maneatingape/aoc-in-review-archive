# \[2019 Day 10\] In Review (Monitoring Station)

`Other`

Today we're at Ceres monitoring asteroids... and later shooting them.  The input is a grid, but that's really just a way to provide coordinates to them.  Because we're not just interested in orthogonal or diagonal lines between them, and so we can "slip through the cracks".  Not that that that's hard... space is really big.  There's lots of room.  It's only exactly the same slope lines that block line of sight.

And that's really the key... you need to reduce the deltas into a slope you can use.  You could go with floating point, but that feels like defeat to me.  All you really need is to reduce the ratio of the `delta-y : delta-x` to lowest form.  Which involves find the gcd.  I coded my own version of Euclid's Algorithm for this from memory, and then refactored to just `($a, $b) = ($b, $a)  while ($a %= $b)`.  With that, we get nice integers to compare (and don't have worry dealing with float point quirks).  And the gcd is also useful for part 2... for any slope the gcd is the multiple of steps along it, so it can order asteroids to show which gets shot first.

As for the ordering of that, there's a number of ways.  I know a lot of people used `atan2`, but not me (ick floating point).  There are other ways, like pseudo-angle formulas designed for exactly this... they give you a value that orders the same, for when you don't care about the exact angles, just the relationship.

Me, though... I went with 2D cross-product.  It's something I used in my first job for a similar task.  Cross-product is normally a 3D function between two vectors that provides a perpendicular to them, with handedness (fingers are a and b and the thumb points points up or down depending on the order).  When we take two points in the plane z=0 (as vectors from the origin), the perpendicular is going to be of the form (0,0,z), with the sign of z giving us order information.

There's only a slight problem... cross-product does care about specific directions and we do here.  It's not going to treat 12 o'clock special (11am is before 1pm), and it's going to assume that you want consider direction of angle that's smaller.  But that's easy to fix.  First off, a vector at 12 o'clock wins (conveniently we don't have to worry about equals because we're sorting the reduced slopes which have been made unique):

    if ($a->[0] == 0 && $a->[1] == -1) {
        return( -1 );
    } elsif ($b->[0] == 0 && $b->[1] == -1) {
        return( 1 );
    }

Next up, if the sign of the x co-ordinates is different, then the one on positive x wins, which conveniently corresponds to the sign of bx.

    if (sign( $a->[0] ) == -sign( $b->[0] )) {
        return( $b->[0] );
    }

And finally, now that we've established the start and made it so we're only comparing things on half the circle, 2D cross product (this is all that's left when the 0s wipe most of it out):

    return ($b->[0] * $a->[1] - $a->[0] * $b->[1]);

That's it.  It's simple and all integer.  Exactly how I like it.  And that's why I remember and like this puzzle (plus, Ceres).  I got to pull out something from way back that's cool and figure out how to make it work again.

⇧ **1** ⇩ (100% upvoted) · 💬 **0** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1t940v2/2019_day_10_in_review_monitoring_station/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1t940v2>

---

**💬 Comments** (4 archived; Reddit counted 0) · Sort by: **Top**

---

**[u/Boojum](https://www.reddit.com/user/Boojum/)** · May 11, 2026, 06:59 UTC

(Been off Reddit for a while, it's nice to have time again.)

I went with the `atan2` approach out of laziness.  I think it's about one of the only cases in all of Advent of Code where I used floating point.

But I'll chime in to add that the 2D cross-product is [really pretty neat mathematically](https://tenor.com/view/marge-i-just-think-theyre-neat-the-simpsons-neat-potato-gif-8549864), and there are a lot of ways to interpret it.

One is, as you said the cross product of two vectors in the xy plane and getting a vector along the z axis, where you look at the magnitude.

Another interpretation (and my preferred interpretation) is the "perp-dot product", so named by an article from Graphics Gems IV.  You know the old trick where you can rotate a vector 90 degrees in 2D by swapping the x and y components and negating one of them?  Suppose we have (ax, ay) and (bx, by).  A perpendicular vector to b is (by, -bx).  If we take the dot product of a and b-perp, we get ax*by - ay*bx, which is exactly the same as the 2D cross product!  And since the dot product corresponds to projection, another way of thinking of this is that it's calculating the the projection of a onto b-perp.  So positive values mean it's more aligned directly with b-perp, and negative values mean it's more aligned with the negated b-perp!  In other words, the sign tells you which side of vector b the vector a falls on, and by how much.

Another cute connection is that it's the same as the 2x2 determinant of the matrix formed by concatenating the two vectors together:

    [ ax bx ]
    [ ay by ]

And the determinant is related to the volume (or in this 2d case, area) spanned by the vectors.  If you picture placing the tails of vectors a and b together at the origin, and the two of them as forming two adjacent sides of a parallelogram, then the absolute value of the 2D cross-product a.k.a. perp dot product a.k.a. determinant tells you the area of that parallelogram.  And if course if you draw the edge from the heads of vectors a to b in that parallelogram, you get a triangle with exactly half the area.  Which means that if you know the vector for any two edges of a triangle, the absolute value of triangle area is one half of the 2D cross-product of them!

(And I say absolute value, because the sign encodes the winding direction!)

Now if you look at the shoelace formula that comes up every now and again in AoC, it's just this applied to adjacent pairs of vertices around the polygon!!  It just accumulates the area of all of the triangles formed between the origin and each edge, with the sign of the area from the triangles closer to the origin (now winding back the other way) cancelling part of the area from the triangles on the far side from the origin.  It's basically an inclusion-exclusion thing where the signs of the areas cause them to cancel perfectly instead of double-counting.

(Okay, info dump done, but this is one of my favorite cute computational geometry tricks, since it all works out so nicely no matter which geometric interpretation you take.)

<sub>⇧ **4** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1t940v2/2019_day_10_in_review_monitoring_station/ol4vhw9/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ol4vhw9)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · May 12, 2026, 18:17 UTC

I have a spent significant parts of my lifetime programming effort on atan/atan2, including the time in 1975 when I calculated 20+ digits of pi using pi=4(4\*atan(1/5)-atan(1/239)), by hand, over a couple of hours in high school. :-)

I rewrote the same algorithm in Fortran in 1977, using base 1e10 chunks, and in HP Basic in 1982, before I switched to working in binary on my first PCs in 1983 and later. (Check out [https://tmsw.no/pi-search/](https://tmsw.no/pi-search/) if you want to figure out where in pi your own birth date is located!)

During the FDIV bug in 1994/95 I wrote most of the sw workaround, and that had to include a full replacement for FPATAN2 since the internal division could fail. At that time I also wrote my own fp128 library just to be able to verify the FDIV and FPATAN2 fix.

When solving this particular aoc puzzle I ignored all that, and simply split the circle into 8 segments, then used the sign and magnitude of the (x,y) inputs to determine the proper octant, with the "angle" just being b/(8\*a) with a >= b.

The rest of the Rust code is just a one-to-one translation of my original Perl code, so it uses the default Hashmap for all cell storage, and runs quite slowly (32 ms!). :-)

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1t940v2/2019_day_10_in_review_monitoring_station/olf2j27/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_olf2j27)</sub>

> **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · May 13, 2026, 21:21 UTC
>
> I wrote a version of the bc math library for dc (because it doesn't have one, and that was the main thing I would switch to bc for... now I don't).  It has arctan, using Taylor series.  It gets used to calculate pi and tau when the precision is over 1100.  For lower precision, the Ramanujan formula converges quicker.
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1t940v2/2019_day_10_in_review_monitoring_station/oln7m8k/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oln7m8k)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · May 10, 2026, 14:42 UTC

Part 1 is O(n<sup>2</sup>) so it dominates. But part 2 is a good opportunity to learn quickselect (average O(n), select_nth_unstable in Rust) rather than quicksort (minimum O(n log n), sort_unstable in Rust) for the 200th term. Both algorithms are worst-case O(n(<sup>2))</sup> when pivot selection is not ideal, but for nice pivots, quickselect only recurses to the owning half while quicksort recurses to both halves.
It is not necessary to use gcd, although it does help reduce effort. My original m4 solution did x\*y\*asteroids\*(scaling) where I just scaled out each integer location until hitting another asteroid or going beyond bounds (232k checks). But using gcd let me cut it to asteroids\*asteroids/2 (53k checks). It was also worth caching which reference point applies to a delta (of my 53k deltas, I only had to run gcd 800 times because later comparisons from a different start asteroid often reused the same deltas). I also reduced the effort for quickselect from n=350 (every asteroid at once) to n=50 (only the visible asteroids in one quarter of the graph); together, I got my runtime from 3.5s when I got the star, down to 350ms when dropping redundant work.

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1t940v2/2019_day_10_in_review_monitoring_station/ol05i9v/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ol05i9v)</sub>
