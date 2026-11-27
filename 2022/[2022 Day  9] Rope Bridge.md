# \[2022 Day 9\] In Review (Rope Bridge)

`Other`

We get to the rope bridge on the map, and decide to model rope physics as we cross.  Even while falling after the bridge breaks.

The input is a list of absolute direction moves for the head of the rope to take (UDLR and a number of steps, at most 19).  The rest of the rope follows along... moving when it has to (Chebyshev distance > 1 from the piece ahead), and otherwise staying at rest (as Newton says it should).  For part 1, we only have one piece in the tail, for part 2 we extend it to 9.  And we want to track how many different locations those end up in.

So I just did the very basic thing of a straight simulation.  Since we want all the in-between spots the tails rest on, not just those at the end of the move, that's a pretty good reason to just do the moves stepwise... iterating for the number of steps and pulling the rope along, and throwing the tail into a set/hash to record the unique places it lands.

There are a few little things to work out from the description, like the vector for movement.  But just looking at the examples and reading it... I immediately thought "roach movement from DROD".  That's not the first or best example of it, but I'd played a lot of DROD.  And DROD looks like a hack-and-slash dungeon crawler, but is perfectly deterministic hand designed puzzle game (most of the time).  Where puzzles often require you to keep monsters alive and manipulate them into positions.  Which means that the movement patterns get really ingrained.  So I did end up calling the subroutine to calculate the vector (which just uses `<=>`) "roach_move".

So this was another one of just doing the thing and staying away from any potential chaos that the rope movement might bring.  The problem is small so it's fine (2000 lines, 19 steps max, 10 knots).

⇧ **5** ⇩ (100% upvoted) · 💬 **5** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1vji8wx/2022_day_9_in_review_rope_bridge/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1vji8wx>

---

**💬 Comments** (5 archived) · Sort by: **Top**

---

**[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Aug 9, 2026, 10:10 UTC

Since the simulation for each link only depends on the link ahead in the chain, I think it should be possible to solve part 1 and part 2 in the same simulation pass. Looking at the repos of the usual suspects there might be some performance left on the table from running each part independently.

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1vji8wx/2022_day_9_in_review_rope_bridge/p2mc10z/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p2mc10z)</sub>

> **[u/ednl](https://www.reddit.com/user/ednl/)** · Aug 9, 2026, 13:23 UTC
>
> At the time I copied [/u/N-R-K](https://www.reddit.com/user/N-R-K/) 's [C solution](https://codeberg.org/NRK/slashtmp/src/branch/master/AoC/2022/d09-hashtable.c) to marvel at the speed and look at it later. I added my timer but only just now. There's a very large static hash table that needs to be reset between runs, that might be a significant part of the runtime which is 15 µs on an M4 but impossibly slow on a Pi5 https://github.com/ednl/adventofcode/blob/main/2022/09-nrk.c
>
> <sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1vji8wx/2022_day_9_in_review_rope_bridge/p2n4gf7/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p2n4gf7)</sub>

> **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Aug 10, 2026, 05:20 UTC
>
> Yep.  I didn't mention that, but that's exactly what I did... the tail for part 1 is clearly the first knot in part 2.
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1vji8wx/2022_day_9_in_review_rope_bridge/p2s3yl9/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p2s3yl9)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Aug 9, 2026, 12:24 UTC

My initial m4 solution hard-coded all 25 possible deltas between one knot and its successors for the decision of what to do (delta to apply or short-circuit the chain), so my git comments at the time concluded that this was the first day of 2022 that I wouldn't golf. But I did solve both parts in one pass over the file, by hashing positions for both knot 1 and 9 while running a single 9-tail emulation, with an offset of 500 in both axes to avoid negative numbers. Runtime is less than half a second, and the space in the input makes this one extremely easy to parse (a simple translit of space into ( and newline into ) makes every line a macro call, without jumping through any hoops normally needed for byte-at-a-time).

But this week I decided to try golfing anyway. It turns out the modeling dx<sup>2</sup> + dy<sup>2</sup> > 3 ? sign(dx),sign(dy) : 0,0 as the delta to apply to the tail works great for the relation between each two knots. I'm currently down to 486 bytes when relying on GNU m4's ** extension operator, with more ideas for compression to still try.

    define(d,$0efine($@))d(b,`ifdef($1.$2.$3,,`d($1.$2.$3)d(`p$3',p$3.)')')d(a,`d(
    `$1',eval($1+$2))$1,')d(v,`b(a(`x$1',$2)a(`y$1',$3)$1)ifelse($1,9,,`v($4,c(x$1,
    y$1,x$4,y$4),incr($4))')')d(s,`eval(($2>$4)-($2<$4))')d(p,`d(x$1,0)d(y$1,0)d(
    p$1)ifelse($1,9,,`p(incr($1))')')p(0)d(c,`ifelse(eval(($1- $3)**2+($2-
    $4)**2>3),1,`s(,$@),s($@)',`0,0')')d(U,0 -1)d(D,0 1)d(L,-1 0)d(R,1 0)translit(
    _(include(I)),. d(_,`ifelse($3,,,$3,0,`_(',`v(0,$1,$2,1)_($1,$2,decr($3))')')
    ,(,))len(p1) len(p9)

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1vji8wx/2022_day_9_in_review_rope_bridge/p2mu9l1/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p2mu9l1)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Aug 9, 2026, 09:03 UTC

I wrote more or less the same straight simulation in Perl, with two separate hashes to gather all the cells that the tail touches. My program also prints out the final board state and size+location, possibly in preparation for a Rust flat offset array implementation that I never got around to writing.

Grid is 219 x 340, Lower Left at -165,-64

Something like 512x512 with -256,-256 offset would probably work for all inputs? That would require 256 kB which is still within the CPU level 2 or 3 cache size on any less than 20 year old PC.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1vji8wx/2022_day_9_in_review_rope_bridge/p2m4dva/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p2m4dva)</sub>
