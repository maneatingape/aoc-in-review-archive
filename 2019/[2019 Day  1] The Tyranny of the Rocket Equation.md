# \[2019 Day 1\] In Review (The Tyranny of the Rocket Equation)

`Other`

For 2019, having done Time, we move to another genre staple... Space.  Also, because it was the 50th anniversary of the first moon landing.  Santa is stranded at the edge of the Solar System...  which has many definitions, here it seems to mean the scattered disc.  He needs measurements from 50 stars to get his position.

First up is launching from Earth... which requires helping the Fuel Counter-Upper and the Rocket Equation Double-Checker.  And the task is a very appropriate day 1... just an list of numbers, one per line, we apply a simple function and sum for part 1.  No negatives, because these are module masses.  Making this a perfectly valid input for `dc`, no mangling required:

    dc -finput -e'0[r3/2-+z1<M]dsMxp'

As we can see, this is still a point when I wasn't trusting `?`, which results in a shorter solution (by 1 character), but involves making sure that the input is read and executed before the expression instead of just doing normal pipelining.

Part 2 gets into the "Tyranny" aspect... which is that the Rocket Equation basically has fuel on both sides... fuel moves the mass, and is part of the mass.  And here, we're working with discrete physics, so there's rounding and other considerations (the possibility of negatives, as mentioned in the problem)... leading to handwaving by "wishing really hard" for the last bits.  But other than catching the end case, it's a simple loop to accumulate to get the fuel masses to accumulate now.

    dc -finput -e'0[r[3/2-dd0<Ldd.1-/*+]dsLx+z1<M]dsMxp'

This is a slightly shorter version of my original... there I was handling the negatives with a branch, but here I do it with `dd.1-/*`.  The inner loop here is interesting because it isn't a tail recursion... it recurses down calculating values and then sums them on the way back up. 

This was the year when I started following AoC on Reddit, and noticed that I didn't see any Smalltalk on day one so I started doing it on a whim.  Badly, because I hadn't used it in over 20 years and it was spur of the moment with no prep and I forgotten most of it.  It wouldn't be until January when I'd really manage to get around to processing things, and realizing how much I'd forgotten and started cleaning things up (along with doing solutions for 2015).  My Smalltalk solutions have been better since.

My Perl solutions for 2019 show that I was working on C code at the time.  Perl was very much being used as "C with added features".  They aren't elegant, but sometimes that makes them a bit quicker.  They aren't quite as clean as I'd like going back and looking at them now... a lot of cruft making it harder to see what I was trying to do.

This is, of course, the year of Intcode... but that doesn't begin until day 2.

⇧ **4** ⇩ (100% upvoted) · 💬 **1** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1t0px6j/2019_day_1_in_review_the_tyranny_of_the_rocket/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1t0px6j>

---

**💬 Comments** (3 archived; Reddit counted 1) · Sort by: **Top**

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · May 1, 2026, 12:37 UTC

One of the more ... interesting ... solutions I've seen for this day was [here](https://git.sr.ht/~quf/advent-of-code-2019/commit/34263feb0c3f1b2014503bd4d60a5a0c8596a41a) \- a solution written in a dialect of Forth which itself was implemented on top of Intcode.  Which I then took and ran with as one of my benchmarks while I rewrote HenceForth to be more like ANSI Forth, and porting it to my [Barem4 engine](https://www.reddit.com/r/adventofcode/comments/1laodlk/comment/n052wba/?utm_source=share&utm_medium=web3x&utm_name=web3xcss&utm_term=1&utm_content=share_button) that implements computation using only m4's define macro (no conditionals, no math, just macro definitions and text concatenation).  There's something satisfying about solving a problem that on the surface requires integer division, when using a language compiled to a VM that has no native division operator, and where that VM itself is implemented on a framework with no math whatsoever, even if I have to use my hand-written ./filter to translate from ASCII into a format the VM can read.  Taking 4 minutes and 45 seconds to crawl through 100 lines of input was probably not how Eric envisioned this to be solved, but at least this command line gives a nice progress indicator as it goes:

    $ time ./filter 2019-day-1.hence | m4 -i --trace=line cripple.m4 barem4.txt \
      <(m4 -Dfile=hence-fast.intcode encode.m4) intcode.barem4 repl.barem4 - 2>&1 | cat -n

I guess the concept of rocket tyranny also applies to the slowdowns you get when solving this problem on top of ever-increasing layers of emulation.

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1t0px6j/2019_day_1_in_review_the_tyranny_of_the_rocket/ojb4y9v/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ojb4y9v)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · May 3, 2026, 09:44 UTC

This one was so easy/trivial that I never bothered with a Rust solution, only the original Perl:

    my $part1 = 0;
    my $part2 = 0;
    while (<>) {
        chomp;
        my $mass = $_;
        my $fuel = int($mass/3)-2;
        $part1 += fuel($mass,0);
        $part2 += fuel($mass,1);
    }

with the fuel() function calling itself recursively if the second parameter is true.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1t0px6j/2019_day_1_in_review_the_tyranny_of_the_rocket/ojnkhm3/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ojnkhm3)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · May 4, 2026, 17:33 UTC

Since this one is so short, I decided to golf it. Here is my m4 solution in 159 bytes (sadly, both newlines in the middle of the text are mandatory, so I can't quite collapse this into 2 lines):

    define(_,`ifelse($2,,`eval(($1>8)*($1/3-2))',$1,0,,$2,.,`+$1_(_($1),.)',$2,-,`))
    _(2+3*($1)',`+_($2)_($1_(_($2),.),')')_(2+3*(_(,translit(include(I)-,.
    ,())))

Run as `m4 -DI=day01.input day01.golfm4`; and completes in 45ms (quite a bit faster than several other of my golfed m4 creations).

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1t0px6j/2019_day_1_in_review_the_tyranny_of_the_rocket/ojwk77e/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ojwk77e)</sub>
