# \[2019 Day 19\] In Review (Tractor Beam)

`Other`

Having "borrowed" the tractor beam to help snag Santa's ship, we need to test it.  Using drones to detect where the beam is, controlled via Intcode.

Today's change-up for using Intcode is that the program just wants one coordinate (two values), and will return a value and halt.  So unlike previous days where I was thinking of the Intcode machine as a big thing that I write small functions to plug into... today's it's a small thing I encapsulate in a function that tests a location.  Then I can write algorithms to do the parts and just call that function when needed.

For part 1, it's just a standard check that you're working... how many squares in a 50x50 grid are in the beam.  If you don't want to trust that it is a cone like shown in the example, you can easily scan all 2500.  But if you assume it is a cone, then you can skip most of those points.  On any given row, track when you entered the beam and stop when you exit it.  For the next row, you then can skip to where you first entered the beam on the previous.  For my input, you could start at +1 column from that, but some beams might be a little more slanted, so I figure I might as well be safe.  Very little outside my beam is checked.

For part 2, I used the y range at x=50 to interpolate out to find where the beam is at least 100 high.  The sample isn't great (and comes up quite a bit short) so I update my gradient as I go.  The goal is to find the beam's lower edge at an x, treat that as the lower-left corner of the square and then test the upper right (x+99,y-99).  That's all that's needed to know the square is filled (its the diagonal that goes across the cone... the other goes along it).  Originally I just did a gradient/binary search thingy.

But later, I did do the sliding window.  It does take either supplying a good start on faith, or taking a bad interpolation from part 1 and having to slide quite a bit... or doing at least one more bit of sampling out at range to get a better start.  But it is elegant:

    while (!&get_tractor( $x + 99, $y )) {
        $y++;
        while (!&get_tractor( $x, $y + 99 )) {
            $x++;
        }
    }

Reverse engineering this one was entertaining.  Are the edges of the beam actual lines?  Yes.  But, they're defined by quadratics (it truly is a conic):

    a*x*y >= abs( b*x^2 - c*y^2 )   (a,b,c are constants in the code)

I just used that straight.  But I did also throw it at WolframAlpha to see what it thought.  It looks better (and graphs things), if you use actual values for a,b,c.  Here's some that are similar to my input's:

[https://www.wolframalpha.com/input?i=20+](https://www.wolframalpha.com/input?i=20+)*+x+*\+y+%3E%3D+abs%28+90+*+x%5E2+-+140+*\+y%5E2+%29

If you look down you see that it resolved things to lines (well, one term resolved in terms of sqrt(x<sup>2</sup> ), and the other is x... it is two lines through the origin).  Put the a,b,c in and you'll see that the radical part is `a^2 + 4bc` (once the x<sup>2</sup> /c<sup>2</sup> is factored and rooted out).

For constants I grab them when they're set in the stack frame before calling the function at 303:

    my $b = &get_value( 80 );
    my $c = &get_value( 122 );
    my $a = &get_value( 160 );

That function I was happy to just have figured out by looking at the results.  And the fact that we have sample code for this, I now know that I figured out what it was... it's the one called `mul_three(a,b,c)`.  It multiplies three numbers together.  How do you do that?  When, first you sort them with bubble sort and recursion.  Then (column on the right is to show things in terms of the original a, b, and c so you can see how this works):

    a = b - a           b - a
    c = bc              bc
    a = ac              (b-a)bc = b^2 c - abc
    b = bc              b^2 c
    c = -a              abc - b^2 c
    return b+c          b^2 c + abc - b^2 c = abc

Perfectly cromulent multiplying of three values.

⇧ **3** ⇩ (100% upvoted) · 💬 **4** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1thjgr9/2019_day_19_in_review_tractor_beam/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1thjgr9>

---

**💬 Comments** (5 archived; Reddit counted 4) · Sort by: **Top**

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · May 19, 2026, 12:30 UTC

I found it interesting that this one does NOT have the final answer embedded anywhere in the intcode. For many other days, you can get the answer by running the intcode, or get the answer faster by doing the same computations as the intcode but more efficiently (for example, day 13 where you can run the program to score all bricks, or reverse-engineer the scoring and then score the bricks yourself, or day 15 where you can read the maze from the raw intcode once you reverse the encoding), but it still boiled down to one use of the program gets you the star. But on this day, even if you reverse engineer the three constants and write your own oracle function that returns the same answer with much less work, you STILL have to follow that up with a higher layer of programming to query the oracle more than once to get at the final answer.

With that in mind, figuring out the most efficient use of the oracle becomes important. Solving part 1 with 2500 oracle queries vs. with fewer than 100 becomes a noticeable speedup when you still use the intcode rather than an extracted oracle.

Eric's official sample exposed a flaw in my original solution - I had assumed there would be only one discontinuity between the origin and the rest of the beam, and that the rest of the beam could be found by row 6 (true for my input). But his example has 2 discontinuities - the two lines were close enough together that there was more than one row where there was no integer point between the two lines, but separated by other rows with a small island that does need counting. Row 10 turned out to be a safer starting guess for finding the main beam than row 6. So after quite a bit of rework yesterday, I not only fixed my code to solve Eric's example, but to now get the solution in 143 intcode runs, compared to my previous best of 497 intcode runs.

I now solve in three phases. First, determine an approximate slope to a ratio better than 1 part in 1000, where my approximation is just outside the actual lines (ie. querying whether something is between my slopes can give false positives because it is slightly wider, but never false negatives). I did this by reading along row 10 for the initial lower bound, and down column 10 for the initial upper bound, then did a series of doubling the scale and further advancing upper and lower to match. After 8 rounds, I had an upper slope of 965/1280, and also a lower slope, with only 39 intcode runs.

With the slope in hand, the part 1 query can first filter out any point outside my slopes as 0, and any point more than two squares inside both slopes as 1, leaving only the points on or just inside my slope where I have to check intcode for accuracy. So tracing down the left and right lines and accounting for the edge at 50, it took less than 200 comparisons to my slopes, but that in turn needed only 86 intcode runs.

And with slopes in hand, it was easy to compute a rough starting point for part two by solving the system of linear equations, ending up with: `x2 = (99*l * (u+s)) / (s*s - l*u), y1 = s*x2 / l - 99`. Rough because it underestimates due to my slope being outside the original, but close enough that from there walking down the diagonal to find the actual point only took 18 more intcode runs.

All told, I cut my m4 runtime from 1.4s back in 2019, to 400ms when using intcode or 11ms when using my reverse-engineer oracle.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1thjgr9/2019_day_19_in_review_tractor_beam/omnra57/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_omnra57)</sub>

> **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · May 19, 2026, 13:10 UTC
>
> My input also has 2 empty rows at the top.  It's probably why interpolating a good spot came up quite short for me.  A narrow beam has lower granularity, and the rounding problems scale up.  
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1thjgr9/2019_day_19_in_review_tractor_beam/omnyilp/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_omnyilp)</sub>

> **[u/unhinged\_observer202](https://www.reddit.com/user/unhinged_observer202/)** · Jun 12, 2026, 13:29 UTC
>
> it's basically just a black box this time. you can't cheat the system by just reading the memory or parsing the instructions like we did in previous days. you actually have to implement the search logic yourself or you're stuck. it makes the intcode feel way more like a real function call and less like a data structure you can exploit.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1thjgr9/2019_day_19_in_review_tractor_beam/or853t1/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_or853t1)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · May 19, 2026, 12:41 UTC

Potentially useful links for anyone using this post to help solve the problem or test their solution:

[An intcode program that produces the same beam as part 1](https://www.reddit.com/r/adventofcode/comments/ectl0x/2019_day_19_intcode_programs_for_the_puzzle/), and the smaller example beam for part 2 that lets you find a 10x10 square

A [deep dive disassembly analysis](https://github.com/dhconnelly/advent-of-code-2019/blob/master/day19/asm.txt#L146) that comes up with the [quadratic relationship](https://dhconnelly.com/advent-of-code-2019-commentary.html#day-19) determining the two lines, and even has a [Desmos graph](https://www.desmos.com/calculator/p6gk55drwm) (with the usual algebraic positive x up instead of Eric's usual positive x is down) where you can plug in your own constants

[Eric's sample](https://github.com/topaz/aoc2019-intcode/blob/master/samples/day19.intcode) (with constants 150, 61, 14)

Solution with a [nice writeup on solving the system of equations](https://topaz.github.io/paste/#XQAAAQDeBwAAAAAAAAAzHIoib6pMX4gszwa4sWe2v/YEWnXtlGxbTY+nmmg/bWuDvrVEtKJlqGgAA9bZn/7XEJM5D/hi0qmvZeru1MlMZoVDNQPB9QGE1I3hV9V3zXMyJ+hYvACr8Kbm2GygmS+Br3b0TIlHItfaMnU5wXxw7PHu5r6/MrUioaZcuiBFy6hdkfhmqxEp7A26tMJAL8pYBnb3QjsiKjKqH/y0+2Rjz07+K5fMhUUbq6Zn4G77UrPQPYX5yhPdqdvnP40P4NsN2qFFdasTlDySrzi4cPklhdvo99k7nZm1RpoO2YWm2HfJ+xD6MOx8Yp2AKauegT48ZWuUzuFbXM0sMXhC3jjX5Fc3wAkHV20BmkAlKqDvyYWlys+UzAs4AlYElhd4Lj4jrqSJH+V9NWNBxntUm/mtDJzDYaOSSftZQ13Re1xZwY4EBf6xQeuWHD4jk27bnl3FObkEMPBm3ztFI8BDhPRncjAkXfumQT6bQ/W/jjVJd6bOrAfTV1q1ghdH6v5oa89J1nHna2ZKsCOJzgYMT7WjSwtPdiU2nzTE4QG9+ZeNAmHRdIvrNtPF6NLurH68zvFInIPvD8CH6fywl+XqcnAknDOmM4M1WCaOSLDxCtX/QfY5jJM1E4vZwdo2yoHql1lL9+8jc+O2sxhjz/2NJ2ujUIeAFm/X+tuwzXh6ntSa1v6Iptp6zbfLHu7Hp4V4T03KzCgCWXBpCXeGGqUk/l38g0bWbqcvTQUiUGz83T7Db4dBAP0Olu8WSU01NJz9bCQ3ZWW8Rtpo4EuIX1LN16MK2PUpbodgqzB9y2rUfz9REHgHDCjxyEV/R4d96U6K6M9MbFb0sb2FFCz+MgS5yPwEAZLG7J4DB5AQZA1M2/NT20GRJccyUZKH1wtoQoUG1vepU3fCvT9PhuJmBgEfmXHdCu8F0F6bSB/5RasYi722u4HkkH7Du4DOkwk9cKDuztpTOK2j1FJp2IavMMgIZ3wALOe6FpJM3b3Twb5ekKIXegaGkC3uIFV8va2V7iADtqlYJWY+GQbjOpi4zdO0n7mR5QQNuoxIAK8pSguzzhbMy3o630iThQg4oqIbGj9u8ZPuHcv1SYe0rP0kXGoi+k32aSSC/++kS7c=) to find a starting point for part 2 with fewer intcode probes

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1thjgr9/2019_day_19_in_review_tractor_beam/omntajl/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_omntajl)</sub>

---

**[u/Boojum](https://www.reddit.com/user/Boojum/)** · May 19, 2026, 20:08 UTC

For Part 2, I went with something like your sliding window approach but less elegant.  I followed the right edge the beam and while checking the other three corners of the square.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1thjgr9/2019_day_19_in_review_tractor_beam/omqhz7a/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_omqhz7a)</sub>
