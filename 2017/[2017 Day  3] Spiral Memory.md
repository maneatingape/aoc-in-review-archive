# \[2017 Day 3\] In Review (Spiral Memory)

`Other`

Today's problem involves a new kind of spirally stored memory on an infinite grid.

I do like this sort of thing, you poke around and come up with a way to calculate a sequence.  My part 1 solution reminds me of exactly what my thought process was, because it does it in steps:

    my $ring = int( int(sqrt($input - 1) + 1) / 2 );
    my $start = (2 * $ring - 1) ** 2 + 1;
    my $pos = ($input - $start) % (2 * $ring) - ($ring - 1);
    my $dist = $ring + abs($pos);

First up, I get the ring the input is in... I clearly noticed that the numbers on the down-right diagonal are the odd squares.  Which makes sense, because the spiral at that point has made a square with an odd length side.  It's interesting here that I do delve into floats for a moment... that's something I typically avoid with AoC, but I'd forgotten I'd done it here.  But it's just for a moment.

Next, I want the starting point on that ring.  We take the previous rings end (which is an odd square), and add 1.  Simple enough.

Next... we have the ring, which is the Manhattan distance out, but we need to account for the sideways "position".  Here we're dividing the ring into four symmetric parts for each of the four sides.  It's nice to see that, the spiral gives us a geometric proof of the fact that odd squares are ≡ 1 mod 4 (the 1 being the center... and the rings all being 4 sided squares).  You can also get that from `(2n + 1)^2 = 4n^2 + 4n + 1 = 4n(n+1) + 1`.  And  notice that that `n(n+1)` is going to be divisible by 2.  Meaning they're also ≡ 1 mod 8), and so we can pull that out and relate odd squares to triangular numbers (they're of the form `8 * triangle(n) + 1`).  Which makes sense with the spiral as well... the initial ring has 8 squares, and you can see how each layer out fans those out by 1 which time (making triangles).   But that's all a diversion... but it helps explain why it's `% (2 * $ring)` (because we want 2 of the fanning octants).  I do like a geometric proof.  One of my favourites is the [3Blue1Brown proof of the Basil problem](https://www.youtube.com/watch?v=d-o3eB9sfls).

The last bit (`- ($ring - 1)`) is to shift the zero where it should be for the distance calculation.  Because the spirals don't start due East of the core, they follow the 2,10,26,... diagonal that's parallel and above the 1,9,25,... one.  So we need to shift by 1 less.  This gives us what we need for the sideways measure.

This sequence is OEIS [A214526](https://oeis.org/A214526).

For part 2, I do a recursive relationship to calculate (like it is described).  But I didn't bother doing a grid... I just make a list of the inner edge indices for the current side (after seeding things with a bit of the core to feed that (I did it up to the 11)).

    my @in = ($i - 2, ($in_start .. $in_start + $len - 1), 0, 0);

The `$i - 2` is the spiral coming down the previous side (i-1 is the corner, and i is the first one on the edge to calculate), and the zeros at the end are for wandering fully into the next corner (to avoid special cases).

This allows for building the new side... we always add the previous (which is why we go fully into the corner) and the three items from the inner spiral list.  Initially, I wasn't using `List::Util qw(sum)` for this, but a `foreach`.  Doing it this way has the coolness factor of an array slice of an array slice (with our indirect referencing through indices).  Giving a nice clean expression for what we're doing.

    LOOP:
    while (1) {
        my @in = ($i - 2, ($in_start .. $in_start + $len - 1), 0, 0);
    
        foreach my $j (0 .. $len) {
            $val[$i] = $val[$i-1] + sum @val[ @in[$j .. $j+2] ];
            last LOOP  if ($val[$i] > $input);
    
            $i++;
        }
        $in_start += $len - 1;
        $len += ($parity = !$parity);
    }

Once a side is done, we progress the `$in_start to $in_start + $len - 1` (that's clearly part of both inner edges).  Note that the $len needs to increase by 1, every other side.

That's how I tackled this one.  There's going to be lots of ways, including actually doing the grid and using coordinates to get your values.  This is OEIS [A141481](https://oeis.org/A141481), which even has a link back to this AoC problem.

⇧ **0** ⇩ (50% upvoted) · 💬 **4** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1rjh8jd/2017_day_3_in_review_spiral_memory/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1rjh8jd>

---

**💬 Comments** (4 archived) · Sort by: **Top**

---

**[u/ednl](https://www.reddit.com/user/ednl/)** · Mar 3, 2026, 10:17 UTC

If you use start instead of start+1, you can also subtract ring instead of ring-1.

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1rjh8jd/2017_day_3_in_review_spiral_memory/o8dypjl/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o8dypjl)</sub>

> **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Mar 3, 2026, 11:26 UTC
>
> I'm not really seeing the benefit of doing that.  The "ring-1" isn't something I see as needing to be fixed.  It makes perfect sense to me.  If it was "ring" I'd be much more confused and need to have written myself a big comment explaining why I was breaking spiral symmetry.  Nothing here is pretending to be somewhere it's not... everything is in its place.  When I wrote that solution, I was clearly trying to keep it simple and sensible, and I left it that way... I didn't overcook it.
>
> <sub>⇧ **0** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1rjh8jd/2017_day_3_in_review_spiral_memory/o8e6bfq/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o8e6bfq)</sub>
>
> > **[u/ednl](https://www.reddit.com/user/ednl/)** · Mar 3, 2026, 12:01 UTC
> >
> > Ok dude, whatever.
> >
> > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1rjh8jd/2017_day_3_in_review_spiral_memory/o8earnd/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o8earnd)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Mar 3, 2026, 11:29 UTC

I still remember the reddit discussions in 2017 as the reason I learned about OEIS. But I did get both of my stars with code I wrote myself, rather than just looking up the answer. My solution for part two blindly walked the spiral, adding up all 8 grid neighbors while defaulting them to 0, instead of only focusing on the (up to three) neighbors of the inner ring and the previous cell. So I might be able to go back and optimize - except that the solution is already blazing fast (m4 solved the grid walk in under 10ms)

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1rjh8jd/2017_day_3_in_review_spiral_memory/o8e6ofg/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o8e6ofg)</sub>
