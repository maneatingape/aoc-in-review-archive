# \[2021 Day 8\] In Review (Seven Segment Search)

`Other`

Having made it safely to the cave, the whale smashes into the entrance sealing us in.  Fortunately, there's another exit much lower down.  But first we need to do some repairs to our four-digit seven-segment displays.

And so we've got a logic puzzle to solve.  The input is a list of each display, where the mapping between the segments has been scrambled.  Each line is two parts, the first is the sets of lights for all ten digit patterns (given in random order, so we don't know which is which).  The second part is the four digits of the display we want to read.

Part 1 is apparently there to give people a foothold, if this seems overwhelming.  It points out that four of the digits have a unique number of lit segments.  IE, only 1s have two segments, so you know them immediately.  So it asks us to count the number of those in the output values.  I did it with negative logic... because those only have 5 or 6 segments lit (which is a simpler thing to write):

    print "Part 1: ", (scalar grep { length() < 5 or length() > 6 } @input), "\n";

Then I decided that since this involves sets, I'd do Smalltalk for part 2.  Because I could use the Set arithmetic... its not practical, but this is simple, and it will be very expressive.  First up, get the 4 we know as explained in part 1:

    one   := (sigLens at: 2) anyOne.
    seven := (sigLens at: 3) anyOne.
    four  := (sigLens at: 4) anyOne.
    eight := (sigLens at: 7) anyOne.

#anyOne here is just grabbing the only one.  Next up is is we get a list of counts for each segment in the first part of the line.  Because, three of those only occur in a unique number of digits.  IE, segment `e` is only lit for four of them (0, 2, 6, and 8).  So we can just solve the mappings for those immediately:

    mapping at: $e put: (lightCounts at: 4).
    mapping at: $b put: (lightCounts at: 6).
    mapping at: $f put: (lightCounts at: 9).

Next up, we use what we have, with set arithmetic, to just build the other 4:

    mapping at: $a put: (seven - one).
    mapping at: $c put: (one - (mapping at: $f)).
    mapping at: $d put: (four - one - (mapping at: $b)).
    mapping at: $g put: (eight - four - (mapping at: $a) - (mapping at: $e)).

Then I do this cute little thing to reverse and flatten to get the map to apply:

    mapping := (mapping collect: #anyOne) reverseMap collect: #anyOne.

My part 2 for Perl is really more of an exploration in how to get this to work for dc.  Part 1 is easy for dc once we translate the letters into digits (it has the `Z` command which gives number of digits in base-10):

    tr 'a-g|' '1-7 ' <input | dc -f- -e'[1+]s+zE/_4*[rZ1-2/2!=+z1<M]dsMxp'

Note that it's not distinguishing the parts of the line, it's subtracting the  false positives.

For part 2, I wanted a simple perfect hash.  Something built from invariants in the sample that I could build a table or function from.  And given what I had, I ended up on the fact that, although the number of times each segment is lit in the digits isn't unique, the sum of those counts for a digit is unique.  So all that's needed is build a table of the segment counts in the first part (ignoring the spaces entirely), and then in the second part, add up the counts for the segments you see in a digit, and look up the hash.  For example, a 1 is built of `c` and `f`... `c` occurs in 8 digits (non-unique) and `f` occurs in 9 (unique, as seen above).  The sum of those is 17... which is unique.   And so I wrote my Perl part 2 just having it build that table and using that hash.

For dc, I encoded that as the number `761542058487159917` (in base-64 that's:  `42 17 34 39 30 37 41 25 49 45`, which are the count sums).  But hadn't gone beyond that for dc.  Today I finished the dc, and played with shrinking that... and tried a number of hashes including mixing in the lengths, but in the end, the shortest I have so far is just the counts mod 21 (18 also works, but 21 has 0 at 0 making for a shorter table).  I also have a solution mod 14 (which can be done as the digit `E`), but I lose the 2 strokes because I need to divide the counts with `2/`.  Here's the version that works with v1.5.2 (it's one character longer, because it needs to keep rotating the accumulator under the next line):

    perl -pe 'y#a-g#1-7#;s#\|##' <input | dc -f- -e'667986606087 9[r21~3Rd3R:t1-d0!>L]dsLx*[dSc_FRS-S-S-S-A[r[A~d;c1+r:cd0<L]dsLx+1-d0<I]dsIx4[0L-[A~;c3R+rd0<L]dsLx+21%;t3RA*+r1-d0<I]dsIx++z1<M]dsMxp'

So, a fun little logic problem.  I got to play around with making a hash function.  Since my goal was golfing strokes, I couldn't really get complex with it.  I suppose the next step would be to see if I can just find a function that takes the count sums to the digit values that's shorter than the table code.  There is a good amount of room for that.

⇧ **4** ⇩ (84% upvoted) · 💬 **3** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1uqlv9v/2021_day_8_in_review_seven_segment_search/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1uqlv9v>

---

**💬 Comments** (4 archived; Reddit counted 3) · Sort by: **Top**

---

**[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Jul 8, 2026, 08:24 UTC

I loved this one; for me it hit just the right amount of pencil & paper working up front and ended in a satisfying bit of code.

I also went with the arithmetic approach, albeit slightly less efficiently:

        // B, E & F already known from unique counts
        
        int A = D_7 & ~D_1;
        int C = D_1 & ~F;
        int D = D_4 & ~B & ~C & ~F;
        int G = D_8 & ~A & ~B & ~C & ~D & ~E & ~F;
        
        mapping[(A | B | C | E | F | G)] = 0;
        mapping[(C | F)] = 1;
        mapping[(A | C | D | E | G)] = 2;
        mapping[(A | C | D | F | G)] = 3;
        mapping[(B | C | D | F)] = 4;
        mapping[(A | B | D | F | G)] = 5;
        mapping[(A | B | D | E | F | G)] = 6;
        mapping[(A | C | F)] = 7;
        mapping[(A | B | C | D | E | F | G)] = 8;
        mapping[(A | B | C | D | F | G)] = 9;

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1uqlv9v/2021_day_8_in_review_seven_segment_search/ow90vfl/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ow90vfl)</sub>

> **[u/ednl](https://www.reddit.com/user/ednl/)** · Jul 8, 2026, 11:12 UTC
>
> When I did this originally, I had just finished building a 7-segment display encoder from discrete logic gates, learning about Karnaugh diagrams etc. So yeah, I did the same as you: that encoder in reverse.
>
> For a faster solution, I now implemented the unique segment occurrence sum as explained in this post and in Maneatingape's repo, but a bit more low-level than in Rust: no filtering or splitting, just byte-by-byte. Interesting timings: Pi5 16.6 µs, M1 14.0 µs, M4 6.2 µs where the M4 shines for some reason. Ape lists 14 µs for his M2, so yeah, going low-level paid off. Fun thing in C where you can specify the index of entries out of order:
>
>     // Index is unique sum per digit of segment occurrences across all 10 digits
>     static const char digit[] = {
>         [42] = 0,
>         [17] = 1,
>         [34] = 2,
>         [39] = 3,
>         [30] = 4,
>         [37] = 5,
>         [41] = 6,
>         [25] = 7,
>         [49] = 8,
>         [45] = 9,
>     };
>
> <sub>⇧ **4** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1uqlv9v/2021_day_8_in_review_seven_segment_search/ow9mg4l/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ow9mg4l)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jul 8, 2026, 10:56 UTC

My m4 golf solutions provided me a nice adventure. In fact, I got my part 1 star with golf before actually working out the logic needed for part 2 longhand, by just mapping every word into +1 or nothingness based on length, with | becoming -4 to balance out the matches on the left side of each line. 125 bytes:

    eval(define(d,$0efine($@))translit(include(I),b-g|d(aa,+1)d(aaa,+1)d(aaaa,
    +1)d(aaaaa)d(aaaaaa)d(aaaaaaa,+1)d(x,-4),aaaaaax))

For part 2, I didn't golf until this month. But I found the same property as you mentioned: the characters in a 0 on the right comprise 42 of those on the left; 1 on the right matches 17 on the left, and so forth. But in POSIX, it was easier to express as a negative match: the string on the left has 59 characters thanks to the 10 spaces; make it an even 60 by adding a character and there are no collisions and no one-digit hashes. I also decided that the best approach was to build up a single string during parsing that could then solve parts 1 and 2 at once: part 1 by removing all but 1478 from the string, and part 2 by passing the string through eval. Except that eval wants to treat leading 0 as octal, so I forced a leading 2 (not 1, because that would mess up part 1) with a counterbalance of -20000. So in 274 bytes:

    define(_,`ifelse($#,1,len($1),$1,~,`eval(index(18432621302319351115,$2)/2$3)',
    $#,5,`-20000+2_($1,,$2)_($1,,$3)_($1,,$4)_($1,,$5)+',$1,.,`_(_(+$2,-+023569))
    _(~,,$2)',$2,,`_(~,_(_(+$1,-$3)))',$1,,`_($2,_($3,
    . ,(,)))_(,',`translit($@)')')_(.,_(,_(include(I),.|_(.,),(,.))))

For GNU m4, regex let me get it even denser, and here I was back to positive logic. I came up with a version that fit in 3 lines, but had more bytes; my favorite, and also my densest, still requires 4 lines, but abuses the fact that turning spaces into ^ gives me character negation in regex to switch from negative matches back to positive matches and only 192 bytes:

    translit(_._(,define(_,`ifelse($2,,`len(_(.$1,[^1478]))eval(
    0$1)',$1,,`00-2_($3,.[^^]*,`eval(index(42173439303741254945,
    len(_($2,[\&])))/2)')+200_(,',patsubst($@))')include(I)),. |
    ,(^,)),)

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1uqlv9v/2021_day_8_in_review_seven_segment_search/ow9k23p/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ow9k23p)</sub>

---

**[u/ednl](https://www.reddit.com/user/ednl/)** · Jul 10, 2026, 17:28 UTC

Seven segment displays featured on Hackaday yesterday: https://hackaday.com/2026/07/09/a-brief-history-of-the-crazy-old-7-segment-display/

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1uqlv9v/2021_day_8_in_review_seven_segment_search/owqkn3a/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_owqkn3a)</sub>
