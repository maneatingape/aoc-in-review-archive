# \[2024 Day 3\] In Review (Mull It Over)

`Other`

Today we find ourselves back at the Toboggan Rental Shop, where they're out of Chief Historians, but have plenty of data corruption for us to sort out.

The input for this one is a few long lines (my input has 6) of dense code looking stuff.  The interesting bits are statements to multiply (`mul(X,Y)` where X and Y are explicitly stated to be 1-3 digits... although, none actually have 4 or more digits in my input, so things aren't corrupted that way), and `do()` and `don't()` calls which toggle enabling/disabling `mul` instructions in part 2.  In my input, the first 5 lines all end with an uncorrupted `mul` statement.  So even if someone concatenated the input into one line, there would not be a problem of a valid statement being created from the join.

For getting part 1 done quickly, it's easy to do from the command line:

    grep -oP 'mul\(\d+,\d+\)' input | grep -oP '\d+' | dc -e'0??[*+??z1<L]dsLxp'

For part 2 from the command line I went with:

    tr '\n' ' ' <input | perl -pe"s#don't\(\).*?(do\(\)|$)# #g" | \
        grep -oP 'mul\(\d+,\d+\)' | grep -oP '\d+' | dc -e'0??[*+??z1<L]dsLxp'

Clearly, the worry of creating valid instructions is in there and so I use spaces to make sure things stay separate.  But other than that, it's just rip out all the `don't()` to `do()` blocks and pipe to part 1.

For a script version, I did a little state machine with regex to grab tokens:

    foreach my $line (<>) {
        while ($line =~ m# (do(n't)?\(\)) | mul\((\d{1,3}),(\d{1,3})\) #xg) {
            if ($1) {
                $do = !$2;
            } else {
                $part1 += $3 * $4;
                $part2 += $3 * $4 * $do;
            }
        }
    }

I also did full dc versions, with the input converted to hex ASCII values, using the same trick I used for day 1 of 2023 for recognizing strings.   With macros to handle different states of the parse (things like a macro that expects a number followed by a delimiter, so like recursive descent but the macros are only small parts of rules).

    rev input | perl -pe's#(.)#sprintf("\U%x ", ord($1))#eg' | dc -e'16i[30+rs.lWsPq]sR[100*+10 8^%d6D756C28=M]sW[0*lNsP]sM[rd2C=,30-d0>Rd9<RrA*+]sN[rsn0*lOsPq]s,[rd29=)30-d0>Rd9<RrA*+]sO[rln*ls+sslWsP0q]s)?[lWsP0[lPxz1<L]dsLxs.?z0<?]ds?xlsp'
    
    rev input | perl -pe's#(.)#sprintf("\U%x ", ord($1))#eg' | dc -e'16i[30+rs.lWsPq]sR[100*+10 E^%d646F6E27742829=Fd10 8^%d646F2829=T6D756C28=M]sW[1sd]sT[0sd]sF[0*lNsP]sM[rd2C=,30-d0>Rd9<RrA*+]sN[rsn0*lOsPq]s,[rd29=)30-d0>Rd9<RrA*+]sO[rln*ld*ls+sslWsP0q]s)1sd?[lWsP0[lPxz1<L]dsLxs.?z0<?]ds?xlsp'

And now, I have a bit of unfortunate news.  I have family issues that I need to take care of.  And so all of next week (starting on Monday), I will be travelling and out of touch much of the time.  And after that, I will be attending to things for at least the rest of the month (maybe into November too).  This will make things hard for me to consistently post everyday.  And so, to keep the flow up, I'm looking for someone who would be willing to take over the daily posting.  That way I can just review and respond when I have the time, which I figure will be on and off for at least the rest of the month.

⇧ **5** ⇩ (86% upvoted) · 💬 **9** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1wwehof/2024_day_3_in_review_mull_it_over/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1wwehof>

---

**💬 Comments** (9 archived) · Sort by: **Top**

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Oct 3, 2026, 06:51 UTC

I can do the initial posts, at least for the next 3-4 days, then we can so who is faster. :-)

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wwehof/2024_day_3_in_review_mull_it_over/pdkcyp7/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pdkcyp7)</sub>

> **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Oct 4, 2026, 01:05 UTC
>
> It's a start to keep things going, so thank you.  I do have a post for day 4 that I'm just cleaning up to post.  Hopefully we can keep this alive and finish it, since we are pretty close now.  
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wwehof/2024_day_3_in_review_mull_it_over/pdpy9ox/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pdpy9ox)</sub>

---

**[u/ednl](https://www.reddit.com/user/ednl/)** · Oct 3, 2026, 10:36 UTC

Using C without external libraries, regex was no option anyway. I tried to be clever and read 4 bytes at a time, match that with "mul(", "do()", "don'". And then follow-up tests for complete instructions `mul(a,b)` and `don't()`. Advance 1 byte if no match. This is almost the same as [maneatingape](https://github.com/maneatingape/advent-of-code-rust#2024) but that Rust code uses a `starts_with()` method which also requires to "manually" advance the index after a successful test, just like my version in C. Mine was a little slower until I figured out (or saw, probably) that *you got to check for the most common case first*. Gah. So adding this sped it up from ~8 µs to 5.8 µs on an M4:

    if (*c != 'm' && *c != 'd') {  // common case in front = major speedup
        c++;
        continue;
    }

I also tried with my own "starts_with" function instead of unaligned pointer access or `memcpy()`:

    // String has prefix? or: "starts_with()"
    // Undefined if str and prefix have same length (will read beyond '\0')
    static bool match(const char *restrict str, const char *restrict prefix)
    {
        for (; *str == *prefix; str++, prefix++);
        return !*prefix;
    }

which was a tiny bit slower on M4 and M1 but faster on a Pi5: 22.5 vs 26 µs. In the end I did use my match function with the read-4-bytes version, to check for the 3-byte `don't()` remainder, but modified to immediately update the string pointer:

    static bool match(const char *restrict *str, const char *restrict prefix)
    {
        for (; **str == *prefix; (*str)++, prefix++);
        return !*prefix;
    }

Using that last version for *every* `match()` call messes up the logic. Code: [read-4-bytes + updating match](https://github.com/ednl/adventofcode/blob/main/2024/03.c) and faster on Pi5: [non-updating matches](https://github.com/ednl/adventofcode/blob/main/2024/03alt.c).

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wwehof/2024_day_3_in_review_mull_it_over/pdl4ikm/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pdl4ikm)</sub>

> **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Oct 3, 2026, 12:42 UTC
>
> I implemented a read c4 (four bytes as u32) version a few days ago, it turned out to be slower than the byte-by-byte code I posted above.
>
> As long as false positives are rare, i.e most d's lead to do or don't and most m's lead to mul, then there should not be a big win from the test 4 at once, but your C solutions have found that to be a win several times.
>
> BTW, the code I posted runs in exactly 7.0 us, the same as Ape have posted.
>
> PS. I just tried the "early out" by adding a starting test against 'd' && 'm', this was consistently slower for me but would probably be a win when processing 4 bytes at once?
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wwehof/2024_day_3_in_review_mull_it_over/pdlnapk/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pdlnapk)</sub>
>
> > **[u/ednl](https://www.reddit.com/user/ednl/)** · Oct 3, 2026, 12:57 UTC
> >
> > Four bytes was always a little faster than single bytes for me but both are a lot faster (by the same amount) WITH the early out. Except on the Pi5 where single bytes is faster by more than 10%. [Four bytes](https://github.com/ednl/adventofcode/blob/main/2024/03.c): M4 5.76 µs, M1 8.89 µs, Pi5 26.0 µs. [Single bytes](https://github.com/ednl/adventofcode/blob/main/2024/03alt.c): M4 6.04 µs, M1 9.94 µs, Pi5 22.5 µs.
> >
> > It probably depends on how you read the four bytes, and how forgiving the architecture is to unaligned access. In C:
> >
> >     // Match 4 characters at once, interpreted as 32-bit unsigned (little-endian)
> >     // Predefined to avoid non-standard multichar constants (or compile with -Wno-multichar)
> >     #define MUL_ 0x286c756dU  // *(unsigned *)"mul(" = '(lum'
> >     #define DO__ 0x29286f64U  // *(unsigned *)"do()" = ')(od'
> >     #define DON_ 0x276e6f64U  // *(unsigned *)"don'" = '\'nod'
> >     
> >     // Don't rely on undefined alignment behaviour. Alternative: memcpy
> >     typedef unsigned u32_unaligned __attribute__((aligned(1)));
> >     
> >     switch (*(u32_unaligned *)c) {
> >         case MUL_:  // "mul("
> >             // [...]
> >             break;
> >         // [...]
> >     }
> >
> > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wwehof/2024_day_3_in_review_mull_it_over/pdlpzcb/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pdlpzcb)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Oct 3, 2026, 07:01 UTC

My Perl code avoided regex, which made it significantly longer, but OTOH it made the Rust port much easier:

I decided to parse the input char by char, looking for 'd' or 'm', followed by the requisite byte values.

I set a mask value to (unsigned) -1 by default, then each don't() turned it into 0, do() back to -1, so that I could AND the multiplication result with the mask for part2:

        let mut enable = u32::MAX;
        let mut part1 = 0;
        let mut part2 = 0;
        while p+7 < byt.len() {  // Minimum room for a mul(a,b)
            let c = byt[p];
            if c == b'd' {
                if byt[p+1] == b'o' {
                    if byt[p+2] == b'(' && byt[p+3] == b')' {
                        enable = u32::MAX;
                        p += 3;
                    }
                    else if byt[p+2] == b'n' && byt[p+3] == b'\'' && byt[p+4] == b't' &&
                        byt[p+5] == b'(' && byt[p+6] == b')' {
                        enable = 0;
                        p += 6;
                    }
                }
            }
            else if c == b'm' {
                if byt[p+1] == b'u' && byt[p+2] == b'l' && byt[p+3] == b'(' {
                    let mut i:u32 = 0;
                    p += 4;
                    let mut m = p;
                    while byt[m] >= b'0' && byt[m] <= b'9' {
                        i = i * 10 + (byt[m] - b'0') as u32;
                        m += 1;
                    }
                    if byt[m] == b',' {
                        m += 1;
                        p = m;
                        let mut j:u32 = 0;
                        while byt[m] >= b'0' && byt[m] <= b'9' {
                            j = j * 10 + (byt[m] - b'0') as u32;
                            m += 1;
                        }
                        if byt[m] == b')' {
                            if likely(i < 1000 && j < 1000) {
                                part1 += i * j;
                                part2 += (i * j) & enable;
                            }
                            p = m;
                        }
                    }
                }
            }
            p += 1;

You can also note the if likely(i < 1000 && j < 1000) which I added to try to persuade rustc/clang to use an actual branch instead of branchless programming to skip any out of range mul inputs (of which there was zero in my input).  

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wwehof/2024_day_3_in_review_mull_it_over/pdke950/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pdke950)</sub>

> **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Oct 3, 2026, 07:04 UTC
>
> Please note that I make sure to have at least 7 bytes left at the top of the loop, this should make any additional range checks for the individual byte loads superfluous, but the compiler still spit out a pair of 'cmp r8,rsi / jae error' instructions for every one of them. This is a very clear performance compiler bug!
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wwehof/2024_day_3_in_review_mull_it_over/pdken8o/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pdken8o)</sub>

---

**[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Oct 3, 2026, 07:47 UTC

Reading the forum at the time for this one I was reminded of the old joke/truism about programmers with a problem deciding to solve it with regex now having two problems :)

I  actually did solve this one with regex, but rather than trying a complicated combined regex for part 2 I went with the programmer efficient approach of 3 separate searches for the 3 simple patterns, sorted them by occurrence in the string and processed them in order - keeping an active flag for the do/don't tracking.

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wwehof/2024_day_3_in_review_mull_it_over/pdkjzeg/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pdkjzeg)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Oct 3, 2026, 11:01 UTC

This one was extremely tough for m4 - between the unbalanced () (some inputs start with ( first, some with ) first; being able to parse both layouts takes creativity), the use of # (starting a comment, which suppresses attempts to invoke mul() directly as a macro), and the use of ' (which is m4's close-quote default, so you can't just use string quotation of the entire input). Thankfully, with no \`, ., ", \_, or uppercase in my input (and I doubt other inputs, but Eric really doesn't want us to share actual inputs so that's harder to generalize), still leaves some breathing room. That said, I managed to golf it to 256 bytes in GNU m4 with regex:

    define(D,defn(define))D(XnAt,`D(`E',*0)')D(B,$2$1)D(G)G(patsubst(
    translit((B(include(changecom(`(',D(H)")I)",`)')changecom,(*,)',
    L.*RA),\(mu\(l\)L\([0-9]+\*[0-9]+\)\|do\(nAt\)?L\)R,.X\2\4(
    +\3)D(X,`D(`E')')D(Xl,X`D(`G',G$1)D(`H',H$1E)')))eval(G) eval(H)

Writing a version that avoids regex and works on BSD m4 was even tougher, although I did get there with a solution that runs in 50ms.

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wwehof/2024_day_3_in_review_mull_it_over/pdl7qgu/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pdl7qgu)</sub>
