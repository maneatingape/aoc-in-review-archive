# \[2018 Day 2\] In Review (Inventory Management System)

`Other`

Our first stop in time is [1518](https://en.wikipedia.org/wiki/1518).  Among the many interesting things happening (like a plague of dancing mania in France), the rise of chimneys has resulted in the Elves working on a new suit for Santa to help him squeeze through them.  And we're going to spend the next four days helping.  Step one is finding the boxes with the fabric in the warehouse.

And so we get our introductory string problem.  We get a list of box IDs which consist of 26 lowercase characters (but, although the printing press is in full swing, it will still be decades before printers talk about the minuscules being kept in the "lower type case").  First step is to get a checksum by finding the number of IDs with exactly 2 and exactly 3 of some letter and multiplying them together.  It does not surprise me to see a Smalltalk solution here... throw the letters in a Bag to get counts, then throw the counts in a Set to unique them... then collect that Set in another Bag (to get unique counts across all IDs).  And so:

    mult := stdin lines contents inject: Bag new into: [:acc :line |
                acc addAll: (Bag from: line) contents values asSet; yourself.
            ].
    
    ('Part 1: %1' % {(mult occurrencesOf: 2) * (mult occurrencesOf: 3)}) displayNl.

The `mult` Bag at the end contains 250 ones (no surprise... every ID has at least one singleton)... and a bunch of twos and threes (which are the ones we want... in my input, 249 of the IDs have a letter that occurs twice).  No ID in mine has a larger count of any letter.

I did do a Smalltalk version of part 2 as well.  Here, we have a fairly common problem of approximate string comparison... in this case it's that you really want dictionary lookup allowing one error (Hamming distance 1).  There are algorithms and stuff out there to do that.  But for Smalltalk, I knew that the GNU String class had a `#similarityTo:` method, and I wanted to try that out.  It has a C-coded primitive for it, so it's quick.  And looking at the code, I see it's a tabulated dynamic programming approach that measures the cost to transform one string to another... your standard spellcheck stuff (the C function is called `strnspell`).  It's overkill... and I used it to brute force checking all the pairs until I got -7 (differences are negative, 0 is equal... -7 is also the max of any pair in the input, as insertions and deletions are weighted lighter but do not exist).  It was interesting looking at the code and seeing what that method does... but it's not really the tool for the job.

Not that I've done a proper algorithm for this yet at all.  My Perl solution is also brute force, but not by pairs... I just used hash table abuse.  For each ID, I insert 26 elements (replacing each letter with a `-` in turn), until I get a hash collision.  Then I output that key without the `-`.  And with 250 IDs by 26 character... it returns immediately.

So this is certainly an interesting problem.  But it is day 2, and it's designed to be brute forced and still be quick.  But this is something that I should add to the TODO list to do a better approach.

⇧ **2** ⇩ (75% upvoted) · 💬 **10** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1sacgxr/2018_day_2_in_review_inventory_management_system/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1sacgxr>

---

**💬 Comments** (10 archived) · Sort by: **Top**

---

**[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Apr 2, 2026, 10:22 UTC

I had an idea while looking over my old solution just now. It should be possible to do a 'branchless' solution for part one:

Have an array of charCounts (count indexed by character) and an array of countOccurrences (number of occurrences of that character count indexed by count). Each step is then:

    countOccurrences[charCounts[c]]--;
    charCounts[c]++;
    countOccurrences[charCounts[c]]++;

The two and three counts should then be in countOccurrences\[2\] and countOccurrences\[3\].

You've still got the loops through the characters of the line and the loops through the lines, but it seems quite neat.

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1sacgxr/2018_day_2_in_review_inventory_management_system/oduw41i/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oduw41i)</sub>

> **[u/ednl](https://www.reddit.com/user/ednl/)** · Apr 3, 2026, 01:48 UTC
>
> Neat idea. I think the trouble is you need to reset the countOccurrences array for each ID. For my input, no letter is ever repeated more than 3 times but to keep it general you'd have to set the array length the same as the ID length, 26 for my input (+1 because the count can be 26). Plus you still need two separate counters to count the IDs where countOccurrence[2] or [3] are set, e.g. like so:
>
>     int sum2 = 0, sum3 = 0;
>     for (int i = 0; i < idcount; i++) {
>         charCounts[26] = {0};
>         countOccurrences[MAXCOUNT] = {0};  // define as 4, or 27, or use a variable?
>         // [...]
>         if (countOccurrence[2]) sum2++;  // sometimes this is faster
>         sum3 += countOccurrence[3] != 0;  // but maybe this if vectoring kicks in
>     }
>     printf("Part 1: %d\n", sum2 * sum3);
>
> <sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1sacgxr/2018_day_2_in_review_inventory_management_system/odzu3th/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_odzu3th)</sub>
>
> > **[u/ednl](https://www.reddit.com/user/ednl/)** · Apr 3, 2026, 01:59 UTC
> >
> > But also, for me the overall time is dominated by part 2. This code below for part 1 takes about 4 or 5 µs on my M4 but part 1+2 is 55-60 µs because you have to compare every ID pair. You might get lucky and discover the "differ by 1" pair early on. For me it was at indexes 62 and 168 of 250, not bad.
> >
> >     int sum2 = 0, sum3 = 0;
> >     for (int i = 0; i < IDS; ++i) {
> >         unsigned char count[ALF] = {0};  // histogram with 26 bins, one for each letter
> >         for (int j = 0; j < LEN; ++j)
> >             count[id[i][j] - 'a']++;
> >         bool has2 = false, has3 = false;
> >         for (int j = 0; j < ALF; ++j) {
> >             has2 = has2 || count[j] == 2;
> >             has3 = has3 || count[j] == 3;
> >         }
> >         sum2 += has2;
> >         sum3 += has3;
> >     }
> >     printf("%u\n", sum2 * sum3);  // 5750
> >
> > <sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1sacgxr/2018_day_2_in_review_inventory_management_system/odzw2n1/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_odzw2n1)</sub>
>
> > **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Apr 3, 2026, 07:14 UTC
> >
> > You're totally right, it's just something I thought was neat rather than something that's likely to set any speed records.
> >
> >
> > Fwiw you don't need to fully reset the array every line: it's only 2 and 3 that need to be correct, the other indices can all be garbage.
> >
> >
> > Thank you for giving it a go though, I'm glad someone else found it interesting :)
> >
> > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1sacgxr/2018_day_2_in_review_inventory_management_system/oe13sim/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oe13sim)</sub>
> >
> > > **[u/ednl](https://www.reddit.com/user/ednl/)** · Apr 3, 2026, 08:23 UTC
> > >
> > > Ah of course yes, just like index zero is garbage from the start. So you could declare it static to save init time and just like everyone only reset two vars, like I do with two bools. Well, maybe it could be better!
> > >
> > > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1sacgxr/2018_day_2_in_review_inventory_management_system/oe1bjtl/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oe1bjtl)</sub>
> > >
> > > > **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Apr 3, 2026, 17:15 UTC
> > > >
> > > > It occurred to me that if you knew up front that if you knew you were only going to have a small number of things to count and a small number of counts for each item then you can keep the countOccurrences entirely within a register:
> > > >
> > > >         array<int32_t, 26> charCounts = {};
> > > >         uint64_t countOccurrences = 255;
> > > >         for (char c : line)
> > > >         {
> > > >             c -= 'a';
> > > >             countOccurrences -= 1ll << (charCounts[c] * 8);
> > > >             charCounts[c]++;
> > > >             countOccurrences += 1ll << (charCounts[c] * 8);
> > > >         }
> > > >         twoCounts += ((countOccurrences >> 16) & 0xff) > 0;
> > > >         threeCounts += ((countOccurrences >> 24) & 0xff) > 0;
> > > >
> > > > The 255 starting value is just to stop negative (or wrapped negatives) from stomping over the encoded counts.
> > > >
> > > > Totally unnecessary for this puzzle, but might be a useful tool to have in the arsenal at some point!
> > > >
> > > > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1sacgxr/2018_day_2_in_review_inventory_management_system/oe3tqq1/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oe3tqq1)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Apr 2, 2026, 10:21 UTC

This one was fun (but slow) to do part 2 by pure regex. My original GNU m4 solution, if the input is in file IN, boils down to just:

    define(`list', translit(include(IN), `
    ', `;'))
    regexp(`;'defn(`list'), `;\([^;]*\)[^;]\([^;]*\);.*\1[^;]\2',
 `define(`part2', `\1\2')')

But it took more than 7 minutes of runtime with the CPU at near 100% usage, because that regex with its backreferences takes exponential runtime to resolve.

I later rewrote to something more like you (create 26 hash entries per line with one character changed to \_, until hitting a duplicate hash) that finishes in milliseconds.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1sacgxr/2018_day_2_in_review_inventory_management_system/oduvyad/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oduvyad)</sub>

> **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Apr 2, 2026, 13:56 UTC
>
> Huh. In testing, I found that making the regex one byte longer made it complete in 4 seconds instead of 7 minutes.  Moral of the story - giving the regex better anchor points to search for matters.  Where the original had `\);.*\1[^;]\2` with no further constraints on ";" in the back-references (ie. the engine has to search lots more possibilities for a match to \\1, even though it can tell up front that \\2 ends just before ";"), my rewrite uses `\).*;\1[^;]\2;` so that \\1 is only looked for after ";", and the fact that \\2 ends at ";" is not learned until the back-reference matches.
>
>     regexp(;translit(include(IN),.
>     ,.;),;\([^;]*\)[^;]\([^;]*\).*;\1[^;]\2;,\1\2)
>
> <sub>⇧ **4** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1sacgxr/2018_day_2_in_review_inventory_management_system/odvumi1/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_odvumi1)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Apr 3, 2026, 13:32 UTC

I checked my Part1 code in Godbolt, and was really surprised that a simple loop over 32 entries was \_completely\_ unrolled!

     let mut inc2 = 0;
     let mut inc3 = 0;
     for i in 0..32 {
      if cnt[i] == 2 {inc2 = 1}
      else if cnt[i] == 3 {inc3 = 1}
     }
     cnt2 += inc2;
     cnt3 += inc3;

This turned into 32 copies of the same code, basically

    .LBB0_126:
      cmp     r8d, 3
      jne     .LBB0_128
      mov     r10d, 1
    .LBB0_128:
      movzx   r8d, byte ptr [rsp + 43]
      cmp     r8d, 2
      je      .LBB0_166
    .LBB0_129:
      cmp     r8d, 3
      jne     .LBB0_131
      mov     r10d, 1

etc.

I.e if equal to 2 then no need to check 3 and the same in the opposite direction.

Moving to a 32-byte array did lead to the use of a pair of 16-byte SSE stores to initialize it to all zeroes, but not any use of SSE/AVX for finding 2/3 entries, so I can switch to a 26-wide accumulate and ignore the unused elements.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1sacgxr/2018_day_2_in_review_inventory_management_system/oe2i58k/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oe2i58k)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Apr 3, 2026, 08:12 UTC

I seem to have written a Rust version of most puzzles that year, my code looks a lot like Fortran. :-)

Part2 is just a brute force all against all, with a linear scan of each pair of bytes. I have not checked Godbolt, it is possible that a 27-byte string compare could be auto-vectorized, but probably not.

The obvious speedup would be an AVX 32-byte compare, followed by extracting the leading bit from each position into a 32-bit register and then a bitcount instruction to check for exactly one difference.

The position of that single 1 bit could be used to copy the tail part one position up in order to generate the answer.

Anyway, the array-based current code runs in 25.7 us.

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1sacgxr/2018_day_2_in_review_inventory_management_system/oe1ac21/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oe1ac21)</sub>
