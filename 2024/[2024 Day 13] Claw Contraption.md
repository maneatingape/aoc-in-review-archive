# \[2024 Day 13\] In Review (Claw Contraption)

`Other`

Next up is the resort with the hexagonal life floor tiles, where we tried to have a vacation in 2020, only to be called back immediately.  They now also have an arcade with claw machines, and so we set about calculating which prizes are winnable and how few tokens we'd need to spend to do that.

The input lists the configuration for each of 320 machines in paragraphs of 3 lines.  There are two buttons: A and B (that cost 3 and 1 tokens to press respectively) that will move the claw some positive distance in the X and Y axis.  The goal is to get it to the given prize coordinates.  And since the buttons can't be partially pushed, that makes each a system of linear [Diophantine equations](https://en.wikipedia.org/wiki/Diophantine_equation).

My initial solution was just to brute force by looping from 0 to 100 for each button and testing them.  This is the classic quick solution to see what exactly part 2 will be.  Which is that the target just gets shifted by 10 trillion on each axis.

So I quickly did some algebra:

    Button A: X+94, Y+34
    Button B: X+22, Y+67
    Prize: X=8400, Y=5400
    
    Solve:
    
        (94a + 22b = X) * 34
      - (34a + 67b = Y) * 94
    
     => 34(22b) - 94(67b)     = 34X - 94Y
        b * (34(22) - 94(67)) = 34X - 94Y
    
        b = (34X - 94Y) / (34(22) - 94(67))
    
    Can do the same for a.
    Test for integer solutions with (numer % denom == 0).

That's the note in the directory.  Yes, I used numbers as variables... they're constants, and I find that its sometimes easier to see what's happening if everything isn't a letter.  Of course, once you see this, you notice these are determinant/determinant, and so I had just derived [Cramer's Rule](https://en.wikipedia.org/wiki/Cramer%27s_rule).  Making it a bit of a callback to the hailstones in Never Tell Me the Odds.

    my $a_numer = $target->[X] * $b->[Y] - $target->[Y] * $b->[X];
    my $b_numer = $target->[Y] * $a->[X] - $target->[X] * $a->[Y];
    
    my $denom   = $a->[X] * $b->[Y] - $a->[Y] * $b->[X];
    
    # Test for integer solution
    if ($a_numer % $denom == 0 and $b_numer % $denom == 0) {
        return (A_COST * $a_numer / $denom + B_COST * $b_numer / $denom);
    }

There are other ways to get to this.  For example, you could use Linear Algebra, and express things as `Ax = T` with matrices:

    [91 22] [a]  =  [8400]
    [34 67] [b]  =  [5400]

Then `x = A-1 * T` (after multiplying both sides by A<sup>-1</sup> on the left).  This is easy  to solve if you remember the formula for the inverse of a 2x2:

            -1
    [ a b ]     =     1     [ d -b ]
    [ c d ]       --------- [-c  a ]
                   ad - bc
    
    Note: the determinant = ad-bc, so constant in front is 1/det(A).

The nice thing about this problem is that this just works... none of the determinants for the button pushes is zero (and so this gives the unique solution, you just need to verify if it is integer).  In serious code you'd need to protect against and handle that stuff.  For AoC, I ran it and saw no division-by-zero errors pop up and submitted the answer.  Because things turning out surprisingly nice isn't so surprising in AoC. 

Of course this is a simple formula, so once we get rid of the non-digits in the input, dc can handle it easily (it also doesn't have negatives to worry about converting):

    tr -c '[0-9]' ' ' <input | dc -e'?10000000000000' -e'so[dlar/3*rlbr/+ls+ss0]sS[lo+sylo+sxdlx*3Rdly*3Rr-sa3Rdlx*5Rdly*3R-sb4R*_3R*-ddlar%rlbr%+0=Ss.z0<M]dsMxlsp'

The use of `?` here is just to slurp the entire input in (tr is also replacing the newlines here) before putting the amount to shift the targets on top (change that to 0 for part 1), and so will work still with the new dc.  Nothing really fancy here.

And so, this was a light algebra problem, very suitable for a day 13.

⇧ **3** ⇩ (100% upvoted) · 💬 **8** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1x4piya/2024_day_13_in_review_claw_contraption/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1x4piya>

---

**💬 Comments** (8 archived) · Sort by: **Top**

---

**[u/Radiadorineitor](https://www.reddit.com/user/Radiadorineitor/)** · Oct 13, 2026, 08:22 UTC

This problem was relatively easy to solve in Dyalog APL since it has a [built in function to solve linear systems of equations](https://docs.dyalog.com/20.0/language-reference-guide/primitive-functions/matrix-divide/). You just had to apply a little filter afterwards because the machines for which you couldn't get the prize would come out as needing a non-whole and/or negative number of button presses, which doesn't make sense in the context of the problem.

    p←⎕D∘(⍎¨∊⍨⊆⊢)¨¨(×∘≢¨⊆⊢)⊃⎕NGET'13.txt'1
    F←{3⊥⌊⍛≡⍛×(⍺+3⊃⍵)⌹⍉↑2↑⍵}¨ ⋄ ⎕PP←34
    +/0 1E13 F⍤0 1⊢p ⍝ Parts 1 and 2    

<sub>⇧ **5** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1x4piya/2024_day_13_in_review_claw_contraption/pgfx1zn/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pgfx1zn)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Oct 13, 2026, 12:20 UTC

I finished the transposition from a vector of puzzle structs to a struct of vectors, one for each of ax,ay,bx,by,px,py and that was a lot faster!

My time dropped immediate from 57 us to 6535 ns, half of what Ape has posted. :-)

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1x4piya/2024_day_13_in_review_claw_contraption/pggu7qm/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pggu7qm)</sub>

> **[u/ednl](https://www.reddit.com/user/ednl/)** · Oct 13, 2026, 19:03 UTC
>
> Same, see https://old.reddit.com/r/adventofcode/comments/1x4piya/2024_day_13_in_review_claw_contraption/pgjfgc1/
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1x4piya/2024_day_13_in_review_claw_contraption/pgjfmqo/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pgjfmqo)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Oct 13, 2026, 09:52 UTC

I must admit I was a little bit disappointed when I saw part2 and realized that (a) The input about different cost of A and B presses does not make this an optimization problem, and (b) a pure numeric solver similar to your math above works directly.

I was afraid of u64 overflows, so I actually solved it with floating point, before adding epsilon (=0.0001) to the answer and truncating to an integer. I did not use modulus to check my answer, just plugged the A and B values into the original formula and checked that it matched.

Even the Perl solver ran in a handful of milliseconds, I'm looking at a vectorizable Rust version now.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1x4piya/2024_day_13_in_review_claw_contraption/pgg7vwx/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pgg7vwx)</sub>

---

**[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Oct 13, 2026, 12:05 UTC

I enjoyed this one. What made it nice for me was that even without knowing Cramer's Rule, or remembering what a determinant is, working through the simultaneous equation didn't require any more than secondary school maths and you only needed a couple of 0 checks and divisibility checks to rule out the non-Diophantine solutions. Very accessible for those of us who need to knock off \~11 months of rust on our maths skills every December!

The derivation I recorded in my comments:

    (1) := Ax.m + Bx.n = Px
    (2) := Ay.m + By.n = Py
    
    (1)*By => (3) := (By.Ax).m + (By.Bx).n = By.Px
    (2)*Bx => (4) := (Bx.Ay).m + (Bx.By).n = Bx.Py
    
    (3)-(4) => (5) := (By.Ax).m - (Bx.Ay).m = By.Px - Bx.Py
    => (By.Ax - Bx.Ay).m = (By.Px - Bx.Py)
    => m = (By.Px - Bx.Py) / (By.Ax - Bx.Ay)
    
    (1) => Bx.n = Px - Ax.m
    => n = (Px - Ax.m) / Bx

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1x4piya/2024_day_13_in_review_claw_contraption/pggrjmi/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pggrjmi)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Oct 13, 2026, 12:20 UTC

My git history says I wasn't thinking very hard when I solved part 1 by brute force, with over 1 second of runtime to try all combinations up to 100, before waiting to solve part 2 on a different day. But then it obviously clicked that it was just a pair of linear equations, because my rewrite into the analytic solution completed in 10ms runtime for part 1, before getting back up to 2 seconds runtime for the part 2 star, all because emulating 64-bit division on top of 32-bit math in m4 is orders of magnitude slower than the one-eval() computation possible in part 1. I had some further commits getting that runtime down to half a second by doing as much preparatory work in 32-bit math as possible, and making the 64-bit division algorithm more efficient.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1x4piya/2024_day_13_in_review_claw_contraption/pggubxw/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pggubxw)</sub>

---

**[u/ednl](https://www.reddit.com/user/ednl/)** · Oct 13, 2026, 19:02 UTC

After inverting the matrix, it's straightforward to parse the input and solve the puzzle in one pass; the claw machines are completely independent. That also means you don't need long arrays of all the variables, you can do everything with singular local variables: ax, ay, etc. However, for some reason it was a little faster to have two loops: first for parsing then for solving, which also meant I needed the arrays (or vectors, but just like Terje: nothing really vectorised). The difference wasn't huge but consistent: M4 2.15 vs. 2.44 µs, M1 3.58 vs. 3.74 µs, and Pi5 reversed! 10.92 vs. 10.56 µs.

So 2.15 µs is a great result, helped by the fast division of M-series CPUs. But it's a shame, I like the version with simple variables much better.

* Fast: https://github.com/ednl/adventofcode/blob/main/2024/13.c
* Nice: https://github.com/ednl/adventofcode/blob/main/2024/13alt.c

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1x4piya/2024_day_13_in_review_claw_contraption/pgjfgc1/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pgjfgc1)</sub>

> **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Oct 13, 2026, 20:28 UTC
>
> I am pretty sure that Godbolt would confirm that we have effectively the same solution, even if I don't currently separate out the det calculation: Common subexpression elimination has been a standard compiler trick since at least 1990. :-)
>
> Also, if you first calculate a / b, and then a % b, the compiler will do that with a single DIV without using lldiv().
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1x4piya/2024_day_13_in_review_claw_contraption/pgk0psp/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pgk0psp)</sub>
