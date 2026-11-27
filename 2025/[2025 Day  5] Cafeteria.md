# \[2025 Day 5\] In Review (Cafeteria)

`Other`

Having broke through the wall, we do find a cafeteria, with the staff in disarray because of a new inventory management system.  In order to give them time to decorate, we step in to sort things out.

The input for this one comes in two sections.  The first is a list of ranges of fresh ingredient IDs (unordered and some overlap).  My input has 182 of these.  The second it a list of 1000 available ingredient IDs.  All these numbers are eye watering huge... 38 to 49 bits.

For part 1, we just want to count the number of available ingredients that fall into the fresh ranges.  Since there are so few ranges, I just brute force checked them the ranges:

    $/ = '';
    my ($first, $second) = map {[split /\n/]} <>;
    my @ranges = map {[split /-/]} @$first;

    say "Part 1: ", scalar grep {my $id = $_; any {$_->[0] <= $id <= $_ ->[1]} @ranges} @$second;

There are ways to search better... sorting would allow at least for binary search.  But the number of ranges is small, and the number of tests isn't huge either.

For part 2 we ignore the second section and just want the total number of fresh IDs.  For my initial Perl solution I chose to merge them, and wrote a very C-like bit of code handling the various cases (sometimes I default back to that).  Afterwards I simplified it down to:

    my @merged = shift @ranges;
    foreach my $range (@ranges) {
        my @next;
        foreach my $other (@merged) {
            if (&intersects( $range, $other )) {
                $range = &union( $range, $other );
            } else {
                push( @next, $other );
            }
        }

        @merged = (@next, $range);
    }

For Smalltalk, I have notes saying I tried something different and creative... but I don't remember what it was, only that I abandoned it (and have no code from it).  I eventually just coded the above, because Smalltalk has set operation stuff... but not for Intervals, so I extended them for it:

    Interval extend [
        " Get intersection of self and another Interval "
        & other [ ^(self first max: other first) to: (self last min: other last) ]

        " Get union of self and another Interval (ASSUMES: intersecting)"
        + other [ ^(self first min: other first) to: (self last max: other last) ]
    ]

But there wasn't a lot of ranges to begin with, and this only gets them down to 92.  And those include adjacent ranges (with nothing in between) that could have been merged.  This happened because I just took the ranges as given (the simple parse), with both ends closed, and didn't special case for this.  By making the Intervals half-open (ie reading them in with end+1, and adjusting the checks and measures) those do get merged.  Reducing things to 80.  So really, that was more of an exercise in playing with set operations... the classic sort and scan approach is probably what I should have done first (but did after):

    my @ranges = sort {$a->[0] <=> $b->[0]} map {[split /-/]} @$first;

    my $part2 = 0;
    my $curr = -1;
    foreach my $next (@ranges) {
        next if ($curr > $next->[1]);
        $part2 += $next->[1] - (($next->[0] <= $curr) ? $curr : $next->[0] - 1);
        $curr = $next->[1];
    }

But when it came to the dc version, that initial low level set merging was the thing to do.  Because sorting complex objects is also going to be a mess.

    echo -n "Part 1: "
    tr '-' ' ' <input | dc -e'0?[3Rd3Rr:r1+d3Rr:r1+?z1<L]dsLx[lc1+scq]sC?[sfd[1-d;rlf-r1-d;rlf-3R*0!<Cd0<I]dsIxs.?z1<M]dsMxlcp'

    echo -n "Part 2: "
    tr '-' ' ' <input | dc -e'1?[3Rd3Rr:ed3Rr:s1+?z1<L]dsLx[r]sr[d_1r:s_2r:eq]sC[dle1+r:srq]sS[dls1-r:erq]sE[dlcls-ldle-+0=Cs.rd_3Rlals-lble-+0=Cs.rlals=Slble=E]sT[d3Rd3R<r]sM1-dsn[d1-[d;sdsc3Rd;sdsa3RlMxs.ssd;edsb3Rd;edsd3RlMxrs.dsels!>T1-d0<J]dsJx+1-d1<I]dsIx0*ln[d;srd;e3R-1+3R+r1-d0<L]dsLx+p'

These solutions aren't going to work with v1.5.2, because they're making use of `?` to process the sections without sentinels (or assumptions on size) to mark things.  And one of the benefits of there being so few ranges that O(n<sup>2</sup> ) looping to merge them is still plenty fast.  And if I was to do the sort, it would be a simple bubble/stack shuffle sort that would also be O(n<sup>2</sup> ).

So we've got another approachable problem.  This sort of problem has been seen before.  But the size of the numbers does make naive brute force a bit much (but a 64TiB bitmap isn't completely outside the range of someone to do... and you can massively parallelize things).

⇧ **9** ⇩ (100% upvoted) · 💬 **13** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1xobwto/2025_day_5_in_review_cafeteria/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1xobwto>

---

**💬 Comments** (13 archived) · Sort by: **Top**

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Nov 5, 2026, 07:24 UTC

I really enjoyed this one, mostly because it was relatively easy, and because I believed that I did \_everything\_ right on my first go. :-)

Start by defining half-open Range and Ingredient types, read them in with a custom parser that skipped from the first to second part when it saw a new line starting with '\\n'.

        let bytes = inp.as_bytes();
        loop {
            let by = bytes[i];
            i += 1;
            if by == b'\n' {
                if b == 0 { break; }
                range.push(Range{fra:a, til:b+1});
                b = 0;
            }
            else if by == b'-' {
                a = b;
                b = 0;
            }
            else {
                b = b*10 + (by - b'0') as u64;
            }
        }
        while i < bytes.len() {
            let by = bytes[i];
            i += 1;
            if by == b'\n' {
                ingredients.push(b);
                b = 0;
            }
            else {
                b = b*10 + (by - b'0') as u64;
            }
        }

(As usual I had started by verifying that the final byte was a newline, adding it if missing, since this makes parsing a tiny bit easier.)

Next I sorted both Range and Ingredient vectors, then I solved part2 first, while packing down (merging in place) the ranges. Note the added zero length final guard range, this allows ingredients past the last real range without special casing.

Finally there a single classic O(N) merge scan checking all the part1 ingredients.

        // The last line always ends with a newline, so we don't need to check for b > 0 here.
        range.sort_unstable(); // Sort by fra,til
        ingredients.sort_unstable();

        //println!("Collected {} ranges and {} ingredients", range.len(), ingredients.len());
        // parsing done, now pack the ranges
        range.push(Range{fra:u64::MAX, til:u64::MAX}); // Zero len final guard
        let mut r = range[0];
        let mut out = 0;
        for i in 1..range.len() {
            if r.til < range[i].fra {
                range[out] = r;
                part2 += r.til-r.fra;
                out += 1;
                r = range[i];
            }
            else if r.til < range[i].til {
                r.til = range[i].til;
            }
        }
        range[out] = r;
    //    part2 += r.til-r.fra; // zero length guard can be skipped.
        out += 1;
        range.truncate(out);
        //println!("Compacted into {} ranges", range.len());
    
    
        let mut r = 0;
        for ing in ingredients {
            while ing >= range[r].til {
                r += 1;
            }
            if ing >= range[r].fra {
                part1 += 1;
            }
        }
        (part1, part2)

14 us on my faster PCs, this is better than the 20 posted by [u/maneatingape](https://www.reddit.com/user/maneatingape/) but probably a bit slower than what [u/ednl](https://www.reddit.com/user/ednl/) gets. I suspect the differences will be more due to CPUs and measurement harness than any actual algorithmic modifications!

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xobwto/2025_day_5_in_review_cafeteria/19s60rmtpe1ur/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19s60rmtpe1ur)</sub>

> **[u/ednl](https://www.reddit.com/user/ednl/)** · Nov 5, 2026, 09:33 UTC
>
> You are probably faster (you definitely are at 14 vs 18 µs, but depending on architecture). I have a slightly different algorithm: I don't sort the ingredient IDs, instead I look up each one with a binary search in the sorted & merged ranges. That could well be slower. I hadn't tried sorting both and stepping through like you do. I picked my way just as a judgement call because of what Musifter said in the review: both lists are limited and qsort from the C standard lib isn't always very fast. Maybe I'll try the other way later today.
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xobwto/2025_day_5_in_review_cafeteria/19s66j0geudid/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19s66j0geudid)</sub>
>
> > **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Nov 5, 2026, 15:06 UTC
> >
> > I suspect that you'll be pleasantly surprised by how much faster the pre-sorting is.
> >
> > I'm tempted though to try my own radix sort but it is possible that Rust sort\_unstable() is already doing that. The big benefit is of course that you remove a \_lot\_ of badly predictable branches.
> >
> > ...
> >
> > No it is not: All standard Rust sorts are in-place comparison-based:
> >
> > Seems like voracious\_radix\_sort might be the fastest generally available, maybe I'll try to write my own!
> >
> > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xobwto/2025_day_5_in_review_cafeteria/19s6ld8unb8bo/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19s6ld8unb8bo)</sub>

> **[u/ednl](https://www.reddit.com/user/ednl/)** · Nov 5, 2026, 14:29 UTC
>
> Ok, I tested it. Using the C stdlib qsort function to sort 1000 u64 numbers is slower than binary search on all 3 computers I tested:
>
>         bsearch  qsort
>     M4     17.6   25.0
>     M1     32.1   45.5
>     Pi5    49.4  101.7
>
> * https://github.com/ednl/adventofcode/blob/main/2025/05.c
> * https://github.com/ednl/adventofcode/blob/main/2025/05alt.c
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xobwto/2025_day_5_in_review_cafeteria/19s6jpuy74dsy/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19s6jpuy74dsy)</sub>
>
> > **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Nov 5, 2026, 15:17 UTC · edited Nov 5, 2026, 15:34 UTC
> >
> > That's interesting:
> >
> > We all got about 200 ranges which we then compacted down to about 100, right?
> >
> > We also got (about or exactly?) 1000 ingredients.
> >
> > If the sort\_unstable() uses quicksort in the core, then it needs approx N compares per pivot pass and 10 passes, for the sort plus 2-3 compares per ingredient during the merge, so about 12.5K total.
> >
> > Binary search should need \~7 comparisons to pick the correct range for each ingredients, so that is in fact almost 50% less, but the branches are probably less predictable. It does support your measurement results though.
> >
> > If we had approx the same number of (final) ranges and ingredients, then each binary search would require 3 more levels while the merge would be the same.
> >
> > I'll try binary\_search!
> >
> > EDIT:
> >
> > I did so, and on my machine it is just a smidgen slower, 14.3 instead of 14.0 us.
> >
> > I can get rid of the test for idx == 0 by another zero-length guard (0-0) at the start of the range vector, I suspect that this would make them even closer.
> >
> >         //ingredients.sort_unstable();
> >         for ing in ingredients {
> >             match range.binary_search_by_key(&ing, |r| r.fra) {
> >                 Ok(_) => part1 += 1,
> >                 Err(idx) => if idx > 0 && ing < range[idx - 1].til {
> >                     part1 += 1;
> >                 },
> >             }
> >         }
> >
> > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xobwto/2025_day_5_in_review_cafeteria/19s6lugf1ng0x/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19s6lugf1ng0x)</sub>
> >
> > > **[u/ednl](https://www.reddit.com/user/ednl/)** · Nov 5, 2026, 15:24 UTC · edited Nov 5, 2026, 15:28 UTC
> > >
> > > My input file has 182 ranges, merges down to 78, and 1000 IDs. I used the C stdlib bsearch function:
> > >
> > >     // Bsearch helper
> > >     // return -1 if key below range, +1 if key above range, 0 if key in range
> > >     static int inrange(const void *key, const void *range)
> > >     {
> > >         const int64_t *k = key;
> > >         const Range *r = range;
> > >         if (*k <  r->a) return -1;
> > >         if (*k >= r->b) return  1;
> > >         return 0;
> > >     }
> > >     int fresh = 0;
> > >     for (int i = 0; i < m; ++i)
> > >         fresh += bsearch(&ids[i], ranges, n, sizeof *ranges, inrange) != NULL;
> > >
> > > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xobwto/2025_day_5_in_review_cafeteria/19s6m6hryzdnk/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19s6m6hryzdnk)</sub>
> > >
> > > > **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Nov 5, 2026, 16:01 UTC
> > > >
> > > > When I replaced binary\_search\_by\_key with binary\_search\_by(|range|), using a lambda for the comparison, it actually ran the same 0.3 us smidgen faster, so now I'm at 13.740 us:
> > > >
> > > >         for ing in ingredients {
> > > >             let res = range.binary_search_by(|range| {
> > > >                 if ing < range.fra { std::cmp::Ordering::Greater }
> > > >                 else if ing >= range.til { std::cmp::Ordering::Less }
> > > >                 else { std::cmp::Ordering::Equal }
> > > >             });
> > > >             match res {
> > > >                 Ok(_) => part1 += 1,
> > > >                 Err(_) => {},
> > > >             }
> > > >         }
> > > >
> > > > My old assembler brain finds the sorting approach more logical, and almost certainly more amendable to vectorization/simd tricks!
> > > >
> > > > Radix sort next?  
> > > >
> > > > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xobwto/2025_day_5_in_review_cafeteria/19s6nsml5eoro/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19s6nsml5eoro)</sub>

---

**[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Nov 5, 2026, 10:01 UTC

I went with one of my favourite algorithms, Sweep and Prune (also called Sort and Sweep). It'll almost certainly be slower than the range merging approach because it's sorting a bigger list, but I love how neat the list processing ends up:

    for (const auto& item : inventory)
    {
        switch (item.second)
        {
        case PointType::OpenRange:
            if (numOpenRanges++ == 0)
            {
                freshStart = item.first;
            }
            break;
    
        case PointType::Item:
            if (numOpenRanges > 0)
            {
                part1Answer++;
            }
            break;
    
        case PointType::CloseRange:
            if (--numOpenRanges == 0)
            {
                part2Answer += item.first - freshStart + 1;
            }
            break;
        }
    }

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xobwto/2025_day_5_in_review_cafeteria/19s67r9ton3l1/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19s67r9ton3l1)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Nov 5, 2026, 15:09 UTC

My initial solution was just brute force O(n\^2) list maintenance; each new range was compared against my existing stack of known ranges in unsorted order but with overlapping ranges merged, then lookups required O(n) effort per lookup to traverse the list.  But since that took 7s runtime at the time (now down to 3.4s with subsequent speedups that I have added to my 64-bit math library so that the 64-bit math is not so expensive), I tackled a project I had long been meaning to do: write an AVL tree implementation in m4 that can handle 64-bit ranges (ie. each node in the self-balancing tree maintains both a start and a length, and list insertions can coalesce multiple existing ranges if the overlaps warrant it). That gave me O(n log n) tree creation, and O(log n) lookups, for a speedup to 160ms. I also tried a min-heap version (all ranges thrown on the heap by their start point, then pop the heap into an array while coalescing overlapping ranges and using binary lookup in the array), which also has O(n log n) range compaction and O(log n) lookup, but took slightly longer at 180ms because it resulted in more 64-bit operations overall than the AVL tree.

All of you writing in languages where sort is a builtin to your language don't realize how easy you have it when trying to port a solution to a language where you have to write your own self-balancing tree structure ;)

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xobwto/2025_day_5_in_review_cafeteria/19s6li4mx2km8/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19s6li4mx2km8)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Nov 5, 2026, 16:54 UTC

OK, things are actually getting even more interesting:

[u/ednl](https://www.reddit.com/user/ednl/) sent me his input file so I could compare:

With my own I got 13.7 vs 14.0 us, slightly favoring the Rust binary\_search\_by() lambda/closure which is the closest possible approximation to his C code.

Passing in his input it ran in 13.56 and 14.04 us on the same versions, so making the binary search preference more than twice as big, but still nothing like the 50% slowdowns he got from using qsort. I think this proves that the default sort\_unstable() is a \_lot\_ better than the default qsort! (It is claimed to be up to 45% faster than stock/stable sort(). )

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xobwto/2025_day_5_in_review_cafeteria/19s6q73r361uq/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19s6q73r361uq)</sub>

> **[u/ednl](https://www.reddit.com/user/ednl/)** · Nov 5, 2026, 17:02 UTC
>
> Thanks for testing! `man qsort` on my system does say it's unstable: order of equal elements isn't deterministic.
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xobwto/2025_day_5_in_review_cafeteria/19s6qjgt3mrxd/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19s6qjgt3mrxd)</sub>

> **[u/ednl](https://www.reddit.com/user/ednl/)** · Nov 5, 2026, 18:47 UTC
>
> On the M1, your input gives me 33.9 vs. 45.5 µs, so a little closer together but more or less the same as mine. So yeah, it's probably a difference in the sort functions from the different stdlibs. Note that Maneatingape did both: sort the IDs but then binsearching in reverse, from the ranges look for matching IDs.
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xobwto/2025_day_5_in_review_cafeteria/19s6v77dvemsg/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19s6v77dvemsg)</sub>
>
> > **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Nov 5, 2026, 20:22 UTC
> >
> > This means that Ape & I did more or less the same thing, except that by sorting the ranges all my memory accesses during the merge are linear: On average about 10 ingredients are found inside each range, in my code that happens with just two compares: One against each end of the current range, then the range stepping happens when an ingredient is >= the current range end.
> >
> > As noted, [u/ednl](https://www.reddit.com/user/ednl/) 's bin search is only \_very\_ marginally, but still consistently faster.
> >
> > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xobwto/2025_day_5_in_review_cafeteria/19s6zg39awkis/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19s6zg39awkis)</sub>
