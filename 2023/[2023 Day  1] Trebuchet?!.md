# \[2023 Day 1\] In Review (Trebuchet?!)

`Other`

For 2023, we're back to fixing snow production, but on a global scale so the weather machine from 2015 won't do.  And so we need to travel to the sky islands.  The map this time is a stack of sky islands, which we will work our way up from the bottom and then come back down.  Making this another year where the numbers are out of order.  And it all starts with us being launched to the sky by trebuchet.  Which naturally needs us to do calibration for.

The input for this one is not just numbers this time... it includes lowercase letters which sometimes spell out the digits one through nine.  Zero is not involved in any way, which is convenient for some solutions.  I will note that vowels do not occur outside of the digit words (where they're required)... and quick test reveals that Chrome does not detect this as any language.  So there is some protection against the autotranslate + copy-and-paste issue.  Which is an untended gotcha that really don't want people to run into on the first day.

In general, 2023 stepped up difficulty and complexity a bit... and that's particularly noticeable on the early days.  Which makes me wonder how much of that was the influence of AI... a little complexity and gotchas to mess a bit with the LLMs so that just maybe, they fail the first try and give the competition programmers a chance (because, they're really fast, especially when allowed to bring their toolkit).

The problem this time is simple... we want the two digit number made of the first and last digit on each line.  For part 2, that includes interpreting the words as well.  And the gotcha for part 1 is tested for in the word "treb7uchet"... it's a small wrinkle I special cased when the test failed and I saw it:

    say "Part 1: ", sum map {(m/^\D*(\d)\D*$/) ? "$1$1" : (m/^\D*(\d).*(\d)\D*$/ and "$1$2")} <>;

For part 2, the gotcha is "twone", "eightwo" and "oneight".  Which are present the given test input, but they aren't actually tested.  I didn't really notice  this issue until after, because I just took my regex to:

    m#(one|two|three|four|five|six|seven|eight|nine|\d)#;
    $part2 += 10 * $table{$1};

    m#.*(one|two|three|four|five|six|seven|eight|nine|\d)#;
    $part2 += $table{$1};

With table being a hash of of the words and the digits to their value:

    my %table = ('one' => 1, 'two' => 2, 'three' => 3, 'four' => 4, 'five' => 5,
                 'six' => 6, 'seven' => 7, 'eight' => 8, 'nine' => 9,
                 map {$_ => $_} (1 .. 9));

This avoids special casing, and this is because I was thinking of how I was going to do dc for part 2.

    perl -pe's#(.)#ord($1)." "#eg' <input | dc -e'[+d]sF[s.z3<Lq]sN0?[0d[3R48-d9<Nrd0=F3Rs.z3<L]dsLxrA*++?z1<M]dsMxp'

    perl -pe's#(.)#ord($1)." "#eg' <input | dc -e'1dd:t18996:t2dd:t32285:t3dd:t24203441:t4dd:t1299471:t5dd:t694023:t6dd:t43444:t7dd:t39325060:t8dd:t49523414:t9dd:t683663:t[dsf]sF[lf0=Fdsl]sN[39-]sS0?[0ddslsf[r48-d9<Sr36*+36 5^%5[d3Rd3R36r^%;td0!=Ns.r1-d0<I]dsIxs.z2<L]dsLxs.llA*lf++?z1<M]dsMxp'

dc doesn't have any string processing, and so these are taking the input as lines of ASCII values.  And so it does use `?` to process the input (this would be the point where I fully adopted that and trusted it... although it's back to non-functional, so these are dc v1.4.1 solutions).

Half of that part 2 is building the table:

    1d d:t 18996:t              # 14 23 24          eno
    2d d:t 32285:t              # 24 32 29          owt
    3d d:t 24203441:t           # 14 14 27 17 29    eerht
    4d d:t 1299471:t            # 27 30 24 15       ruof
    5d d:t 694023:t             # 14 31 18 15       evif
    6d d:t 43444:t              # 33 18 28          xis
    7d d:t 39325060:t           # 23 14 31 14 28    neves
    8d d:t 49523414:t           # 29 17 16 18 14    thgie
    9d d:t 683663:t             # 14 23 18 23       enin

This maps both the digits and the strings (as essentially base-36 numbers) to the value.  The ASCII values are converted to values on the range of 1-35 (0 not being a value in the problem is good here).  Note that the strings are backwards because the lines are loaded on a stack and so we parse the lines backwards.

The trick to matching strings here is keeping a window of a five digit base-36 number (`36*+36 5^` shifts, adds in the new, and the chops off the oldest with a mod of 5<sup>36</sup> ).  Then there's a loop that takes progressively shorter mods of the window to compared them against the table until it gets a match.  When a match is found, the `N` macro is called, which always sets `l` to the value, but only sets `f` once.

I also did a Smalltalk version, and chose to run with someone's comment about doing string substitutions on the words... I saw "o1e" as a substitute for "one" and immediately knew what was up, and ran to do it.  The overlapping means you can't just replace all the words willy-nilly, but if you replace them in a way such that the later substitutions still can match, you're fine.  And "o1e" is doing that... it's leaving the "o" at the front for a "twone" and the "e" at the back for an "oneight".  Had 7 been spelt "sevon", then you'd need "on1e".  Or, alternately, you could change the order of the substitutions so that the "sevon" is done first and "one" doesn't have to worry about it.  In any case, it was easy to hand solve for a table of substitutions to start, but then I followed up with code that generates that table (and so is flexible for other languages).  It was a fun little exercise that got some extra mileage from the problem.

And so we get a heavier start than we've seen before... numbers and strings together.  This helps get us ready for the fact that more of the early problems are going to be heavier than in the past.  I seem to recall a bunch of "good dog/scary dog" memes being posted about the shift back and forth between days.

⇧ **7** ⇩ (100% upvoted) · 💬 **13** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1w42vzc/2023_day_1_in_review_trebuchet/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1w42vzc>

---

**💬 Comments** (13 archived) · Sort by: **Top**

---

**[u/ednl](https://www.reddit.com/user/ednl/)** · Sep 1, 2026, 08:24 UTC

This was hard if you didn't read carefully or made early assumptions that you shouldn't. I don't remember if I got it right in one go but this was my fourth year so I was somewhat trained to avoid those pitfalls, I think. In any case, I had some time to come up with a fast solution. It is not fully optimised yet because to avoid alignment warnings I build forward and backward looking window values simply char-by-char:

    // forward
    unsigned win = 0;
    for (int i = 0 ; i < 3 ; ++i)
        win = win << 5 | (unsigned)(*start++ - 'a');
    // [...]
    // backward
    unsigned win = 0;
    for (int i = 0 ; i < 3 ; ++i)
        win = win >> 5 | ((unsigned)(*start-- - 'a') << 20);

The `- 'a'` part is to fit 5 chars in a 4-byte value (alternatively, `& 31`). Unrolling and a single subtraction would probably be a microsecond faster. Still, it runs in [13 µs on an M4 or 45 µs on a RPi5](https://github.com/ednl/adventofcode/blob/main/2023/01.c) compared to [37 µs on an M2](https://github.com/maneatingape/advent-of-code-rust/blob/main/src/year2023/day01.rs) for [/u/Maneatingape](https://www.reddit.com/user/Maneatingape/)

<sub>⇧ **4** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1w42vzc/2023_day_1_in_review_trebuchet/p752cl7/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p752cl7)</sub>

> **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Sep 1, 2026, 10:23 UTC
>
> Nice approach!
>
> I wonder if there's any benefit to be had in pushing the bits towards the top end of the value so that the shifts naturally drop the characters leaving the window. You could avoid the & MASK25 on the lookfwd, similar to your lookback, and also do the same shifting in the switch rather than &s with constants. Might be of benefit on some instruction sets if shift by a constant is a single instruction and you don't have to faff with the mask constants.
>
> <sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1w42vzc/2023_day_1_in_review_trebuchet/p75gb4n/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p75gb4n)</sub>

> **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Sep 1, 2026, 10:35 UTC
>
> You have, as often happens, a slightly better algorithm than me, my Rust code runs in 59.2 us. I kept worrying about how to make it faster by only scanning from the ends until the first/last digit was found, but ended up simply scanning once in the forward direction. I use a \[u16;256\] lookup table which has the top bit set if that byte can be the start of a text number, then the bottom nine bits are set if the corresponding byte value can be the third letter in a number.
>
> It is only 'five' and 'seven' who shares 'v', all the rest are unique.
>
>             let f = third[b as usize];
>             if f < (1<<15) {continue;}
>             i -= 1;
>             let mut t = third[input[i+2] as usize] & 511;
>             while t != 0 {
>                 let j = t.trailing_zeros() as usize;
>                 if input[i..i+digits[j].len()] == *digits[j].as_bytes() { // memcmp()
>                     let digit = (j+1) as u32;
>                     if first2 == 0 {
>                         first2 = digit * 10;
>                     }
>                     pair2 = first2 + digit;
>                     i += skip[j];
>                     break;
>                 }
>                 t ^= 1 << j;
>             }
>             i += 1;
>
>   
> Oh, in order to make this safe I pad the input data with 5 extra space chars.
>
> <sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1w42vzc/2023_day_1_in_review_trebuchet/p75hxt2/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p75hxt2)</sub>

> **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Sep 1, 2026, 09:19 UTC
>
> Yeah, I suspect that I initially handled `treb7uchet` as 7, because I was doing things fast... and when the test case failed, I quickly figured it out and hacked in a fix.  
>
> And so even though I didn't notice the gotcha for part 2 (or was even thinking of that), I still got it right because in changing things for part 2, I changed the approach... if I need to handle singletons and was using two regex in part 1 for that, then I might as well just go to having one for first and one for last (with copy-pasta) instead.
>
> Similarly, the core of doing that in my Smalltalk solution was extending the string class with:
>
>     firstLastNumber [
>         | digits |
>         digits := self select: #isDigit.
>         ^(digits notEmpty)
>             ifTrue:  [10 * digits first digitValue + digits last digitValue]
>             ifFalse: [0].
>     ]
>
> This initially didn't have the check for empty and that special case, I just added that in this review to make it work with the test case for part 2, testing for part 1... which has a line without digits, something that doesn't happen in the input.
>
> The thing to note here is that #select: all digits, then #first and #last... so if there's only one, it works.  It's another approach that just naturally handles this.
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1w42vzc/2023_day_1_in_review_trebuchet/p758huj/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p758huj)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Sep 1, 2026, 17:25 UTC

I felt bad about being so much slower than you fast guys, so I turned back to day01 and wrote a nice version that scans from both ends: It uses the same 256-entry table to check for possible first or last chars before testing the third from the front or back before doing a memcmp() against the numbers text.

Current runtime is 23.6 us on my so slightly better than the [u/maneatingape](https://www.reddit.com/user/maneatingape/) reference. :-)

I'm guessing that I gain a bit of time by not starting with a split into lines, just a single pass forward until a digit is found, then skip to the newline before scanning backwards for the last digit, but since I do need to locate the line ends before I can go back, I'm only saving the time that's already taken by the scan to the first digit.

AoC code  [https://github.com/TerjeWiigMathisen/aoc/blob/master/2023/day01/src/main.rs](https://github.com/TerjeWiigMathisen/aoc/blob/master/2023/day01/src/main.rs)

<sub>⇧ **4** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1w42vzc/2023_day_1_in_review_trebuchet/p77tka7/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p77tka7)</sub>

> **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Sep 1, 2026, 19:00 UTC
>
> Have any of you considered using a table of number names where each entry is padded with zeroes to 8 bytes, along with a mask/length field? This is to replace a compiled-in call to memcmp(a, b, len).
>
>    if (\*(u8 \*) cptr & mask\_table\[i\] = table\_value\[i\])
>
> This could compile directly into        
>    mov rax,\[rsi\]  
>    and rax,mask\_table\[rbx\*8\]  
>    cmp rax,num\_table\[rbx\*8\]
>
> This would even work on big-endian machines by setting up the mask\_table correctly.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1w42vzc/2023_day_1_in_review_trebuchet/p78g5mo/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p78g5mo)</sub>
>
> > **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Sep 1, 2026, 19:59 UTC
> >
> > Seems similar in principle to [u/ednl](https://www.reddit.com/user/ednl/)'s approach above, but using an unaligned load rather than shifting in the bytes, and working at a wider type size. Such a small table size that you'd want the compiler to unroll it and fully expand out the constants - I suspect grouping by common mask sizes in sequential switch statements might still be the best structure.
> >
> > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1w42vzc/2023_day_1_in_review_trebuchet/p78tgsa/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p78tgsa)</sub>
> >
> > > **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Sep 1, 2026, 20:49 UTC
> > >
> > > The proper way (in C) would use a memcpy(&candidate, input+i, sizeof(target)), this actually compiles into the exact same unaligned load on any architecture which supports it.
> > >
> > > I suspect a slightly more complicated as\_ptr() could achieve the same on Rust, or more generically a library that allows you to load 8 bytes in little endian order into a u8 variable.
> > >
> > > Your idea to unroll by size makes perfect sense, that way you would shift the loaded data up, first by 24 bits to test the 5-letter constants (three, seven, eight), then another shift by 8 to check against (four, five, nine) and then finally (one, two, six). I'm guessing this would still be slower than my approach of using a byte lookup table to reduce the possible candidates to just one or two.
> > >
> > > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1w42vzc/2023_day_1_in_review_trebuchet/p794b0u/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p794b0u)</sub>
> > >
> > > > **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Sep 1, 2026, 21:03 UTC
> > > >
> > > > I can't claim credit for that, that was all [u/ednl](https://www.reddit.com/user/ednl/)'s idea :)
> > > >
> > > > <sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1w42vzc/2023_day_1_in_review_trebuchet/p797j3d/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p797j3d)</sub>

---

**[u/TheZigerionScammer](https://www.reddit.com/user/TheZigerionScammer/)** · Sep 1, 2026, 12:43 UTC

This one was funny because a lot of people had issues with it because they tried to get creative in part 2, either because they tried to substitute numbers for words or they got caught up in programming their regex incorrectly and running afoul of the pitfalls you described in your post. My solution basically just scanned from the front until it found a number or a word spelling the number and then scanned from the back until it found the same, basically just doing what the program described and wasn't even aware those pitfalls existed.

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1w42vzc/2023_day_1_in_review_trebuchet/p762o43/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p762o43)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Sep 1, 2026, 13:11 UTC

I got my part 2 star using regex, after quickly figured out that `s/one/o1e/` and so forth would let me do a global search and replace of all words to digits regardless of the order in which overlaps occur, followed by one final regex to elide all remaining letters and pick out the first and last character of the line (30ms).  But that's only portable to GNU m4, so I later improved my solution to avoid regex completely with a rolling window of 5 bytes over the input (currently 70ms, but I can probably improve that).  I also had fun golfing the rolling window, at which point the O(n\^2) parse effects of repeatedly rescanning the entire in-memory copy of the input for every iteration of the recursion on the single macro definition explodes the runtime into 68 seconds, but only 457 bytes (6 bytes longer for BSD m4, where the translit range of 1-9 has to be spelled out in 9 bytes):

    define(_,`ifelse($1,=,`eval($2)',$1,/,`substr$2',$1$2,$3>,,$1$2,>,`+_(/,(
    .$3$3,len($3),2))',$1,>,,$1$3,<,,$1$3ne,<o$4,1$2,$1$3wo,<t$4,2$2,$1$3hr$5$6,
    <t$4ee,3$2,$1$3ou$5,<f$4r,4$2,$1$3iv$5,<f$4e,5$2,$1$3ix,<s$4,6$2,$1$3ev$5$6,
    <s$4en,7$2,$1$3ig$5$6,<e$4ht,8$2,$1$3in$5,<n$4e,9$2,$1translit($3,1-9),<,
    $3$2,$1,<,$2,$1,.,`) _(=,',`_(>,$1,$6)_($2,$3,$4,$5,_(/,(.$8,1,1)),_(<,$6,
    $1),_(<,$7,$1,$2$3,$4,$5),_(/,(.$8,2)))_(>,$1,$7)')')_(=,_(,,,,,,,include(I).))

Half of that file is the mapping of nine words to numbers, but with unusual arrangements (straddling literals vs. window variables across opposing sides of a comparison, as in `$1$3wo,<t$4,`for the sake of avoiding an accidental concatenation of 3 or more letters from the input file getting interpreted as m4's builtin len or dnl macro.

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1w42vzc/2023_day_1_in_review_trebuchet/p76811o/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p76811o)</sub>

> **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Sep 2, 2026, 02:12 UTC
>
> I got my golf down to a much tighter 352 bytes and 10 seconds runtime by exploiting the observation that vowels only appear in number words, and as long as your check includes a vowel, then you get exactly one match for either the first,second,third or first,second,fourth on the following table (in m4, I had to spell it $1$2.$3 to avoid colliding with dnl, giving me an index() with stride 5; but if dnl were not an issue I could elide the inner dot for a stride 4).
>
>     define(_,`ifelse($#,1,`eval($1)',$1$2,$3>,,$1,.,`)
>     _(',$1$2,>,+substr(.$3$3,len($3),2),$1,>,,$1$3,<,,$1,:,`_(<,,_(index($2
>     .on.e.tw.o.th.e.fo.r.fi.e.si.x.se.v.ei.g.ni.n.,.$2.)/5))',$1translit($3,1-9),
>     <,$3$2,$1,<,$2,`_(>,$1,$5)_($2,$3,$4,substr($7,$8,1),_(<,$5,$1),_(<,_(:,
>     $1$2.$3)_(:,$1$2.$4)$6,$1),$7,_($8+1))_(>,$1,$6)')')_(_(,,,,,,include(I).,0))
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1w42vzc/2023_day_1_in_review_trebuchet/p7asrxv/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p7asrxv)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Sep 1, 2026, 21:05 UTC

It LOOKS like a four-character window is sufficient. On my input, I see that stripping all vowels is a no-no, with strings like `lfsnfs7eightvdnghthree` (spurious "ght" is not eight) or `9beightbsbphgrnq1ninesixsvthrx` ("thr" is not three), but I get zero hits for the following:

    $ grep 'thre[^e]' day01.input
    $ grep 'thr[^e]e' day01.input
    $ grep 'seve[^n]' day01.input
    $ grep 'sev[^e]n' day01.input
    $ grep 'eigh[^t]' day01.input
    $ grep 'eig[^h]t' day01.input

which I take to mean that carrying just a four-character window will still get the right answer for Eric's input files despite NOT being safe to arbitrary test cases. I welcome any counterexamples from your input file, before my golfed solution is shortened accordingly.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1w42vzc/2023_day_1_in_review_trebuchet/p797u8d/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p797u8d)</sub>
