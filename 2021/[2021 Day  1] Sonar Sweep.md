# \[2021 Day 1\] In Review (Sonar Sweep)

`Other`

For 2021, we're on a ship when an Elf accidently drops the key to the sleigh overboard.  And so we find ourselves in a submarine, ready for adventures under the sea.  And the ASCII art is of the underwater trench we're going to be descending in, day after day.  The stars we need to collect this time will go towards boosting the antenna's signal to track the key.

For the first day, we're going to be figuring out how quickly the depth increases.  The input is simply a list of numbers, one per line (always good for a day 1).  They are generally increasing, but not monotonically so... and our task is to first count the number of adjacent values that increase.   This is the sort of thing that made me create a chain iterator, so I could just do things like this:

    sub chain (&@) {
        my $block = shift;
        return (map {&$block( $_[$_-1], $_[$_] )} (1 .. $#_));
    }

    say "Part 1: ", sum chain {$_[1] > $_[0]} <>;

Because, there were iterators for taking things in pairs, but not overlapping ones.  And I often find that's what I want.

For part 2, it wants us to do the same, but comparing sliding windows of size 3.  And it provides a nice diagram that made it perfectly clear that the middle two overlap and don't actually matter to doing this (the add the same amount to both).  So much so, that it's only in reading the question again now that I remembered that it isn't just "do part 1, but with the numbers 3 apart instead of adjacent".  Something that I expressed in Smalltalk as:

    (((depths allButLast: 3) with: (depths allButFirst: 3))
        count: [:pair | pair second > pair first]) displayNl.

Pair the depths of all but the last three, with the list of depths without the first three, compare and count.

Of course, being a day 1, and all numbers, I did dc for this day too.  Looking at my initial solution, I see that at this point I was still avoiding using the undocumented (and commented out in the official code) `R` command as well as not trusting the often problematic `?`.  And so initial solutions in this year used registers a bunch, as well as dealing with passing in the data as a code (just showing part 1 here):

    dc -finput -e'[lc1+sc]sIdsp[dlp>Ispz0<L]dsLxlcp'

Revisiting the problem later, and using `R` and `?` gave:

    dc -e'0??[d_4R-d.1+/+r?z2<L]dsLxrp' <input

But that won't work in v1.5.2 with the return of broken `?`.  So revisiting doing it without that again today, gives (part 1 and part 2 versions):

    dc -finput -e'0[r3Rd_4R-d.1-/+z2<M]dsMxp'
    dc -finput -e'0[r5Rd_6R-d.1-/+z4<M]dsMxp'

Three numbers increase in magnitude by two for part 2 (two are for stack rotations (one is negative and down), the third is for stack size to stop the loop).  A nice thing about this problem is that we can do it backwards... which is what feeding things this way does (`?` makes it smoother to do problems that require going forwards).

One of the tricks in these solutions is with `d.1-/` instead of checking if greater than.  This calculates `int(top / (top - .1))`... dc is arbitrary precision with a default is 0 (integers).  But `-` will extend the precision, whereas `/` will collapse it back.  And so this will not only turn the top into 1 if +'ve (and 0 otherwise), but will avoid division-by-zero errors.

And so we get a classic first day type problem... a list of numbers, and we don't even really do calculations with them, just compare and count.  It's a nice problem to make sure that your setup is good to go, and it does allow for some discovery (ie the sliding window overlaps) and playing around with how you want to do and express things.

⇧ **5** ⇩ (86% upvoted) · 💬 **11** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1ukbkvb/2021_day_1_in_review_sonar_sweep/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1ukbkvb>

---

**💬 Comments** (11 archived) · Sort by: **Top**

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jul 1, 2026, 10:46 UTC

This one was so simple that I got my stars for part 1 and 2 using golfed m4 (`m4 -DI=path/to/input day01.golfm4`) - part 2 changes two instances of 2 into 4 for the same 85 bytes as part 1:

    eval(define(m,`ifelse($4,,,+($4>$1)`m(shift($@))')')m(translit(include(I),`'
    ,`,')))

But it wasn't until now that I tackled solving both parts simultaneously, which I got down to 115 bytes:

    eval(!define(_,`ifelse($5,,`) eval($1',+($5>$4)`_($1+
    ($5>$2),$3,$4,$5,')')_(-3,0,0,0,translit(include(I),.
    ,())))

The new version is not much faster - it avoids the O(n<sup>2)</sup> effects of recursing by `shift($@)`, since I swapped from newline-to-comma in the original over to newline-to-close-paren in the joint version, but instead has an O(n<sup>2)</sup> effect from passing an ever-larger $1 string for the partial sum of part two.

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1ukbkvb/2021_day_1_in_review_sonar_sweep/ouvuxbj/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ouvuxbj)</sub>

---

**[u/TheZigerionScammer](https://www.reddit.com/user/TheZigerionScammer/)** · Jul 1, 2026, 10:55 UTC

Ahh, my first year doing Advent of Code, it'll be like going down memory lane. You never really forget your first year.

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1ukbkvb/2021_day_1_in_review_sonar_sweep/ouvw8oc/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ouvw8oc)</sub>

> **[u/Boojum](https://www.reddit.com/user/Boojum/)** · Jul 2, 2026, 06:50 UTC
>
> I was thinking much the same thing!  I'd vaguely heard of it before, but this was the year I'd joined a new company where there was a group doing it with an internal leaderboard, and I decided to give it a try.  I was instantly hooked!
>
> I remember starting off in C++, since that's what I mostly write.  Checking my repo, I see I lasted four days with that, before switching to Python and never looking back.  My Python was still pretty rusty back then, but it got a lot better.  (And I learned plenty of cool tricks from the megathreads.)
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1ukbkvb/2021_day_1_in_review_sonar_sweep/ov2k1z9/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ov2k1z9)</sub>

---

**[u/ednl](https://www.reddit.com/user/ednl/)** · Jul 1, 2026, 11:17 UTC

Welcome back for another year in a month.

For the speedfreaks, once you realise the thing you mention about the middle numbers not mattering, I don't think much can be done here other than use a custom low-level parser. That already got me under a microsecond. Next I could take advantage of the fact that in my input, the 3- and 4-digit numbers don't mix so I could do a quick count of that and then use two separate loops, instead of one loop with a branch 2000 times. [End result](https://github.com/ednl/adventofcode/blob/main/2021/01.c) 0.83 µs on an M4 chip.

For [/u/maneatingape](https://www.reddit.com/user/maneatingape/) : this is much faster than the 6 µs [you list](https://github.com/maneatingape/advent-of-code-rust#2021) but the difference is all in the parser, I presume, which you sensibly reuse for all solutions in all years. So writing a custom number parser to go from 6 to 1 µs on one day 1 solution is probably not what you want.

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1ukbkvb/2021_day_1_in_review_sonar_sweep/ouvzhi2/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ouvzhi2)</sub>

> **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jul 1, 2026, 16:06 UTC
>
> >take advantage of the fact that in my input, the 3- and 4-digit numbers don't mix
>
> Segregating 3- and 4-digit numbers is an interesting optimization, but not applicable to all input files. Mine includes:
>
>     1005
>     990
>     1000
>     967
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1ukbkvb/2021_day_1_in_review_sonar_sweep/ouxnqkz/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ouxnqkz)</sub>
>
> > **[u/ednl](https://www.reddit.com/user/ednl/)** · Jul 1, 2026, 16:18 UTC
> >
> > Ah yes, I feared that might be the case, hence "in my input". With one big loop and a decision every time, it was 0.96 µs I think. Maybe there's something else going on in the Rust code, though, because from 6 to 1 is still a big gap. For example, does the filter method create a new array?
> >
> > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1ukbkvb/2021_day_1_in_review_sonar_sweep/ouxqsy2/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ouxqsy2)</sub>
>
> > **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Jul 1, 2026, 16:30 UTC
> >
> > Mine goes even further:
> >
> >     991
> >     1009
> >     1010
> >     1009
> >     988
> >     985
> >     989
> >     990
> >     999
> >     1012
> >
> > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1ukbkvb/2021_day_1_in_review_sonar_sweep/ouxtwqh/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ouxtwqh)</sub>
>
> > **[u/ednl](https://www.reddit.com/user/ednl/)** · Jul 2, 2026, 04:20 UTC
> >
> > That does not seem to work. Maybe it works for one number or maybe there is no magic multiplier. I'll go back to ignoring AI code now, thanks.
> >
> >     >>> (0x1020304 * 0x104100)>>32
> >     4193
> >     >>> (0x4030201 * 0x104100)>>32
> >     16692
> >
> > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1ukbkvb/2021_day_1_in_review_sonar_sweep/ov1zypz/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ov1zypz)</sub>
> >
> > > **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jul 2, 2026, 10:42 UTC
> > >
> > > Indeed - I question how a magic constant with only 3 bits set can move four groups of 4 bits into adjacent lanes. I suspect it is possible with a non-hallucinated constant (https://stackoverflow.com/questions/14547087/extracting-bits-with-a-single-multiplication is a good read)
> > >
> > > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1ukbkvb/2021_day_1_in_review_sonar_sweep/ov3cr6m/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ov3cr6m)</sub>
> > >
> > > > **[u/ednl](https://www.reddit.com/user/ednl/)** · Jul 2, 2026, 12:55 UTC
> > > >
> > > > That's a great link. It's surprising to me that this seems to be an active and even nascent area of research, at least in 2013 according to one comment.
> > > >
> > > > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1ukbkvb/2021_day_1_in_review_sonar_sweep/ov3yx2u/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ov3yx2u)</sub>

> **[deleted]** · Jul 1, 2026, 11:37 UTC
>
> *[removed]*
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1ukbkvb/2021_day_1_in_review_sonar_sweep/ouw2jdv/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ouw2jdv)</sub>
