# \[2020 Day 6\] In Review (Custom Customs)

`Other`

On approaching the regional airport for our connection we find that we need to deal with customs declarations.  And our helpful nature results in us agreeing to do it for everyone on the plane.  Which holds over 1700 people.

And so we get a set problem.  For part one, we want the size of the set of unique yes answers for each group.  And for part two, we want set of answers that everyone in a group answered yes to.

For Perl I was feeling cute that day and wanted to use the `=()=` pseudo-operator so I did the somewhat sloppy:

    while (<>) {
        my $size = scalar split /\n/;

        foreach my $q ('a' .. 'z') {
            my $count =()= m#$q#g;

            $part1++ if ($count);
            $part2++ if ($count == $size);
        }
    }

Instead of doing counts in a hash, which would be like (quickly writing one):

    while (<>) {
        chomp;

        my %quest;
        $quest{$_}++ foreach (split //);

        my $size = ($quest{"\n"} // 0) + 1;
        delete $quest{"\n"};

        $part1 += %quest;
        $part2 += grep {$quest{$_} == $size} keys %quest;
    }

Of course, both of these require going into paragraph mode first with `$/ = '';`.

My initial Smalltalk solution went similar to that (just throw the entire group in a Bag).  But that doesn't use Set arithmetic, so I did one that does:

    ((stdin contents tokenize: '\n\n') collect: #lines) do: [ :group |
        | answers |
        answers := group collect: #asSet.

        part1 := part1 + (answers fold: [:a :b | a + b]) size.
        part2 := part2 + (answers fold: [:a :b | a & b]) size.
    ].

And that nicely shows the relationship between the parts.  Part 1 is the union of all the answers in a group, and part 2 is the intersection of them.  

I didn't do a version in C, but if I did, it would essentially be along these lines.  But it would involve bit flags for each letter (to do the sets), and use `|` for part 1 and `&` for part 2.  Of course, it still needs to get the `size`, which is our old friend bitcount/popcount.

⇧ **4** ⇩ (100% upvoted) · 💬 **25** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1tyafwf/2020_day_6_in_review_custom_customs/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1tyafwf>

---

**💬 Comments** (29 archived; Reddit counted 25) · Sort by: **Top**

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jun 6, 2026, 10:26 UTC

Here's my C89 solution for the day. Yep, just 161 bytes without the optional newlines. Oh, and ignore the compiler warnings about undefined behavior, and assumes you are on x86_64 or similar platform to exploit that undefined behavior correctly. And too bad that C23 decided that in the name of "safety" this program should no longer compile.

    r,p,P,c,s,S,i;C(x){for(i=0;x;i++)x&=x-1;i;}main(){while(read(0,&c,1))
    c-10?r|=1<<(c-97):r?p|=r,P|=~r,r=0:(s+=C(p),S+=C(~P),p=P=0);
    printf("%d %d",s+C(p),S+C(~P));}

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tyafwf/2020_day_6_in_review_custom_customs/oq2fswt/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oq2fswt)</sub>

> **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jun 6, 2026, 23:15 UTC
>
> I suppose I could shave one more byte if you think "456-123" is an acceptable answer instead of "456 123", by using subtraction to build up S for part 2. Return statements are overrated when you can just rely on the last expression occupying the same register as the ABI's return value; and including headers just to get the prototype for varargs function is likewise pointless.  And C89's glorious ability to declare things implicitly as int is sadly missing in modern strongly-typed languages.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tyafwf/2020_day_6_in_review_custom_customs/oq6b5h0/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oq6b5h0)</sub>
>
> > **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Jun 7, 2026, 21:02 UTC
> >
> > [u/e\_blake](https://www.reddit.com/user/e_blake/) Please note the existence of BTS (BiT Set) on x86 and possibly other architectures as well:
> >
> > clang recognizes the code pattern, just like the two most common popcount() codes, and transforms three C/Rust operations into a single opcode.
> >
> > Since this one performs an implicit b & 31 (or b & 63 for u64) before using the result to determine which bit to set, you need to leave the bottom bit empty and use b & 31 instead of b-'a' when converting letters into bitsets!
> >
> > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tyafwf/2020_day_6_in_review_custom_customs/oqc452a/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oqc452a)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Jun 6, 2026, 22:32 UTC

I wrote this is Rust and ended up similar to [u/ednl](https://www.reddit.com/user/ednl/) (4.4 us on my machine). Almost certainly the same algorithm?

I finally bit the bullet and started a repository of all my AoC code, currently all the code is there but some of the supporting files are still missing so not all days will compile but this one is OK:

[https://github.com/TerjeWiigMathisen/aoc/blob/master/2020/day06/src/main.rs](https://github.com/TerjeWiigMathisen/aoc/blob/master/2020/day06/src/main.rs)

Very much by the book, setting a bitmask for each line of input, then merging that line into 'any' and 'all' variables.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tyafwf/2020_day_6_in_review_custom_customs/oq63ulx/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oq63ulx)</sub>

> **[u/ednl](https://www.reddit.com/user/ednl/)** · Jun 7, 2026, 04:08 UTC
>
> Cheers. I got mine a tiny bit faster by moving the end of loop test: https://www.reddit.com/r/adventofcode/comments/1tyafwf/2020_day_6_in_review_custom_customs/oq7jdsc/
>
> I tried your version too (this latest one) which is more like a state machine, but for some reason it was way slower, from 5 to 6.6 µs
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tyafwf/2020_day_6_in_review_custom_customs/oq7ju1u/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oq7ju1u)</sub>
>
> > **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Jun 7, 2026, 06:49 UTC
> >
> > Oops! The github code does not contain the extra newline at the end that makes sure all sections end with '\\n\\n' making the end test significantly faster.
> >
> > I also tested bit = 1 << b instead of bit = 1 << (b & 31) and that seems to generate exactly the same code, i.e. clang knows about the masking rule on x86 and removes the reg &= 31 from the code generated?
> >
> > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tyafwf/2020_day_6_in_review_custom_customs/oq83j71/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oq83j71)</sub>
> >
> > > **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jun 8, 2026, 11:37 UTC
> > >
> > > [https://github.com/rust-lang/rust/issues/45239#issuecomment-336470343](https://github.com/rust-lang/rust/issues/45239#issuecomment-336470343) says that Rust apparently guarantees the implicit masking of overlarge shift amounts so as to make what would otherwise be hardware-dependent behavior universal, but that this guarantee is not well documented.
> > >
> > > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tyafwf/2020_day_6_in_review_custom_customs/oqfk3jg/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oqfk3jg)</sub>
> > >
> > > > **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Jun 8, 2026, 14:23 UTC
> > > >
> > > > With the way clang compiles the generic curr |= 1 << (b & 31); into the BTS machine instruction on x64, it is obviously far better to stay with 100% portable code and let the compiler pick the best machine instruction(s) on the target platform.
> > > >
> > > > I have previously been impressed that if I define
> > > >
> > > > fn popcount(x) { let mut cnt = 0; let mut x = x; while x != 0 {x &= x-1; cnt += 1; }
> > > >
> > > > then clang automatically converts this into the POPCOUNT instruction.
> > > >
> > > > PS. Clang does the same if you iterate over all the bits, adding the ones.
> > > >
> > > > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tyafwf/2020_day_6_in_review_custom_customs/oqgeic5/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oqgeic5)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Jun 7, 2026, 06:57 UTC

Re extremely brittle performance on very fast codes:

It seems obvious to me that a lot of factors which we don't have any control over can move the needle a microsecond or two, in particular the exact microarchitecture of the cpu tested, code memory alignment, whatever else the CPU has happened to do over the last few seconds (thermal throttling/turbo speedup), as well as the CPU type. As I've mentioned, I've seen repeatable slowdowns from just removing a function that I never called! The only thing that function did was to change the location/alignment of the code that I did use.

Another example: For this day06 puzzle I tested a version which was the way I wrote asm in the 1980ies when I tried to write the world's fastest word count, with each line processed by an unrolled loop that expected the next letter to not be a newline: This was measurably slower on my machine!

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tyafwf/2020_day_6_in_review_custom_customs/oq84gp4/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oq84gp4)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jun 6, 2026, 11:02 UTC

I find it odd that there are more than 1700 people answering questions when day 5 had fewer than 1024 boarding passes. Are some travelers joining more than one group? Little discontinuities in the story line may be inevitable, but we're already suspending disbelief to add some motivation into doing what is otherwise boring coding, so I don't mind.

This one was interesting to me on my m4 journey. When I first wrote it, I had the O(n) algorithm on the contents of the file, but an O(n<sup>2</sup>) `shift($@)` loop to read 1 line at a time from the block of input text, taking 1.2s runtime. It was this day where I finally came up with a better parsing approach of breaking the string in half down to bytes (O(n log n) instead of O(n<sup>2</sup>)) to bring runtime to 180ms, and exploiting GNU m4 extensions of regex to get down to a true O(n) parse and 80ms. That faster parse approach has been a staple of my later solutions, until this year when I've been swapping over to an even faster translit approach that gets me O(n) with just POSIX constructs and now have a runtime around 45ms.

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tyafwf/2020_day_6_in_review_custom_customs/oq2k6b7/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oq2k6b7)</sub>

---

**[u/ednl](https://www.reddit.com/user/ednl/)** · Jun 6, 2026, 11:12 UTC

My original C version had an array `u8 yes[26]` with letter counts per group (AKA a histogram) and then after every group:

    for (int i = 0; i < 26; ++i) {
        any += yes[i] != 0;
        all += yes[i] == groupsize;
    }

That means a lot of extra work checking every letter, and you have to reset the array for every new group, and of course there are more memory store/loads. Still, it ran in 11.5 µs which was pretty good, so I had left it. But now I used the bit flags and it's 5.2 µs. https://github.com/ednl/adventofcode/blob/main/2020/06.c

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tyafwf/2020_day_6_in_review_custom_customs/oq2lkgk/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oq2lkgk)</sub>

> **[u/ednl](https://www.reddit.com/user/ednl/)** · Jun 6, 2026, 13:07 UTC
>
> [/u/maneatingape](https://www.reddit.com/user/maneatingape/) , this is not Rust but you might be interested to compare it with your solution which [runs in 38 µs](https://github.com/maneatingape/advent-of-code-rust#2020). So, tentatively 7x faster but it could be down to what & how we measure.
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tyafwf/2020_day_6_in_review_custom_customs/oq3344j/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oq3344j)</sub>
>
> > **[u/maneatingape](https://www.reddit.com/user/maneatingape/)** · Jun 6, 2026, 13:36 UTC
> >
> > Re-implemented in Rust and your approach is 4x faster! Would you like to open a PR?
> >
> > I get 9µs (vs 38µs before), which makes sense as there's a 40% single threaded performance difference between the M2 that I use to benchmark and the M4.
> >
> > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tyafwf/2020_day_6_in_review_custom_customs/oq38610/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oq38610)</sub>
> >
> > > **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Jun 6, 2026, 22:35 UTC
> > >
> > > I should be able to submit my Rust version, I was just waiting until the day turned up. 😄
> > >
> > > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tyafwf/2020_day_6_in_review_custom_customs/oq64afm/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oq64afm)</sub>
> > >
> > > > **[u/maneatingape](https://www.reddit.com/user/maneatingape/)** · Jun 6, 2026, 23:26 UTC
> > > >
> > > > Please do!
> > > >
> > > > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tyafwf/2020_day_6_in_review_custom_customs/oq6cz0t/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oq6cz0t)</sub>
> >
> > > **[u/ednl](https://www.reddit.com/user/ednl/)** · Jun 6, 2026, 13:44 UTC
> > >
> > > Ah, great, thanks for checking. No thanks for opening a PR, I can only read Rust a little bit so wouldn't be able to write a good version.
> > >
> > > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tyafwf/2020_day_6_in_review_custom_customs/oq39lb2/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oq39lb2)</sub>
> > >
> > > > **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jun 6, 2026, 23:09 UTC
> > > >
> > > > I submitted a version: [https://github.com/maneatingape/advent-of-code-rust/pull/83](https://github.com/maneatingape/advent-of-code-rust/pull/83)
> > > >
> > > > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tyafwf/2020_day_6_in_review_custom_customs/oq6a182/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oq6a182)</sub>
> > > >
> > > > > **[u/ednl](https://www.reddit.com/user/ednl/)** · Jun 7, 2026, 04:05 UTC
> > > > >
> > > > > Thanks. I used your `*end++ = '\n';` suggestion. Earlier I was relying on a null byte for termination of the loop because the static buffer is larger than the file, but had wanted to avoid that. I *thought* my previous version was the exact same thing: break out of the loop on c=end, but now with the extra newline and the check in the for statement... it's 0.3 µs faster. Huh. Maybe because the branch is outside the body of the loop?
> > > > >
> > > > > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tyafwf/2020_day_6_in_review_custom_customs/oq7jdsc/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oq7jdsc)</sub>
> >
> > > **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Jun 7, 2026, 13:23 UTC
> > >
> > > I now have a local branch (2020-day06) from your repo which passes the tests and benchmarks like this:
> > >
> > > Running benches\\benchmark.rs (target\\release\\deps\\benchmark-e549e45d8e9fb554.exe)
> > >
> > > running 3 tests
> > >
> > > test year2020::day06::parse\_bench ... bench:       5,677.17 ns/iter (+/- 337.17)
> > >
> > > test year2020::day06::part1\_bench ... bench:           0.27 ns/iter (+/- 0.03)
> > >
> > > test year2020::day06::part2\_bench ... bench:           0.27 ns/iter (+/- 0.03)
> > >
> > > test result: ok. 0 passed; 0 failed; 0 ignored; 3 measured; 783 filtered out; finished in 10.95s
> > >
> > > It is a us slower than my own code because I have to start by making an owned copy of the input (&str) before I can pad the end with one or two newlines: In my own code the input is a mut String so I can do the padding with no extra overhead.
> > >
> > > I'll try to persuade github to submit this from my fork to your upstream original!
> > >
> > > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tyafwf/2020_day_6_in_review_custom_customs/oq9hw22/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oq9hw22)</sub>
> > >
> > > > **[u/maneatingape](https://www.reddit.com/user/maneatingape/)** · Jun 7, 2026, 20:42 UTC
> > > >
> > > > Thanks for the PR!
> > > >
> > > > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tyafwf/2020_day_6_in_review_custom_customs/oqc03su/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oqc03su)</sub>

> **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jun 6, 2026, 11:30 UTC
>
> Any chance that SIMD can start with unaligned 32 bytes and find newline, then collapse the prefix of 1-26 bytes into a bitmask based on those bytes?
>
>
> You could do *end++ = '\n' before the loop to avoid having to duplicate the popcounts after the loop for the final group. But my golfed C shares a lot of the same core flavor as yours, once you strip out the ASCII decode table and use DeMorgans law to avoid needing ALL. Of course, reading the file in one go is faster than a read() per byte, so I won't even pretend my C code is as fast as yours.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tyafwf/2020_day_6_in_review_custom_customs/oq2nykl/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oq2nykl)</sub>
>
> > **[u/ednl](https://www.reddit.com/user/ednl/)** · Jun 6, 2026, 11:58 UTC
> >
> > Yeah, the large predefined table a bit daft. It's for a speedup of 0.5 µs because I can now do:
> >
> >         while (*c != '\n')
> >             yes |= bit[*c++];
> >
> > instead of
> >
> >         while (*c != '\n')
> >             yes |= 1U << (*c++ - 'a');
> >
> > I think defining ALL with 26 bits and initialising `all` with it, is slightly less work than initialising with zero and negating everything (and the result). But it probably gets lost in measurement jitter on a multitasking system.
> >
> > Yes, reading the whole file as one block *and not counting that in the timing* is the main thing why it's fast. You can view it as a cheat and I would accept that :) but my idea to not count disk access which varies between systems and dominates the runtime for very short programs like these.
> >
> > I am not sure how to do the SIMD processing.
> >
> > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tyafwf/2020_day_6_in_review_custom_customs/oq2s2ry/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oq2s2ry)</sub>
> >
> > > **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Jun 7, 2026, 06:34 UTC
> > >
> > > On most current CPUs, the shift operation is defined to mask the shift count by the register size, which means that for 32-bit variables, you can shift by an upper or lower case letter directly, no pre-masking needed!
> > >
> > >                 let bit = 1 << b; //(b & 31);
> > >
> > > Just tested here on Intel, can you try on an ARM?
> > >
> > > A blind shift like this should be consistently faster than a table lookup...  
> > >
> > > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tyafwf/2020_day_6_in_review_custom_customs/oq81v7m/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oq81v7m)</sub>
> > >
> > > > **[u/ednl](https://www.reddit.com/user/ednl/)** · Jun 7, 2026, 07:03 UTC
> > > >
> > > > Oh hey, interesting! Yep, that works on M-series and on RPi. Only a very tiny speedup on the M4: 4.96 to 4.94 µs which varies a little between (long series of) runs, so probably not significant. Looks like it's a little slower on the Pi, from 14.1 to 15.0 µs. Too bad, because it's a lot cleaner. I guess this means it is supported in hardware but not very efficiently, probably takes the same time & effort as an explicit `1<<(ch & 31)`
> > > >
> > > > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tyafwf/2020_day_6_in_review_custom_customs/oq854vg/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oq854vg)</sub>
> > >
> > > > **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Jun 7, 2026, 17:09 UTC
> > > >
> > > > Definitely worth double checking this on some Arm flavours. The instruction reference says that LSL (logical shift left) by a register uses the bottom byte of the register, and unlike x86/x64 it doesn't document any modulo behaviour beyond that.
> > > >
> > > > I've done a quick check on the Pico (Arm Cortex M0+) and the results I get do indicate that it's operating like '1 << (b & 0xff)'.
> > > >
> > > >         __attribute__((naked)) int shift_left(int a, int b) {
> > > >             asm volatile (
> > > >                 ".syntax unified   \n"
> > > >                 "lsls r0, r0, r1   \n"
> > > >                 "bx   lr           \n"
> > > >                 );
> > > >         }
> > > >         
> > > >         ...
> > > >         
> > > >         for (int i = 0; i < 512; i++)
> > > >         {
> > > >             int a = shift_left(1, i);
> > > >             printf("[1 << %d] = %d\n", i, a);
> > > >         }
> > > >
> > > > Additionally, since it's technically UB by the standard, the compiler might end up doing unexpected stuff. (Or it might be helpful, who knows!)
> > > >
> > > > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tyafwf/2020_day_6_in_review_custom_customs/oqarrfs/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oqarrfs)</sub>
> > > >
> > > > > **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Jun 7, 2026, 17:19 UTC
> > > > >
> > > > > [u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/) I noted in another message that at least on x64, clang generates a single BTS instruction for the seemingly 3-instruction sequence:
> > > > >
> > > > > curr |= 1 << (b & 31);
> > > > >
> > > > > BTS is documented to only use the relevant lower bits, so the masking can be removed. 😄
> > > > >
> > > > > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tyafwf/2020_day_6_in_review_custom_customs/oqatzu3/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oqatzu3)</sub>
> >
> > > **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jun 6, 2026, 12:08 UTC
> > >
> > > I asked AI, and it came up with [this proposal](https://topaz.github.io/paste/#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). I haven't tried to actually test it, but it might inspire you.
> > >
> > > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tyafwf/2020_day_6_in_review_custom_customs/oq2tgi1/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oq2tgi1)</sub>
> > >
> > > > **[u/ednl](https://www.reddit.com/user/ednl/)** · Jun 6, 2026, 12:30 UTC
> > > >
> > > > Wow yeah, I haven't done that myself so I couldn't have come up with it. Problem is I don't know enough about it to remove the bugs/imperfections from the generated code.
> > > >
> > > > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tyafwf/2020_day_6_in_review_custom_customs/oq2wyev/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oq2wyev)</sub>
> > >
> > > > **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Jun 6, 2026, 22:21 UTC
> > > >
> > > > That's pretty impressive. It looks well-reasoned and quite fast, so if parts are hallusinations, I can't tell without actually trying it. 😞
> > > >
> > > > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tyafwf/2020_day_6_in_review_custom_customs/oq622e1/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oq622e1)</sub>
