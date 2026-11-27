# \[2023 Day 11\] In Review (Cosmic Expansion)

`Other`

Heading towards the "Hot Springs", we arrive at an observatory.  And the Elf there will show us the way, after we help with his analysis.

And so we get what appears to be a 2D grid problem.  My input is a 140x140 grid of mostly empty space (.), with 450 galaxies (#).  We want the sum of distances (Manhattan) between all the pairs.  But as is the case with astronomy... you look at stuff at billions of light years away, but that's was where and what it was like billions of years ago.  It's now much further away due to expansion.  And so we need to work that out.  And the rules given are that any empty row or column becomes twice as big.

And I guessed that part 2 would be making things bigger in some way.  So to see what that was, I just brute forced part 1 to begin with.  I was experimenting with the `Math::Vector::Real` module for handing points and vectors at this time, and it has some overhead, but if the task isn't too bad (and this one isn't), it can make up for it in simplicity of coding and legibility.  One nice thing is that the constructor is short and simple: `V(...)`.  Another thing is that it has built in distance functions (and this was an opportunity to use one).  The one problem I have with it is the print string... I'd rather have it plain and using `$;`.  

So it was very easy to just do the thing... shift the coordinates, and double-triangle loop the pairs:

    my $dist = 0;
    foreach my $i (0 .. $#shifted-1) {
        foreach my $j ($i+1 .. $#shifted) {
            $dist += $shifted[$i]->manhattan_dist( $shifted[$j] );
        }
    }

And since part 2 only made the gaps bigger, I had another really fast turnaround by just changing the scale factor for:

    $g += V($yshift, $xshift) * $scale;

At which point the script ran equally fast to part 1 (there's no additional work), which was an immediate answer.  I suppose after the pipes and interpolation on the weekend, this is a break Monday.  Because it really didn't force things to be better.  What did that for me was deciding to do a dc version (and I did Perl and Smalltalk versions from that).  I do have a bigger test case (280x280 with 5000 galaxies) that someone posted at the time to help prompt people to do that as well.  That one makes my brute force take a minute and a half.

But for me, I was thinking while doing the brute force, it was not lost on me (while thinking of tricks that might be needed for part 2 scale-ups) that Manhattan distance makes the x and y parts independent.  Which is the point I decided to definitely do a dc solution... because with that realization, the problem turns from 2D to 1D.  Basically, the grid can be collapsed to lists of row sums and column sums, and then discarded.  And short lists of numbers to chew on, that's something for dc.

The other thing I thought about was that getting the sum of absolute differences of all pairs is a typical programming test problem.  And it's largely the same sort of math I was working with on day 9 as well.  The trick here is that a little algebra can collapse things into multiplication and make things a single loop.

For example, consider the list `2 3 5 8`, and we want the sum of the absolute differences of the pairs.  As a table:

        2     3     5     8
    2   X   (3-2) (5-2) (8-2)   2 is subtracted 3 times             = (0-3) * 2
    3   X     X   (5-3) (8-3)   3 is subtracted 2 times and added 1 = (1-2) * 3
    5   X     X     X   (8-5)   5 is subtracted 1 time  and added 2 = (2-1) * 5
    8   X     X     X     X     8 is added 3 times                  = (3-0) * 8

So there's a pattern in coefficients: -3 to 3 by 2  (where those 3s are the #numbers - 1).

Of course the problem is a little more that that here... as we have a multiple of the numbers at each step (number of galaxies in that row or column).  But it's not that hard to work out the adjustment to do that as well.  The end result (as an extension to Array) in my Smalltalk solution is:

    diffSum_expand: scale [
        | col seen sum number |

        number := self sum.
        col := seen := sum := 0.
        self do: [ :count |
            col  := col + ((count = 0) ifTrue: [scale] ifFalse: [1]).
            sum  := sum + ((2 * seen + count - number) * count * col).
            seen := seen + count.
        ].
        ^sum
    ]

And the dc (which still isn't fully golfed):

    perl -pe's/(.)/$1 /g;y/.#/01/' <input | dc -e2 -e'ss?1[0[3Rd3R+rz2-d_3R;c+r:cz2<X]dsXxdlg+sgrd_3R:r1+?zRz1<Y]dsYx[ls*]sE[0sc0sa0r[dlAxd1r0=Elc+scddla2*+lg-*lc*rla+sa3R+r1-d0<L]dsLx+]sD1-[;r]sAdlDx[;c]sArlDx+p'

Change the `-e2` to `-e1000000` for part 2 (or whatever scale you want).

So this was another really fun day.

⇧ **4** ⇩ (100% upvoted) · 💬 **16** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1wd8oml/2023_day_11_in_review_cosmic_expansion/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1wd8oml>

---

**💬 Comments** (20 archived; Reddit counted 16) · Sort by: **Top**

---

**[u/maneatingape](https://www.reddit.com/user/maneatingape/)** · Sep 11, 2026, 07:19 UTC

This a fun problem, with two insights:

* `x` and `y` axes are independent and can be calculated separately.
* A [prefix sum approach](https://github.com/maneatingape/advent-of-code-rust/blob/main/src/year2023/day11.rs#L52-L71) enables a solution in `O(width + height)` complexity.

However parsing the data is `O(width * height)` so in classic AoC style parsing takes 10x longer! (10µs vs 1µs)

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wd8oml/2023_day_11_in_review_cosmic_expansion/p940mxm/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p940mxm)</sub>

> **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Sep 11, 2026, 12:37 UTC
>
> Very neat indeed!
>
> I've just finished a very rough first pass of separating out the axis (\~14us) and it looked like it was begging for SIMD to do part 1 & part 2 simultaneously, but if the calculation itself is only \~1us then it's not really worth it.
>
> For the folks who are happy intermixing the parsing and the calculation ([u/ednl](https://www.reddit.com/user/ednl/) & [u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)) I suspect, but haven't proved, it's possible to calculate the y axis contribution during the initial parsing pass. Unsure if the additional ALU churn during the parse is a net win or a net cost.
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wd8oml/2023_day_11_in_review_cosmic_expansion/p958dj5/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p958dj5)</sub>
>
> > **[u/ednl](https://www.reddit.com/user/ednl/)** · Sep 11, 2026, 13:56 UTC
> >
> > Yes! But only about 1 µs faster. M4: 7.8, M1: 11.1, Pi5: 21.0 https://github.com/ednl/adventofcode/blob/main/2023/11.c
> >
> > Next would be a flat array for the input, but 2D is very convenient for this case.
> >
> > <sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wd8oml/2023_day_11_in_review_cosmic_expansion/p95oe6r/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p95oe6r)</sub>
> >
> > > **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Sep 11, 2026, 15:02 UTC
> > >
> > > I combine flat array and 2D, with an initial scan for '\\n' to determine the xlen line length, then the
> > >
> > > ylen = (input.len()+1)/(xlen+1);
> > >
> > > // Add one to total length in case the last line isn't terminated with a newline
> > >
> > > From then one I have a double y,x loop while incrementing the input index.
> > >
> > > This means that I avoid all the overhead of first picking up lines, then process them.
> > >
> > > When using portable SIMD,  I would start by assuming 128 <= xlen < 160 and process 5x32 bytes in each line, with the last chunk overlapping the second to last.
> > >
> > > If xlen is not inside that range (like the test data),I can process vertical chunks of 32 bytes to create 32 x counts, while adding the bitcount to the y counts.
> > >
> > > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wd8oml/2023_day_11_in_review_cosmic_expansion/p9639l4/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p9639l4)</sub>
> > >
> > > > **[u/maneatingape](https://www.reddit.com/user/maneatingape/)** · Sep 11, 2026, 16:31 UTC
> > > >
> > > > [Very ugly SIMD code](https://topaz.github.io/paste/#XQAAAQAXBwAAAAAAAAAX4IBAJfGMmmJaVGKkyJKALMP5CayAlUHYO02zUPm/UnUonw6oxIg/VbhNPcoG3uKsMpiHDGB6fzjIaE9pUMgX5DCB/IkUEKVqYV/CI9VieUAm41WzXBDCrPqhEk9QO0wG7vFBYbj7Gg2QwnrN6nLfDyejqbHklQGdqcGKz+SvSYAAF+JIhn+p2ZW+EzSR1747eRUuTc5/O3/thfiAPdGiyhxlRxOh0TNMldQaeIYDilvCCo9THemq796Sx/FEOG9u12pr+ma8znQgCGua2RYoFwyo8bdM41C1wu/YoNgnN2W78ouKehiTnnZhvn903anTS2EHe7WJ15BWWYyKI+VLzBiPZhrl/znDlVlKrhIDrIVd6Oqx0wQ2a+3yv95IOrdjS00+dD+YZjwXEmT7NUrKVRvr2cUv93CtOA/BYDiQrS0BxPVe9wHnD9UXmKwKPYBhZzoJ7N+o2tU/VDfJsmp7OUPlQPZ0Z8mTaAdl6ZVB9Y5dOZexd3YhEbqsE1PKLslOz5gK+haon/jltOpAME7KSHOiAFc2YxRlmn7XmuvBw8UZAmObJThiNNoR5+O7tPTBPOpE4FxnpI4xRzBQkBVP9aoBwp+99cjFPoKScF+zCxHjFRN7syQPWoARYgtwyWhFccWnuI5xeERLmPx/yGfpYE2nDk749NHWSGw9+0XDRkxHphtsMhAoJOGlNuop4c5RjbNChoUE9a1aFSsdn2R0Yf6Xw8LNeLCWD655D0s2vMn68fNLKGfXmFRKnntPGsl3WHbwP9GnB2MlzgGnMP1nyRHu6BOAiMY8L4OoSVzPn6Am7678uC7AcOXG66egaq4IpRtCThih+4VfRd55EccTjC4QL2OxD/6oxxCs8uMU9d8VTXVVlkL99saq1Q==) brings my parsing time down from 10µs to 1µs.
> > > >
> > > > <sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wd8oml/2023_day_11_in_review_cosmic_expansion/p96nw23/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p96nw23)</sub>
> > > >
> > > > > **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Sep 11, 2026, 18:56 UTC
> > > > >
> > > > > Ugly indeed! Hardcoded to the exact 140x140 +newline dimensions! :-)
> > > > >
> > > > > The start looks the way I envisioned, but I have a couple of questions:
> > > > >
> > > > > You use a mask(1), presumably because '#' is odd and '.' is even? Sneaky!
> > > > >
> > > > > You then follow up with a reduce\_sum() to generate the y count.
> > > > >
> > > > > I suspect that the portable simd reduce will use a generic double width, add pairs, repeat, but otoh you only need to do this at the.
> > > > >
> > > > > I would instead use a compare with '#', generating -1/0 for match/non-match.
> > > > >
> > > > > Reduce that to a bitmask by extracting the top bit of each byte into a u32 register.
> > > > >
> > > > > I would need to do this 5 times, while you can add together the vertical slices...
> > > > >
> > > > > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wd8oml/2023_day_11_in_review_cosmic_expansion/p97li0l/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p97li0l)</sub>
> > > > >
> > > > > > **[u/maneatingape](https://www.reddit.com/user/maneatingape/)** · Sep 11, 2026, 19:22 UTC
> > > > > >
> > > > > > > You use a mask(1), presumably because '#' is odd and '.' is even? Sneaky!
> > > > > >
> > > > > > Thanks! Use this trick in a bunch of other solutions too.
> > > > > >
> > > > > > [Refactored to use an array of 9 u8x16 vectors](https://topaz.github.io/paste/#XQAAAQCKAwAAAAAAAAA4HUhjF1isRENcxzICdMus5zjgitMXYvrz4+GB4jbsBG8NZG/gvwNFKBKjvX7xcnB+Yz1opvU2l/4U3kO4lodf3gTFR9K3fHdl4ZZsmQf3hMlabblDVDVIy1xiu5E5UCZRvpimMm2Enuy5l7xPpH/W8Li2kVhqc6k7nI1erP8w618PmK5H6HoMGWw8Mqy8jx7NpjWeoMXan6W+Hvl82s9WzYcFGY10ztcKZmU+AONmiK6txPtsaXz/y7XHrCw7uLJMJaLjbmjm4qI9zxjk5TK7Quc3wn3CIC2OhWdSb+tG3y6+rTv3EC32+NiYUItbKb1jSo5Cuynu7hcAKpA73rzqhzvPjHYysfqezH3kUiKDdq8Z5njLoIrmzuThzf2dwQoQAlVuIfDrTQPvxL0OTkCyZJ+oVo7mO1utD3Gs/Go3NJ/lmA8SYtTNsNShASzBdLpVQ5iscqlL5cmn+D4oPt1OqQtz8V9ZJFhoEIC8p6+CY8S7oAR8jAMXZb0LtRvGJqnHTK1+n/UVTIFXqveVUtIxh8Oni1T+1Y5H) for the columns and cuts the time in half:
> > > > > >
> > > > > >     test year2023::day11::parse_bench ... bench:         468.88 ns/iter (+/- 3.61)
> > > > > >     test year2023::day11::part1_bench ... bench:         111.73 ns/iter (+/- 10.01)
> > > > > >     test year2023::day11::part2_bench ... bench:         171.33 ns/iter (+/- 7.58)
> > > > > >
> > > > > > Less than 1µs for everything.
> > > > > >
> > > > > > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wd8oml/2023_day_11_in_review_cosmic_expansion/p97rk6z/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p97rk6z)</sub>
> > > > > >
> > > > > > > **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Sep 11, 2026, 21:37 UTC
> > > > > > >
> > > > > > > Master! I bow down, blinded by your brilliance!
> > > > > > >
> > > > > > > More seriously, that is \_really\_ fast.
> > > > > > >
> > > > > > > Looking at your current code, you are doing it right by generating xs and ys in the same single pass, that's the main reason for the halving since the 1 us  version, right?
> > > > > > >
> > > > > > > When I get back to Oslo, so Monday, I'll have to try how this compares with my top bit extract idea. :-)
> > > > > > >
> > > > > > > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wd8oml/2023_day_11_in_review_cosmic_expansion/p98l5d6/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p98l5d6)</sub>

> **[u/ednl](https://www.reddit.com/user/ednl/)** · Sep 11, 2026, 15:41 UTC
>
> > (c - b) + (b - a)
>
> typo:
>
>     (c - b) + (c - a)
>
> I'm ashamed to admit it but I don't understand how the final simplified algorithm works. How can there be no differences? I think I need one more step between the table and the algo.
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wd8oml/2023_day_11_in_review_cosmic_expansion/p96c45x/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p96c45x)</sub>
>
> > **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Sep 11, 2026, 16:03 UTC
> >
> > I must admit I'm a bit stuck following it from end to end as well. I've got as far as putting together a table of coefficients in excel:
> >
> > |a|b|c|d|e|f|
> > |:-|:-|:-|:-|:-|:-|
> > |\-1|1|||||
> > |\-1|\-1|2||||
> > |\-1|\-1|\-1|3|||
> > |\-1|\-1|\-1|\-1|4||
> > |\-1|\-1|\-1|\-1|\-1|5|
> >
> > Each row is the per-star contribution to the total.
> >
> > I need to spend some more time staring at it this evening...
> >
> > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wd8oml/2023_day_11_in_review_cosmic_expansion/p96ha85/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p96ha85)</sub>
>
> > **[u/maneatingape](https://www.reddit.com/user/maneatingape/)** · Sep 11, 2026, 16:47 UTC
> >
> > This part is building up the difference a column/row at a time:
> > `if count > 0 { 1 } else { empty_space }` (weighted by the number of previous galaxies). Using the example:
> >
> >     ...#......
> >     .......#..
> >     #.........
> >     ..........
> >     ......#...
> >     .#........
> >     .........#
> >     ..........
> >     .......#..
> >     #...#.....
> >
> > Processing columns from left to right:
> >
> >     count:    2    1    0    1     1    0    1    2    0    1
> >     result:   0    2    2    13    28   28   58   130  130  190
> >     galaxies: 2    3    3    4     5    5    6    8    8    9
> >     sum:      2    5    11   15    20   30   36   44   60   69
> >
> > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wd8oml/2023_day_11_in_review_cosmic_expansion/p96rl6m/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p96rl6m)</sub>
> >
> > > **[u/ednl](https://www.reddit.com/user/ednl/)** · Sep 12, 2026, 03:27 UTC
> > >
> > > Sorry, I phrased it awkwardly: I can see WHAT the algo does and that it works, what I don't understand is WHY it works. How do you get from the table of differences (distances) to the algo which seemingly doesn't take any difference?
> > >
> > > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wd8oml/2023_day_11_in_review_cosmic_expansion/p9aasyl/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p9aasyl)</sub>
> > >
> > > > **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Sep 12, 2026, 20:50 UTC
> > > >
> > > > I've been trying to understand it too, because it seems like a magic trick! After some faffing I think I can kind of see the shape of it, if not the precise details. The two angles I've been attacking it from:
> > > >
> > > > **Angle 1**
> > > >
> > > > Forget the scaling and forget multiple stars per row/column, just feed in a sequence of 1s and see what the variables do, compared to an alternative that does include a diff. I boiled mine down to [the bare minimum](https://topaz.github.io/paste/#XQAAAQCpAgAAAAAAAAAE4eCCeDSUHv7au1md4s+MFGnxPoKFQnKhFuasdXTHp2+KbPcRWL8Kdlnpoi60whDL5GRSf0bdINBTTSh1368yDQvVdt9LPRo0K9xJJmWmCegV2ibOtxq2LywaWJeS8uGnurdPAx5KP4UmcOj4gJdeXChQ77MUFntmi8jPblZK+CqCUlJqoNOwH1yq1a+mN6E5mnnHBFS0TfsFkODf2n+XpRhePrck0GMxI/CAaGELcVk3JXkdKdWldA8dwoZOjKn9Ppb7ZccUrj6WUPomQuarJGHNuylrQ374RvAMy/I/riB9o9OrtBKUBJWDfFvher7Ns4wnsRRE9nLwB/6+46Q=) to do this.
> > > >
> > > > |Var|0|1|2|3|4|5|6|
> > > > |:-|:-|:-|:-|:-|:-|:-|:-|
> > > > |ans|0|1|4|10|20|35|56|
> > > > |gal|1|2|3|4|5|6|7|
> > > > |rs|0|1|3|6|10|15|21|
> > > > |pos|1|2|3|4|5|6|7|
> > > >
> > > > |Var|0|1|2|3|4|5|6|
> > > > |:-|:-|:-|:-|:-|:-|:-|:-|
> > > > |ans|0|1|4|10|20|35|56|
> > > > |gal|1|2|3|4|5|6|7|
> > > > |Sum|1|3|6|10|15|21|28|
> > > >
> > > > Asking wolfram alpha to find equations, I get:
> > > >
> > > > gal \* pos = (n-1)\^2
> > > >
> > > > rs = 0.5 \* (n-1) \* n
> > > >
> > > > sum = 0.5 \* n \* (n+1)
> > > >
> > > > Ape's sum is the same as my running sum, but shifted over one. And if I look at the sequence formed by (gal \* pos) - rs, which is the amount I increment answer by, it works out the same as rs and therefore the same as sum.
> > > >
> > > > **Angle 2**
> > > >
> > > > Asking wolfram to simplify (3d-(a+b+c)) - (2c-(a+b)), it agrees that it's equivalent to 3(d-c), unlike the first time I tried it with pen and paper and messed up...
> > > >
> > > > Because a, b, c, d are monotonically increasing, it makes sense that those deltas 1(b-a), 2(c-b), 3(d-c) are strictly positive - even though it's weird that all of the many minuses have disappeared.
> > > >
> > > > The way it's settled in my head at the minute is: if we assume that last time through the loop the stars contributed some amount N, and this time through the loop they're contributing some amount M, the amount M=N+delta, where delta is that series of 1(b-a), 2(c-b), 3(d-c), etc... The diffs are the positive increment to get from one co-ordinate to the next, and we're explicitly tracking that based on whether we've seen a non-empty row or not - it's part of the running sum we're doing anyway.
> > > >
> > > >   
> > > > As I said, I don't fully understand all of the details just yet (I'll probably let it stew for a while and come back to it when I'm putting it on the Pico later in the year) but I can kinda see how tracking the delta of the diffs can end up being strictly positive because of the monotonic increase guarantee.
> > > >
> > > > It could also actually just be magic though.
> > > >
> > > > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wd8oml/2023_day_11_in_review_cosmic_expansion/p9f8h9b/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p9f8h9b)</sub>
> > >
> > > > **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Sep 13, 2026, 09:21 UTC
> > > >
> > > > Another night's sleep on it and I think I've spotted another crucial detail: the coordinates must start from 0. You don't need a star at 0, but the running sum must start from 0.
> > > >
> > > > That's where all of the rogue a's have got to from the general case, they've already been subtracted from the coordinate values to anchor the range to 0.
> > > >
> > > > Invisible for this day where the coordinate system is arbitrary and and can be assumed to start at 0, but it would become visible if the coordinates came in starting at a different point.
> > > >
> > > > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wd8oml/2023_day_11_in_review_cosmic_expansion/p9ikhkm/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p9ikhkm)</sub>
> > > >
> > > > > **[u/ednl](https://www.reddit.com/user/ednl/)** · Sep 13, 2026, 09:59 UTC
> > > > >
> > > > > Yes, that's the idea I got from vibes: a=0 and apparently the next differences are cancelled out too. But I can't see how it's derived from that table. Admittedly I haven't really tried!
> > > > >
> > > > > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wd8oml/2023_day_11_in_review_cosmic_expansion/p9ioys8/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p9ioys8)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Sep 11, 2026, 10:56 UTC

I had three main insights here.
Use prefix sum for the expansion
Manhattan makes x and y independent.
Sorting each 1-D array makes the aggregation much simpler, with no need for that prefix sum.
Checking my runtime, this was sufficient to match [u/maneatingape](https://www.reddit.com/user/maneatingape/), probably because we have effectively the same solution.

I am currently driving all day from Oslo to Stockholm so I have not had time for the final insight.

Since there are far more points than rows/cols, using an index sort (just count them!) means that I only have to process 140 rows/cols instead of 450+ points.

This also enables simd parsing, aggregating column counts into 5 32 byte registers!

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wd8oml/2023_day_11_in_review_cosmic_expansion/p94r8ox/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p94r8ox)</sub>

---

**[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Sep 11, 2026, 07:54 UTC

I did basically the same as your first approach, scaling up the star coordinates by the number of empty rows left/above multiplied by a scale factor and then pairwise diffs. Very programmer efficient.

When I revisit this I think I will take the time to separate out the axis and perform single sweeps rather than pairwise diffs. Absolutely not needed for my own speed and memory targets, but might be good practice.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wd8oml/2023_day_11_in_review_cosmic_expansion/p944qqi/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p944qqi)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Sep 11, 2026, 12:08 UTC

I love that this problem has an O(n) solution instead of O(n\^2).  The galaxies are dense enough that a radix sort lets you organize galaxies along the x and y axes independently with O(n) effort instead of an O(n log n) generic sort, at which point crawling along an axis is sufficient to perform the prefix sum math without having to do individual pairings. My m4 solution was very much a case of the bulk of the 100ms runtime attributed to reading the grid, rather than actually running the algorithm once I had converted the galaxy positions into my x and y arrays.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wd8oml/2023_day_11_in_review_cosmic_expansion/p952yo7/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p952yo7)</sub>

> **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Sep 11, 2026, 21:12 UTC
>
> I golfed this one today, and was pleased to get it into punchcard size of 500ms runtime and 384 bytes with the help of bc for the 64-bit math (using just echo $((...)) instead of bc would also be possible but 12 bytes more; I also had a variant at 379 bytes but 6 lines, based on little flexibility on where the translit lives). Hard-coded to actual inputs; s/140/10/ for the example.
>
>     define(_,`ifelse($1,~.,`_(=,_(,,+,0,0),_(,,-,0,0))',$1,~!,`_(.,.$3,,',$1,~,
>     `$6',$1,+,`define($2,.defn($2))_(',$1,=,bc<<<"(a=$2+$4)+b=$3+$5;a+999999*b,
>     len($2),140,`_(~$@)',$1,.,`_(!,$3$4,$2)',$1,!,`_(+,+$2)+,-$3).,$3,.$2,',$4,,#
>     ,$1,,`_(,.$2,$3,_(+len(defn($3$2))$*))',`($8$1+$4),(($8$1)*!$1+$5),eval($6+$4
>     *$1)`,'eval($7+$5*$1),$8$1')')syscmd(_(.,,,translit(include(I),++_,(())))")
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wd8oml/2023_day_11_in_review_cosmic_expansion/p98fz0p/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p98fz0p)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Sep 12, 2026, 08:20 UTC

This morning I felt quite dumb when I finally realized that the parsing can be done 8 x wide with plain old classic integer code:

    for y in 0..140 {
      let input = inp[y*141..];
      ysum = 0;
      for x in 0..17 { // This part could be manually unrolled by 2-4
        memcpy(&x8, &input[x*8],8);
        x8 &= 0x101010101010101;
        xsum[x] += x8;
        ysum += x8;
      }
      memcpy(&x4, &input[x*8],4);
      x8 = x4 as u64;
      x8 &= 0x101010101010101;
      xsum[17] += x8;
      ysum += x8;
      ys[y] = horizontal_sum(ysum);
    }
    memcpy(xs, xsum, 140);

Written this way there is no need to hardcode the dimensions, it would be easy to adjust the for loops as needed.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wd8oml/2023_day_11_in_review_cosmic_expansion/p9bch97/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p9bch97)</sub>
