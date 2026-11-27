# \[2024 Day 10\] In Review (Hoof It)

`Other`

Today we are going to help a reindeer reconstruct the hiking trail map of an area recently scoured by lava. We have a digital height map (0 to 9) and are told to, for all starting points (elevation 0) find out how many peaks (elev. 9) can be reached from that point while always climbing exactly one level per step.

The total peaks sum is the part1 answer.

Solving this reminded me a lot of several previous map search puzzles, so I did it the obvious way: Use the input as a linear flat map, with newlines as a guard between each horizontal line and the next. I also put a line of guard characters before and after the input.

Next was a scan of the input map, for each '0' start a recursive DFS, using a parallel seen\[\] array to note visited cells, then just aggregate the counts.

In hindsight, it would probably be better to cache the search results from each visited cell, so that later searches could reuse the work previously done.

For part2 we are instead told to count how many different ways there are to reach a top, here I also used a recursive search, but totally forgot to make it memoizing!

Adding just two lines just now to return early with a cached answer, otherwise do the search and cache the result made my code more than twice as fast. The only reason it wasn't even larger was because every path had to be just/exactly 8 steps long, with very limited fanout, so the total overhead wasn't anything like previous search puzzles where a cache could very often save 95-99% of the work.

⇧ **4** ⇩ (100% upvoted) · 💬 **13** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1x1y110/2024_day_10_in_review_hoof_it/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1x1y110>

---

**💬 Comments** (13 archived) · Sort by: **Top**

---

**[u/Boojum](https://www.reddit.com/user/Boojum/)** · Oct 10, 2026, 07:51 UTC

For Part 2, I used a BFS with a sort of dynamic programming approach.  For each of the trail heads, I'd start a BFS and marking the rating of the trailhead as one.  Then, as the BFS continued it, it would *add* the current cell's rating to each valid neighboring cell's rating (with untouched cells starting at zero).

Because each time the paths merge they have to have the same path length, all possible paths leading to a given cell will have been processed by the BFS by the time we're ready to process that cell.  Which means that at that point in time, the rating for that cell is now fixed and we can propagate it onward to the neighbors.

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1x1y110/2024_day_10_in_review_hoof_it/pf09kzf/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pf09kzf)</sub>

> **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Oct 10, 2026, 10:46 UTC
>
> I'd been wondering whether a dynamic programming approach would be a good approach, I think I'll give that a go when I revisit this one, thanks!
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1x1y110/2024_day_10_in_review_hoof_it/pf0v29o/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pf0v29o)</sub>

> **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Oct 10, 2026, 10:50 UTC · edited Oct 10, 2026, 13:03 UTC
>
> I did a similar BFS solution in m4. Part 1 and 2 are computed with the same 9-step pass over the grid - part 1 is the number of 9s that have a rating, and part 2 is the sum of those ratings, completing in about 120ms. I then took it one step further and golfed my solution to 520 bytes:
>
>     define(d,push$0ef($@))d(c,s($1))d(f,`_(*,decr($1),$2,a(eval($2+$3defn(-
>     ))))$1,$2,')d(a,`$1,defn($@)')d(s,`,$2,(shift($@))')d(l,_(!,$0en($1),$1))d(
>     _,`ifelse($1$2,!0,`e(0)',$1,!,`_(%,-substr(.$3,$2,1),$2)_(!,decr($2),$3)',
>     $1$2,%-0,`d(0,$3)d(.$3,`,$3')',$1,%,`d($2,$3)d($3,$2)',$1$2,*$5,`d(a(.$4,
>     .$3))',$1$3,;,`.d($2,.)',$2,-10,,$1$3,,`e(decr($2))',$3,,,$1,-,`_(;,a(
>     $2.$3))_(-,$2s$4)d(a.)',$1$2,-9,`_(-,$3c(defn(.$3)))e(-9)',$1,,`e(f(f(f(f(
>     $2,$3)-!!)!!)-))')')d(e,`_(,a($1)popdef($1))')len(l(include(I))) len(defn())
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1x1y110/2024_day_10_in_review_hoof_it/pf0vk9a/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pf0vk9a)</sub>

> **[u/ednl](https://www.reddit.com/user/ednl/)** · Oct 10, 2026, 13:31 UTC · edited Oct 10, 2026, 15:41 UTC
>
> Huh, I thought I understood the idea but apparently this is not it, result is about 3x too high. (Note this is only for part 2, as you mentioned.)
>
>     static int step(const int ix, const int prev)
>     {
>         // EDIT: no diagonals!! d'oh.
>         // if (map[ix - COLS - 1] == prev) path[ix] += path[ix - COLS - 1];
>         if (map[ix - COLS    ] == prev) path[ix] += path[ix - COLS    ];
>         // if (map[ix - COLS + 1] == prev) path[ix] += path[ix - COLS + 1];
>         if (map[ix        - 1] == prev) path[ix] += path[ix        - 1];
>         if (map[ix        + 1] == prev) path[ix] += path[ix        + 1];
>         // if (map[ix + COLS - 1] == prev) path[ix] += path[ix + COLS - 1];
>         if (map[ix + COLS    ] == prev) path[ix] += path[ix + COLS    ];
>         // if (map[ix + COLS + 1] == prev) path[ix] += path[ix + COLS + 1];
>         return path[ix];
>     }
>     // [...]
>     for (int i = BEG; i < END; ++i)
>         if (map[i] == HEAD)
>             path[i] = 1;  // base
>     for (int height = HEAD + 1; height < GOAL; ++height)
>         for (int i = BEG; i < END; ++i)
>             if (map[i] == height)
>                 step(i, height - 1);  // accumulate
>     int sum = 0;
>     for (int i = BEG; i < END; ++i)
>         if (map[i] == GOAL)
>             sum += step(i, GOAL - 1);  // final path count
>     printf("%u\n", sum);
>
> https://github.com/ednl/adventofcode/blob/main/2024/10alt.c
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1x1y110/2024_day_10_in_review_hoof_it/pf1lqoi/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pf1lqoi)</sub>
>
> > **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Oct 10, 2026, 14:36 UTC
> >
> > Why are you searching diagonals instead of just cardinals?
> >
> > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1x1y110/2024_day_10_in_review_hoof_it/pf1ytoc/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pf1ytoc)</sub>
> >
> > > **[u/ednl](https://www.reddit.com/user/ednl/)** · Oct 10, 2026, 15:24 UTC
> > >
> > > Because I'm dumb.
> > >
> > > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1x1y110/2024_day_10_in_review_hoof_it/pf293ao/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pf293ao)</sub>
> >
> > > **[u/ednl](https://www.reddit.com/user/ednl/)** · Oct 10, 2026, 15:28 UTC
> > >
> > > Correct result now, but it's not fast. This part 2 alone takes about 12 µs when my complete program with DFS runs in 9.25 µs.
> > >
> > > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1x1y110/2024_day_10_in_review_hoof_it/pf29vbb/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pf29vbb)</sub>

---

**[u/musifter](https://www.reddit.com/user/musifter/)** · Oct 10, 2026, 08:22 UTC · edited Oct 10, 2026, 08:54 UTC

For this one, I also used sentinels on the right and bottom, but used 99 for Perl and Smalltalk.  For dc, I used 0... because when reading in the input, I incremented the values by +3 when storing, so that when recursing, the valid number to move to is equal to the stack size (so it doesn't need to be tracked, and the size increases by 1 (the position) each level)).

    dc -e'1?[40[rA~3+3Rd3Rr5Rd41*r_6R+:m1-d0<X]dsXx++1+?z1<Y]dsYx[s.q]sQ[ls1+ss]sS[d;h0=S1r:hq]sH[d;mz!=Qd;mC=Hd1+lRxd1-lRxd41+lRxd41-lRxs.]sR41*[0ShdlRx1-d0<L]dsLxlsp' <input

    dc -e'1?[40[rA~3+3Rd3Rr5Rd41*r_6R+:m1-d0<X]dsXx++1+?z1<Y]dsYx[s.q]sQ[ls1+sss.q]sS[d;mz!=Qd;mC=Sd1+lRxd1-lRxd41+lRxd41-lRxs.]sR41*[dlRx1-d0<L]dsLxlsp' <input

I remember this as one where some people accidentally did part 2 mistakenly for part 1 and just needed to undo.  That wasn't me though.  The parts were very similar:

Smalltalk (after collecting bags of tails for each head) is just the difference between treating things as a Set or Bag (it makes part 1 look more complicated when done together... but without part 2, you don't need the Bags and things are simpler):

    " Part 1 is sum of unique tails from each head: "
    ('Part 1: %1' % {(trails collect: [:head | head asSet size]) sum}) displayNl.

    " Part 2 is sum of the size of all Bags (routes): "
    ('Part 2: %1' % {(trails collect: #size) sum}) displayNl.

Perl (just keeping a count in a hash of the routes, part 1 is keys, part 2 is values... again, part 1 is the simpler here because it doesn't care about the values at all, it's just using the hash as a set):

    foreach my $head (@trailheads) {
        my %res = &recurse( $head );
        $part1 += scalar keys %res;
        $part2 += sum values %res;
    }

And for that dc:

    26,27c26
    < [ls1+ss] sS                 # sum++
    < [d;h 0=S 1 r:h q] sH        # hash(pos) = 1, sum if first and return
    ---
    > [ls1+ss s.q] sS             # sum++, clear frame and return

Which is just adding a macro in front of the summing macro that uses a hash array for tracking if it's the first.  So this one was simpler for part 2, because this approach required adding a uniqueness check before incrementing the count.

I've finally done with traveling and things have settled down so I can take back posting tomorrow.

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1x1y110/2024_day_10_in_review_hoof_it/pf0dcvc/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pf0dcvc)</sub>

> **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** `OP` · Oct 10, 2026, 09:13 UTC
>
> I have already written tomorrow's post, but if you can take 12++ that would be great!
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1x1y110/2024_day_10_in_review_hoof_it/pf0jdtl/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pf0jdtl)</sub>
>
> > **[u/ednl](https://www.reddit.com/user/ednl/)** · Oct 10, 2026, 09:55 UTC
> >
> > You might want to post it as a reply then, it is Musifter's project after all. I also look forward to more "Review" details, not just "how I solved it", even though I'm guilty of going that way as well. Not criticising your help, it was appreciated by all, I'm sure.
> >
> > <sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1x1y110/2024_day_10_in_review_hoof_it/pf0ofub/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pf0ofub)</sub>
> >
> > > **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** `OP` · Oct 10, 2026, 12:23 UTC
> > >
> > > I agree, he writes much better problem expositions.
> > > Please go for it [u/musifter](https://www.reddit.com/user/musifter/)
> > >
> > > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1x1y110/2024_day_10_in_review_hoof_it/pf19cic/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pf19cic)</sub>

---

**[u/ednl](https://www.reddit.com/user/ednl/)** · Oct 10, 2026, 05:01 UTC

One of those days where part 2 is actually easier than part 1. Well, depending on how you implement the solution, I guess. I also used a DFS for part 1, but with a stack which is of course conceptually the same as a recursive function. I thought this way it was easier to keep count, not having to pass sum1 and sum2 around, because I combined both parts in that one DFS. For part 1, mark every top reached as seen and only count unseen tops. For part 2, simply count every top.

I used a bitset as the 'seen' array but still thought it was wasteful because for every trailhead I need to reset that whole array when only a few bits are set. It's 34x u64 = 272 bytes. With 221 trailheads (zeros) in my input, that's a lot of resetting. So I tried building a map of tops: a second grid the same size as the input, set an ordinal number at each top location, use the original grid index to get each top number. There were only 170 nines in my input, so just 3x u64 needed as the seen bitset. But with the extra parsing loop and the extra indirection, it was slower! Maybe a hashset could help here but it would have to be really fast.

Runtime: M4 9.25 µs, M1 14.9 µs, Pi5 45.4 µs. https://github.com/ednl/adventofcode/blob/main/2024/10.c

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1x1y110/2024_day_10_in_review_hoof_it/pezo7vy/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pezo7vy)</sub>

> **[u/ednl](https://www.reddit.com/user/ednl/)** · Oct 10, 2026, 08:43 UTC
>
> This my whole DFS per trailhead, which combines parts 1 and 2:
>
>     Pair count = {0};
>     memset(seen, 0, sizeof seen);  // for part 1
>     do {
>         const char height = map[ix];
>         if (height != GOAL) {
>             const char next = height + 1;
>             if (map[ix - COLS] == next) push(ix - COLS);
>             if (map[ix + COLS] == next) push(ix + COLS);
>             if (map[ix - 1] == next) push(ix - 1);
>             if (map[ix + 1] == next) push(ix + 1);
>         } else {
>             if (!ismarked(ix)) {  // part 1
>                 mark(ix);
>                 count.part1++;
>             }
>             count.part2++;  // part 2
>         }
>     } while (pop(&ix));
>     return count;
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1x1y110/2024_day_10_in_review_hoof_it/pf0fva0/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pf0fva0)</sub>
