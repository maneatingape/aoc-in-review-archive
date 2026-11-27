# \[2024 Day 19\] In Review (Linen Layout)

`Other`

Today we're back on Gear Island and we get a chance to check out the hot springs (onsen) this time.  Where we find a problem quite like the one we had with the hot springs (helices).  Which is that we're going to be doing some pattern matching to create designs out of the stripe on the towels.

The input consists of two sections.  The first is a one line list of of the towel stripe patterns we have to work with (comma delimited, with spaces to ignore).  My input has 477 of those, and they're strings of the letters `wubrg` (the Magic the Gathering letter codes for colours: white, blue, black, red, green).  The second section is 400 lines of patterns to try and create with those.

Part 1 just wants to know if a pattern is possible.  A perfect job for a dynamically created regex for a very quick answer:

    $/ = '';
    my @section = map {[split /\n/]} <>;

    my $patt = '^(' . join( '|', split(/, /, $section[0][0]) ) . ')*$';
    say "Part 1: ", scalar grep { m#$patt# } $section[1]->@*;

This was my second fastest part 1 of this year, only beaten by day 3 (Mull It Over) which also fell very quickly to regex ripping into the input.

Part 2 wants to know the number of ways we can make those designs.  Having filtered out a few dozen 0s for part 1 is a start.  And since this was so much like the previous hot springs, I did a recursive/memoization for my first solution.  Which was a good simpler than the 2023 day 12 problem... I don't often expect a part 2 for a day 19 to be as simple and quick as this one turned out to be.   The 2023 hot springs was a big recursive function with lots of special cases to carefully handle that I spent a lot of time carefully working on.  This one was just this at the core:

    my $ret = 0;
    foreach my $patt (@patt) {
        my $new_str = $str;
        $ret += &recurse_count( $new_str ) if ($new_str =~ s#^$patt##);
    }

Slap a memo on it, run it and wait, because this is going to take a bit (but still just seconds).

In order to play with it a bit more, I decided to reverse the dynamic programming approach... instead of top-down memoization, do it as a bottom-up tabulation.  And when I did that... it's so much faster.  That looks like:

    my @table = (1, (0) x length($str));        # Start with 1 match of empty
    my @poss  = grep {$str =~ m#$_#} @patt;     # Only use patterns in str (saves a bit)

    for (my $i = 1; $i <= length($str); $i++) {
        foreach my $patt (@poss) {
            # If we've just seen a pattern, add table value from start of match to current
            my $plen = length($patt);
            if ($i >= $plen and ($patt eq substr( $str, $i - $plen, $plen ))) {
                $table[$i] += $table[$i - $plen];
            }
        }
    }

    return ($table[ length($str) ]);

Note the prepass of the patterns to get just the ones that regex can see in the target (they might not be used, but the ones that don't appear certainly can't).

And you can see why this can be so fast right away, we're just iterating over the length of the string in one pass.  And so what we're doing is actually not like Hot Springs 2023, but more like Adaptor Array from 2020 or Dirac Dice from 2021... it's basically a recurrence relation where you sum all the points which correspond to the starts of the patterns that have just completed.  Which is how tabulation normally goes, and here it turns out to be great.  I might have gone this way first, if it wasn't for the connection to the old Hot Springs that lead me (slightly) astray.

So this was a nice little dynamic programming exercise.  It originally ran on a Thursday going into the final weekend, so it serves to be a bit of lighter problem so people can catch up and get ready for the big final weekend.

⇧ **5** ⇩ (86% upvoted) · 💬 **12** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1x9oumy/2024_day_19_in_review_linen_layout/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1x9oumy>

---

**💬 Comments** (12 archived) · Sort by: **Top**

---

**[u/Boojum](https://www.reddit.com/user/Boojum/)** · Oct 19, 2026, 07:09 UTC

I did something almost exactly the same as you for both parts, just in Python.  A nice little dynamic regex builder for part 1, and then a memoized recursive function that just sums over recursive calls for matching prefixes.  Though if your code is anything like mine, you probably have a base case check right before that core that returns 1 if `$str` is empty.  I'm surprised that it took seconds though - for basically the same algorithm, I get about 100 ms on my machine with Python 3.14, and about 55 ms with PyPy 3.11.

The bottom-up tabulation is interesting, though.  I might have to try that idea.

And yes, agreed on this being surprisingly quick and straightforward; checking, it looks like I was all done for the day in about 12 minutes.  At this point on the schedule, that definitely seemed like a breather day.  But then, coming down to the end when the puzzles are generally hardest and we've already been through several weeks of puzzles is, I think, when the breathers are needed most.  ("I'm tired, boss.")

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1x9oumy/2024_day_19_in_review_linen_layout/phnf86p/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_phnf86p)</sub>

> **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Oct 19, 2026, 07:41 UTC
>
> Actually, I didn't use a base case check. I initialized the memo with it instead:
>
>     state %memo = ('' => 1);
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1x9oumy/2024_day_19_in_review_linen_layout/phnj1jq/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_phnj1jq)</sub>
>
> > **[u/Boojum](https://www.reddit.com/user/Boojum/)** · Oct 19, 2026, 08:05 UTC
> >
> > Clever!
> >
> > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1x9oumy/2024_day_19_in_review_linen_layout/phnltlv/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_phnltlv)</sub>
>
> > **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Oct 19, 2026, 12:57 UTC
> >
> > My Perl did the exact same thing, it was the way I reset the memo between target patterns. :-)
> >
> > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1x9oumy/2024_day_19_in_review_linen_layout/phoquxd/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_phoquxd)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Oct 19, 2026, 08:09 UTC · edited Oct 19, 2026, 08:44 UTC

This day was one of my shortest (line count) solutions, even without Perl regex. Both parts solved at once:

    my ($patterns, $targets) = split("\n\n",$input);
    foreach split(", ",$patterns) {
      $maxpatlen = length($_) if (length($_) > $maxpatlen;
      $pattern{$_}++;
    }
    foreach split("\n",$targets) {
      my $w = ways($_);
      $part1 += $w > 0;
      $part2 += $w;
    }

The ways() function was a classic recursive memoizing search, trying all prefixes of the target pattern up to the max pattern length and check if they exist in the %patterns hash. I saved all partial (from the tail end) solutions, so that next time they turned up, just return that count.

This ran in a few tens of ms, so for once I actually copied it verbatim into Rust, fixed/removed the $ variable prefixes and replaced the first split() with split\_once() to get the two chunks.  
I did not bother with any of the faster HashMap/HashSet alternatives, just ran the code to check the speed: This was an algorithm where the Perl overhead is quite low, my Rust was less than an order of magnitude faster, still needing a few ms, so last night I started thinking about ways to make it significantly faster:

(a) Compress the data: 6 colors plus an end marker (0) fits easily in 3 bits, my patterns are max 8 colors wide so 24 bits, combining them with a mask of the relevant width for prefix compares against the up to 60-wide target stripes (Stored in 3 times u64)

(b) Sort the patterns, generate a full index into where in the list each 1,2 & 3-wide combination starts, then during matching just scan from the first index hit until the next entry is too large. This still needs a tail end memoizer however, and that might require even more speedups to match Ape or [u/ednl](https://www.reddit.com/user/ednl/) !

(c) Do the search from the tail end, this way the memo hash becomes a simple table of the ways possible from there on. I think this might be the critical insight...

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1x9oumy/2024_day_19_in_review_linen_layout/phnm9xa/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_phnm9xa)</sub>

> **[u/ednl](https://www.reddit.com/user/ednl/)** · Oct 19, 2026, 08:19 UTC
>
> I haven't done this one (yet) so you definitely beat me :)
>
> Btw, my screen name is ednl (as in: E.D. from NL), not edln, but of course I'm reading all posts so I saw it anyway.
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1x9oumy/2024_day_19_in_review_linen_layout/phnnex2/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_phnnex2)</sub>
>
> > **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Oct 19, 2026, 08:46 UTC
> >
> > Oops! (fixed it now) I had been trying to remember you as "Ed from the Netherlands", are you saying that's actually correct? :-)
> >
> > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1x9oumy/2024_day_19_in_review_linen_layout/phnqj4o/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_phnqj4o)</sub>
> >
> > > **[u/ednl](https://www.reddit.com/user/ednl/)** · Oct 19, 2026, 08:48 UTC
> > >
> > > Yes! Originally the idea was my initials but my first name is similar enough to Ed that people actually call me that, so that works too.
> > >
> > > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1x9oumy/2024_day_19_in_review_linen_layout/phnqrsy/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_phnqrsy)</sub>

> **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Oct 19, 2026, 18:41 UTC
>
> My Smalltalk also solution does both at the same time (as I've stated before, I tend to avoid regex with my Smalltalk solution for some variety):
>
>
>     sections := stdin contents tokenize: '\n\n'.
>     matcher  := TowelPatternMatcher new: (sections first substrings: ', ').
>
>     counts   := (sections second substrings) collect: [:patt | matcher countPatterns: patt].
>
>     ('Part 1: %1' % {counts count: #strictlyPositive}) displayNl.
>     ('Part 2: %1' % {counts sum}) displayNl.
>
> I do have memoization and tabulation versions, and this mainline part is exactly the same for both... the specifics are isolated into the TowelPatternMatcher class.
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1x9oumy/2024_day_19_in_review_linen_layout/phqy6lw/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_phqy6lw)</sub>
>
> > **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Oct 20, 2026, 07:08 UTC
> >
> > Replacing recursion with a simple loop that filled in a tails\[\] table indexed by the number of remaining stripes was 10-20% faster, at the end the final entry is the result.
> >
> > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1x9oumy/2024_day_19_in_review_linen_layout/phuk8tx/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_phuk8tx)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Oct 19, 2026, 10:51 UTC · edited Oct 19, 2026, 12:34 UTC

I initially solved part 1 with regex (a GNU m4 extension). In fact, that golfs to 141 bytes, in part thanks to the input providing ", " that I could translit into "\\|" (one-to-one translit is so much easier than byte injection in m4). But the regex runtime is nearly 10 seconds thanks to the number of alternations the libc engine is considering on each line, coupled with m4's O(n<sup>2</sup>) overhead on shift($@) parsing:

    eval(define(_,`ifelse($2,,`shift(shift(',$1,,`_(^\($2\)*$_$@)))',
    `+1+regexp($2,$1)_($1,_$@)))')')_(translit((include(I)),( ,
    ),`,|\,,')))))

But my full solution for part 2 avoids regex. In fact, I did two variants, one with recursion and memoization of lookups of substring (1.1s) and one with dynamic programming buildup based on prefix matching carrying sums forward to offsets (900ms).

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1x9oumy/2024_day_19_in_review_linen_layout/pho61pj/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pho61pj)</sub>

---

**[comment not archived]**

*This comment is missing from the archive; its replies are shown below.*

> **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Oct 19, 2026, 13:19 UTC
>
> I'm not bothering with a hash for the color->index lookup, a simple 'b'..'w' lookup table is less than 32 bytes. It might however be worth it to check if a fast SIMD approach is possible:
>
> b and r share the lower 4 bits, so do g and w, while u are separate, so by adding the 16 bit to the lower 4 and then do a permute-style 16-way lookup, we can get all color codes translated at once in 3-4 clock cycles.
>
> I had miscounted, there are only 5 colors instead of 6,this makes compressing even more tempting:
>
> Reserving 0 for no color lets 6\^3=216 fit easily in a byte, we just need to either store three preshifted versions of each pattern, or do some on-the-fly shifting...
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1x9oumy/2024_day_19_in_review_linen_layout/phov6gd/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_phov6gd)</sub>
