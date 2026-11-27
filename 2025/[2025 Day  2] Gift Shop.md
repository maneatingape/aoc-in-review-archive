# \[2025 Day 2\] In Review (Gift Shop)

`Other`

We take the elevator down to base lobby level, but on exiting, we are first forced to go through the strategically placed gift shop.  We do wonder about how much traffic a gift shop in a secret base can really get.

I was curious going in to this year about how the ASCII are would be done for a year with only 12 days.  And the format of double lines, combined with a winding descent into a base allows for larger sections representing each day.  It's very easy to not only trace the path, but see and remember what the stops were.

But first we need to get through the gift shop, and so we're pulled aside to help with a problem.  Invalid product IDs have been entered by a young Elf that was playing on the computer and we need to sort them out.  But this is a bit more than just a validator problem, it's an enumeration one.  Because we aren't given lines but ranges to check.  Invalid codes are simply ones made up of only repeats... for part 1, its just the same sequence repeated twice.  For part 2, that's expanded to "at least twice" (this would be the intersection of the ranges with [OEIS A239019](https://oeis.org/A239019)).

The input is one line of comma separated ranges.  The values do go over 32-bits... my largest is just over 33.2 bits.  One interesting thing is that none of the ranges span over an order of magnitude (ie `log(last) - log(first) < 1`'.  This allowed me to get part 2 with code that was buggy and couldn't properly handle a simple test like `11-111`... but will probably work on any actual input.

Since I got burned by being fancy on day one, I just went brute force:

    for (my $i = 1; "$i$i" <= $last; $i++) {
        my $num = "$i$i";
    
        $part1 += $num  if ($first <= $num <= $last);
    
        $num .= "$i"      while ($num < $first);
        $invalid{$num}++  if ($num <= $last);
    }
    
    $part2 += sum keys %invalid  if (%invalid);

This assumes that there's only one possible number for a given repeated sequence that falls in the range for part 2.  A safe bet when the width of the ranges is less than a magnitude.  But to be proper the concatenation/invalid part of the loop should loop as well:

        for ($num .= $i while ($num < $first); $num <= $last; $num .= $i) {
            $invalid{$num}++;
        }

My Smalltalk does that with (Integer extended to do `,` and `length`):

    i := 1.
    [(num := i, i) <= range last] whileTrue: [
        (num between: range first and: range last) ifTrue: [ part1 := part1 + num ].
    
        factor := 10 raisedToInteger: i length.
        [num < range first] whileTrue: [ num := num * factor + i ].
        [num <= range last] whileTrue: [ invalid add: num.  num := num * factor + i ].
    
        i := i + 1.
    ].

Which looking at it now, is like Perl's bistable/flip-flop range operators (`..` and `...`), that are there for sed/ex/awk line-range stuff.

Of course, no "validator" problem would be complete without throwing regex at it in some way, so I did this simple regex brute force approach as well:

    foreach my $num ($first .. $last) {
        if ($num =~ m#^(\d+)\1+$#) {
            $part1 += $num  if (length($1) * 2 == length($num));
            $part2 += $num;
        }
    }

Not practical, but really simple.  How much iteration is there over the ranges here?  Actually, not that much, which is good for doing a dc solution.  Because GNU dc array indices only go to 2<sup>31</sup> \- 1... so to do this one I count on the ranges not overlapping, and handle duplication checking for each range with a fresh array shifted down.  The largest range is only 17.6 bits (so about 200k) which easily fits:

    tr -c '0-9' ' ' <input | dc -e'[q]sQ[dlc+sc]sC?[sess1[dddZAr^*+dle<Qdls!>Cs.1+lLx]dsLx+s.z0<M]dsMxlcp'
    
    tr -c '0-9' ' ' <input | dc -e'[q]sQ[ddls-;h1r-*lc+scdls-1r:h]sC?[sess0Sh1[dddZAr^dsf*+dle<Q[dle<Qdls!>Clf*rd3R+lAx]dsAxs.1+lLx]dsLx+s.z0<M]dsMxlcp'

There are of course better approaches than any of these.  My TODO for this one has notes for working out a closed form solution, or even just simply using the range values to get the starts and ends for sequences that would fit in it with a certain number of repeats (for example, a range with 6 digit numbers can have repeats of 6 singles, 3 doubles, or 2 triples... and we can examine the start and end of the range to figure out what the lowest and highest allowed are for each of those three ranges).

⇧ **9** ⇩ (100% upvoted) · 💬 **10** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1xlqd41/2025_day_2_in_review_gift_shop/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1xlqd41>

---

**💬 Comments** (10 archived) · Sort by: **Top**

---

**[u/ednl](https://www.reddit.com/user/ednl/)** · Nov 2, 2026, 09:48 UTC · edited Nov 2, 2026, 10:24 UTC

For the sake of speed, I think I lost track of finding the best way to count the repeated sequences ("non-primitive words"). What I landed on is that I overcounted and had to deduplicate with a few ad hoc rules, like "sequence length 2 is included in sequence length 4 but not 6, 8 etc because max sequence length is 5". In the end it's a bit of a mess, probably unintelligible including to myself in another year, not enough generality and simplicity, confusing variable names like partcount and partlen all over the place. "But it works" and it's quite fast: 1.21 µs on an M4 chip, 4.14 on a Pi5. https://github.com/ednl/adventofcode/blob/main/2025/02.c

So as a puzzle review: excellent puzzle that's easy to understand and challenges you hard to find the best algorithm, where best can mean clean & simple, or speedy. Preferably both...

<sub>⇧ **4** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xlqd41/2025_day_2_in_review_gift_shop/19s0uia543phc/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19s0uia543phc)</sub>

> **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Nov 2, 2026, 18:30 UTC
>
> Yeah, simple and speedy is where working out a closed form comes in.  The numbers come in simple regular patterns... so the number of n-repeat ones less than a number shouldn't be too hard to calculate, and the numbers are finite.  The largest in mine is 10 digits so you don't need to go deep (even if you want to 11, that's prime, and the only invalid IDs for that length with be the nine repdigit ones).  If you work and refine that down you can get the answer in O(n) where n is the number of ranges.
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xlqd41/2025_day_2_in_review_gift_shop/19s1hrdnnxbk3/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19s1hrdnnxbk3)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Nov 2, 2026, 16:26 UTC

I considered using bitmaps on the base patterns to detect duplicates, but that got too hard when multiple prefix lengths could all generate the same tokens, so instead I realized that the number of duplicates within a single range cannot be very high:

I ended up with simply gathering all invalid numbers found, then used seen.sort\_unstable() followed by seen.dedup() to gather the final aggregates. This is still significantly slower than both [u/ednl](https://www.reddit.com/user/ednl/) and [u/maneatingape](https://www.reddit.com/user/maneatingape/) but at least down in the single microseconds.

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xlqd41/2025_day_2_in_review_gift_shop/19s1c8hoaoxxd/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19s1c8hoaoxxd)</sub>

> **[u/ednl](https://www.reddit.com/user/ednl/)** · Nov 2, 2026, 17:09 UTC
>
> I have now looked at Maneatingape's source. I think that's the better approach: just list the possible sequence combinations upfront and walk through them. It is both clearer and faster.
>
> <sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xlqd41/2025_day_2_in_review_gift_shop/19s1e6d7grkci/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19s1e6d7grkci)</sub>
>
> > **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Nov 2, 2026, 18:11 UTC
> >
> > Thanks! That means that I'm moving in the right direction, my remaining time loss has to be somewhere in the code to generate all candidate repeats:
> >
> > As I parse the range start number I gather all prefix numbers, with prefix\[0\] fixed at 1, the prefix\[1\] = the first digit, prefix\[2\] the two first digits etc.
> >
> > One interesting result was that it was in fact consistently 1 us slower to iterate over the non-duplicated numbers, comparing with the previous and skipping duplicates, vs calling seen.dedup() (which has to pack the values together) followed by a second scan to sum them up!
> >
> > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xlqd41/2025_day_2_in_review_gift_shop/19s1gwsvpa1mq/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19s1gwsvpa1mq)</sub>
> >
> > > **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Nov 6, 2026, 11:46 UTC
> > >
> > > It is possible to use triangular numbers to find the sum of all candidates in a range with a given repeat length (the repetitions are evenly spaced, so you need only compute the first and last repetition in the range rather than visiting every repetition covered by the range), and the inclusion-exclusion principle to account for overlaps (6- and 10-digit ranges are where the overlaps matter; for 6-digit ranges, part two is [3-bytes repeated twice] - [2-bytes repeated three times] + [1-byte repeated 6 times]).
> > >
> > > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xlqd41/2025_day_2_in_review_gift_shop/19s84o7n7xl1c/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19s84o7n7xl1c)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Nov 2, 2026, 08:59 UTC

Seems like I got a bit fancy from the beginning here, using Rust with explicit generation of the possible candidates and two FxHashMaps to remember the seen invalid entries.

            let mut seen1:FxHashMap<u64,u8> = FxHashMap::default();
            let mut seen2:FxHashMap<u64,u8> = FxHashMap::default();
    
            for div in 2..=l.len() {
                let prelen = f.len() / div;
                let pre = &f[0..prelen];
                let mut preu:u64 = if prelen == 0 {1} else {pre.parse::<u64>().unwrap()};
                let mut multiplier = tens[prelen];
                loop {
                    let mut invalid = preu;
                    for _i in 1..div {
                        invalid = invalid*multiplier+preu;
                    }
                    if invalid > lu {break;} // Outside top end of range
                    if fu <= invalid { // Inside range!
                        if div == 2 { // part1
                            seen1.entry(invalid).or_insert(1);
                        }
                        seen2.entry(invalid).or_insert(1);
                    }
                    preu += 1;
                    if preu >= multiplier {
                        multiplier *= 10;
                    }
                }
            }
            for s in seen1.keys() {
                part1 += s;
            }
            for s in seen2.keys() {
                part2 += s;
            }

I see now that I left some obvious optimizations on the table, like using Hash Sets instead of Maps since I only need to check for existence.  

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xlqd41/2025_day_2_in_review_gift_shop/19s0sbed49upu/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19s0sbed49upu)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Nov 2, 2026, 12:33 UTC · edited Nov 2, 2026, 15:18 UTC

My input included the range 85-120, so I did have to worry about ranges that crossed an order of magnitude; but it was easy to split that up front to 85-99 and 100-120 for the rest of the code to do single-magnitude scans. My fast solution in m4 finishes in 100ms without regex, and breaks each range into each viable repetition count from 2 to 10, and then iterates over each possible prefix while memoizing hits. For example, the range 219999-230000 checks rep 2 (the 12 prefixes 219-230), rep 3 (the 3 prefixes 21-23) and rep 6 (just prefix 2), but only counts 222222 once rather than three times. I had to dig out my 64-bit library to determine if a repetition of a given prefix was still in range.

My golfed solution on the other hand iterated over every value in range, applying regex to see if the value is a repetition. Since none of my input ranges vary by more than the seven low-order digits (despite have some ten-digit ranges), I split each range into a padded 10-digit representation then into a 3-byte high and 7-byte low portion, iterating over the low. In just ~~277~~ 249 bytes, but ~~72~~ 45 seconds of runtime due to millions of checks, and using bc for the final 64-bit additions:

    syscmd(bc<<<"translit(_(-include(I)),`-,'define(_,`ifelse($#,1,
    `translit(`,ABC,DEFGHIJ',A-J,format(%10s,$1))',$1$5,@$7,,$1,@,
    `regexp($2$3,^\(.*\)\1$6$,$2$3+0)_(@,$2,incr($3),,$5,$6,$3)',$2,,`
    $1',`_(@_($2)_($3))_($1_(@_($2)_($3),+),')')_,`,))')")

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xlqd41/2025_day_2_in_review_gift_shop/19s11uw1olf43/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19s11uw1olf43)</sub>

> **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Nov 2, 2026, 18:11 UTC
>
> Yeah, my input has many that cross an order of magnitude and include different lengths... the greatest logarithmic difference in mine is `3-20`... for a spread of ~.824 magnitude (although since single digits can be ignored, maybe it should be considered as `10-20` and ~.3, which puts it in 3rd).  Solutions tied to length of the number need to worry about that and split the ranges.  Mine crosses many other powers of 10 too... 4, 5, 6, 7, and 8.
>
> But my initial solution doesn't need to worry about that... it works fine on `85-120`, because the magnitude spread is only ~.15... so it doesn't contain different numbers of repeats for the same sequence like `11-111` (which is just over 1).  Basically, it doesn't matter if the range goes through a power of 10, so long as it's not wide enough.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xlqd41/2025_day_2_in_review_gift_shop/19s1gxdk3rpad/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19s1gxdk3rpad)</sub>

---

**[u/Morphon](https://www.reddit.com/user/Morphon/)** · Nov 3, 2026, 18:06 UTC

I went with a naive solution to part 2 (Odin):

    checkRepeatAny :: proc(num: int) -> int {
      scratch: [64]u8
      scratch2: [128]u8
      strNum := strconv.write_int(scratch[:], i64(num), 10)
      length := len(strNum)
      copy(scratch2[:length], strNum)
      copy(scratch2[length:length*2], strNum)
      duped := string(scratch2[:length*2])
      for i in 1..<length {
        if duped[i:i+length] == strNum { return num }
      }
      return 0
    }

For this one most of the lines are just setting up buffers and writing strings into them. The actual test is the loop toward the end. Basically, the number is turned into a string and then concatenated to itself (so that we get a new string that is exactly the old one twice). Then, the FOR loop walks the string and checks to see if the window starting at the iterator index and the same length as the original is the same as the original string. If so, it is made up of duplicates (no matter if they are 1, 2, 3, 4, or whatever digits).

If it is made up of duplicates the function returns the original number. If not it returns 0. The main loop just adds up whatever this function spits out for every number in the list.

So - naive but readable. It's one of those "obviously correct but boring" solutions. 100ms total execution time, so nowhere near fast enough to be competitive, but it works.

[Odin Source - ColorPaste](https://morpholon.github.io/color-paste/paste-highlight.html#l=odin&c=H4sIAAAAAAAACrVTwW6bQBA9s18x5QQJoTaKogjVlSL1kktV9YqQtVkGZ5VlFi1DGsvyv1e74NhJXKk99MQyvPfmzZull-pJbhA6qUkI3fXWMcTKOizbjuO3FTu8KwzsNG3OVJWl51gI9Yjq6Sf2KBnKEnpnVUJjV4ImTuHqq3_CTkSDcpLVYwnVzXU93opoYPd97KBcwSyW_3Kaca2JkxlclXUG-ubaC6YZLBepiAzShh89zSAlk0gqIt3CdK4W5QT5XNSwWh2qh1pZww4c8ugIaOxgL6L5bSH2b6a5o-0_DjQVihKqZXH7H2ZUtt8eaEU1j1ln8AfA9H2GXRSnwGbssZltadp8EL0o6lRErXWgQRMs8_zL7GknIp91EKh0qS9nF8eoP-T7LmJ_DV-DTb1gI1lmgM55R3bIHcpmjcTa4brVBpO4kdsi5xeOM1CWGF84l8ZYJdm6afme_WkFpE2w2HacY-80saEkVnY0DZBl8NJwUCvj0DUV0WwweG2wRQcNGmRMvLVUiMhowuEY2JAPvdGczPEFVAZxFntsLx0vlR2JM_DnIpw9eZHBQky5Okkb9NlOyt7zg3UNujNdAjaD-Cr2VlvtBs5gfXqreumG6VbNItXCLzAy8i-gywD1ppSkRjeSg7HQJ89XXiP4OxkMLldw8qskr8T0gCvO4e5o-xYabocI23pd1g_pGJZwBff0LI1u4P7b4Dd17J6eYxTnGcXM2IvfKJi39gcFAAA)

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xlqd41/2025_day_2_in_review_gift_shop/19s38xq48e2f9/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19s38xq48e2f9)</sub>
