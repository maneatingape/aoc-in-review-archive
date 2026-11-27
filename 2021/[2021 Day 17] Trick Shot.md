# \[2021 Day 17\] In Review (Trick Shot)

`Other`

The Elves' message wasn't actually important, so we move on to launching a probe to find the the keys.  And so we get a discrete physics problem.  Personally, I like my applied math with non-integers.  The Universe might be quantized, but I like being able to assume it's continuous.  None of this weird, "heading right at the target, but missed because it skipped over because of integers".

The input for this one is just a description of a target box.  The box is a positive range for x, and a negative one for y.  I suppose an x range on the negative side could be fair, but having one that straddles 0 for x would be a different enough to not be in an input, as would having the y range not below the sub.

I'm not surprised to find this directory a bit of mess. The solutions have some detail in the comments (but not all of it), and so it's taken a bit figure out what I was doing.

The first solution was "brute force".  But not entirely.  It has a function to do to simulation to verify (because I don't trust discrete physics... at least not for the purposes of getting the answer right in an safe, quick, and easy way), and does spend effort on calculating some ranges of the starting dx and dy to work over.  

The first part helps provide one of them.  It wants the "trick shot", and finding the highest point you can hit.  And both directions have a similar calculation.  For y, that's y(t) = dy0 * t - triangle(t), (with triangle(n) = n(n+1)/2).  So basically, a shot upwards counts down to zero and then back up, in steps of 1 (as seen in the examples).  So it arrives back at the same level, at the same speed with the top halfway.  And if it's to hit the box, it simply can't be going so fast it skips over it.  And so, for maximum hang-time (and height) we want a shot based off the y_min on the box.  And so the question really is "what's the off-by-one" situation.  And so I just looked at the examples and worked it out to be `triangle( -y_min - 1 )`.

And that gives us a maximum for the starting y speed.  For the starting x speed, I use the fact that x(t) is pretty much the same, only at t=dx0 it hits a max and stays there, but here I just want to get to the line.  And so I have this comment on how I got a lower x bound:

    # Minimum x that can reach x_min under drag (assume x_min > 0):
    #         x*(x+1) / 2 >= x_min
    #             x*(x+1) >= 2 * x_min
    #   x^2 + x - 2*x_min >= 0
    #
    #    x >= (sqrt( 8 * x_min + 1 ) - 1) / 2

It's just finding the smallest triangular number that can get to x_min, with algebra and the quadratic formula.  For the largest x speed to check, I use x_max... because you can hit any square in the box you want with a non-ballistic shot that gets there in 1.  For the y starting value, I calculated the time from the x value, and the minimum starting dy from that:

    foreach my $dx ($x_start .. $x_max) {
        my $x_time = ceil( ((2 * $dx + 1) - sqrt( (2 * $dx + 1)**2 - 8 * $x_min )) / 2 );
        my $dy_min = ceil( ($y_min + ($x_time) * ($x_time - 1) / 2) / $x_time );

        foreach my $dy ($dy_min .. $max_hang) {
            $count++  if (&test_fire( $dx, $dy ) != -1);
        }
    }

It's not nice.  It does some math, and then hands off to a full simulation to verify what's valid.  And so I have other solutions I played with.  The second one turned things around and searched the space from the times:

    my $max_time = -2 * $y_min;

    my $t = 1;
    while (++$t <= $max_time) {
        my $min_dy = ceil(($y_min + triangle($t - 1)) / $t);
        my $max_dy = floor(($y_max + triangle($t - 1)) / $t);
        next if ($max_dy < $min_dy);

        for (my $dy = $min_dy; $dy <= $max_dy; $dy++) {
            for (my $dx = $min_dx; $dx <= $x_max; $dx++) {
                my $n = min( $t, $dx );
                my $x = $n * $dx - triangle( $n - 1 );

                if ($x_min <= $x <= $x_max) {
                    $shots{$dx,$dy} = $t;
                }
            }
        }
    }

As stated, non-ballistic shots can hit all the squares in the target, so we skip t=1 and add the area to the final count for those.  But from the time, we work out the range of y's (which is often size 1 or 0), y being the more friendly axis here.  Then there's this ugly scan of the x space, but it is doing things as calculation at least.

There's a third solution that took that further... it starts by calculating all the valid integer times for hitting the y's in the target range.   It does this by solving t in terms of the target y and the starting dy.  That results in a square root and a division that need to be integers, and if they are, I get two cases (thanks to symmetry).  Which I can then find a range of x against... using facts like when x gets to its max inside the time range, the rest of the found y range is good.  Getting rid of the scan.  It's quite the mess of raw math and equations that took a while to figure out where I got them, and it doesn't even run as fast as the time one above with the x scan.  That seems to be the best of the lot, and I'm fine with leaving it there.  As I said, I don't like doing discrete physics... simulating with it is great.  But calculating physics with integers just feels wrong.

⇧ **1** ⇩ (67% upvoted) · 💬 **1** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1uyxfqj/2021_day_17_in_review_trick_shot/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1uyxfqj>

---

**💬 Comments** (5 archived; Reddit counted 1) · Sort by: **Top**

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Jul 19, 2026, 09:41 UTC

My Perl code does a direct simulation of each possible trajectory, so it takes a second. The code to test each possibility looks like this:

    sub hit
    {
        my ($vx,$vy) = @_;
        my ($x, $y) = 0;
        my $top = 0;

        while ($x < $x0) {
            $x += $vx; $vx-- if ($vx);
            $y += $vy; $vy--;
            $top = $y if ($y > $top);
            return (-1,undef) if ($y < $y0);
        }
        return (1,undef) if ($x > $x1);
        return (-1,undef) if ($y < $y0);
        while ($x <= $x1) {
            return (-2,undef) if ($y < $y0); # Jumped past!
            return (0, $top) if ($y <= $y1);
            $x += $vx; $vx-- if ($vx);
            $y += $vy; $vy--;
            $top = $y if ($y > $top);
        }
        return (2,undef);
    }

So basically just letting the position and velocity develop, then abort if/when it is clear that we've missed the target area.  

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1uyxfqj/2021_day_17_in_review_trick_shot/oyg5jp6/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oyg5jp6)</sub>

> **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Jul 19, 2026, 11:09 UTC
>
> Yeah, quite C-like.  Mine simulator was too for the one that did that.  For doing the drag calculation I went with `$dx += (0 <=> $dx)` which handles negatives.  Not that they were ever tried.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1uyxfqj/2021_day_17_in_review_trick_shot/oygga6v/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oygga6v)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jul 23, 2026, 11:59 UTC

The analytical solution to part 1 is not general-purpose; the megathread had this example where the correct answer is smaller than `triangle(-y_min-1)`:

    target area: x=352..377, y=-49..-30

It was interesting fixing my code to still print the correct answer &#8203;<details><summary>Spoiler</summary>66</details>, rather than merely identifying it as not fitting the general case (the problem is that the range is narrow enough and far enough away from the sub that going at max y speed to plunge from height 0 to y\_min in one step means that any possible choice of x trajectory will necessarily under- or overshoot the range - the correct solution must find a smaller y choice that actually intersects the range). Thankfully, it appears that none of Eric's official inputs have this wrinkle.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1uyxfqj/2021_day_17_in_review_trick_shot/oz9kzw8/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oz9kzw8)</sub>

> **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Jul 23, 2026, 21:26 UTC
>
> That explains a little mystery.  There was a file called "test2" with exactly that in the directory, and didn't really know where it was from or pay it much mind.  
>
> And my other solutions do this correctly.  But in looking at the brute force version, I noticed that it wasn't using this thing except for a bound, and was instead taking the best of the firing tests (which return max height in the simulation or -1 for a miss).  Which I thought was being wasteful and so changed it... but know I know why it was that way.  That was there to make that solution work for that test case (the others do it right because they're coming at it analytically from other angles).
>
> It's part of going through the review of my old solutions.  The ones in this year were still before a number of things.  They weren't under version control, so the initial submit is actually not the exact initial solution.  I just have to go by additional versions I left around, comments, and notes.  So I'm not that the initial solution wasn't getting the max of a bunch of tests and scanning a large range.  That would be a quick way to get an initial solution.
>
> Another thing was that these were all well before I added support to the testing framework for tracking test case solutions.  So there's typically no notes and no inclusion in the key of what the expected answer is.  If that was the case, running the test would have failed that case and I would have prompted me to figure out why.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1uyxfqj/2021_day_17_in_review_trick_shot/ozd5c0l/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ozd5c0l)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jul 17, 2026, 17:40 UTC

I need to revisit my m4 solution - it takes a couple of seconds to try O(x\*y) trajectories. maneatingape has a [nice explanation](https://github.com/maneatingape/advent-of-code-rust/blob/main/src/year2021/day17.rs) of how to speed it up to O(x+y) by tracking which time(s) a starting x coordinate is in range, followed by cross-correlating with which starting y values meet with with a starting or continuing path from x.

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1uyxfqj/2021_day_17_in_review_trick_shot/oy4vnfg/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oy4vnfg)</sub>
