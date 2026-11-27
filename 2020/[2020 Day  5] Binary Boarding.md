# \[2020 Day 5\] In Review (Binary Boarding)

`Other`

Having got on the plane, we discover that we have dropped our boarding pass.  Somehow we still managed to get on the plane, so they must not have been scanning it as much as they do now.  Also, now we'd probably have our boarding pass on our phone, the one that we use to take pictures of everyone else's passes to find our seat.

I remember this one, with the title and start of the description... it's clearly just binary numbers.  But, maybe not quite.  So I still remember taking the time to read the problem and verify that the letters are consistent and ordered.  And they are, so it's just a matter of translation, and so I did this:

    tr 'FBLR' '0101' <input | sort -nr | head -1 | sed -e's/.*/2i&p/' | dc

I also remember part 2 of this one, because it's one where the wording meant something a little different for me.  The flight is completely full, with only our seat missing, but "**some** of the seats at the very front and back of the plane don't exist on this aircraft".  That "some" to me made perfect sense... first/business class at the front typically has fewer seats per row, and then there's the jump seat which can be considered a row to itself (I did fly once in the jump seat).  This isn't what the problem actually meant though... it meant what I'd consider "**all** of the seats at the very front and back".  Completely non-existent front and back sections with no seats in them, with a completely filled block in the middle.

This lead me to my solution being to target the condition mentioned in the problem.  Clearly my seat needed to stand out, even if there were other gaps, and that provided a way and definition.  I just need to find the empty seat with seats on either side, or to put it another way go through the seats and find one with no seat at `seat - 1` (my seat) and a seat a `seat - 2`.  I originally wrote it as a script, but turned it into a command line and golfed it down a bit to:

    perl -nE'END{for(%s){say$_-1if(!$s{$_-1}&$s{$_-2})}}$s{oct"0b".y/FBLR/0101/r}++' input

I did also write a little script to generate input along the lines of what I expected... planes with unambiguous gaps in the seating in the front and back sections.

Another I remember about this day is that I brushed off and found and recompiled a version of dc where I had embedded Perl.  But that was simply to allow for adding this:

    { $_ = <>; chomp; return (map {ord} split //) } s?

Providing dc with a macro that did conversion of the input into numbers so it could work on them.  Later, I'd just more commonly accept just doing that on the command line, providing that I didn't do the problem solving as part of the conversion.  Which we see here... I'm not using Perl to make the binary numbers, just give me the ASCII values.  The translation needed to be done on the dc side.  How to do that?  Well, my standard approach is to look at the bits:

    F   1000 1 10
    L   1001 1 00
    B   1000 0 10
    R   1010 0 10

And there it is in bit-3... F/L are 1, B/R are 0, which is the bit-flip of what we want.  And although dc doesn't have bit operations, it's not hard to grab a bit and flip it with arithmetic: `8% 4/ 1r-`.  With that, I can turn a line into bits, and the bits into a value.  Track the max for part 1, and mark the seats we find in an array for part 2.  Which is simple to do, in that, after outputting part 1... the value's still on the stack, so we can just loop backwards from it to until we find the 0 (using the actual properties of the input).

I've done an updated version that doesn't require embedded Perl.  But it does require an older dc (v1.4.1) with a working `?`:

    perl -pe's#(\S)#sprintf"%X",ord$1#eg' <input | dc -e'[r]sr16i0?[[100~8%4/1r-rd0<L]dsLx[2*+z2<B]dsBxd1r:sd3Rd3R<rs.?z1<M]dsMxp[1-d;s1=L]dsLxp'

After having done that today, I noticed the TODO in the directory and found a comment to do exactly this thing, with the note that:

    - passing in Perl converted ASCII with ? dumps it all ignoring newlines/EOT

Telling me that back in 2020 the dc was also badly misbehaving with `?`.  It sounds like it could have been the same broken behaviour as now.  Which is probably part of why I brought in my special version of dc with embedded Perl to do input instead.  It was an interesting find for the code review... I'm not sure what version of dc I had on the machine at that time, but now I know that it wasn't one with a working `?` at this time.

Overall, a very simple problem... which means there's potential to have some fun with it (I remember someone using XOR to find their seat using tricks like finding the lowest set bit).  It is a classic example of an AoC problem trope of the spec being made obscure compared to the job.  That's true to life... you get a spec or you have a problem, and it's expressed one way, but the best way to code it requires understanding what's really wanted first.

⇧ **3** ⇩ (100% upvoted) · 💬 **7** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1txefj6/2020_day_5_in_review_binary_boarding/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1txefj6>

---

**💬 Comments** (9 archived; Reddit counted 7) · Sort by: **Top**

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jun 5, 2026, 10:49 UTC

My git commits show that I solved both stars in an interactive shell session with `tr  FBRL 0110 | sort | less` and a manual scan for the broken pattern, plus `echo $((0bXXX))` to convert to decimal. But my m4 solution history was more complicated - GNU m4 understands 0bXXX notation, but it is an extension and I wanted to stick to just POSIX constructs. Recursing one bit at a time works (my runtime was 35ms that way), but with this gem, I later got my runtime down to 15ms:

    define(`b2d', `translit(`eval(`A+2*(B+2*(C+2*(D+2*(E+2*(F+2*(G+2*(H+2*(I+2*0J))))))))')', `JIHGFEDCBA', `$1')')

An O(n log n) sort of an array of integers followed by an O(n) walk is an obvious way to tackle this with O(n) space. As is an O(n) radix sort (the numbers are densely packed, so you have a perfect hash to store  into a 1024 byte array of bools followed by walking that array to find the gap and last bit. But I much prefer the O(n) solution with O(1) space - track min, max, and a sum as you walk the input file. At the end of input, you already have the max for part 1, and for part 2, the gap is determined by the difference between the expected and actual sum of all consecutive integers from min to max inclusive. (The story of Gauss as a schoolboy adding 1 to 100 = 5050 comes to mind...). You can either do this with arithmetic summing (intermediate values for your tracking sum and the expected value can reach as large as 19 bits: `1024 * (1024+1)/2`, or with XOR summing (you never need a value larger than 10 bits).

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1txefj6/2020_day_5_in_review_binary_boarding/opvou9v/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_opvou9v)</sub>

> **[u/ednl](https://www.reddit.com/user/ednl/)** · Jun 5, 2026, 13:19 UTC
>
> Awww, I had such a cute little solution:
>
>     static bool pass[RANGE];  // boarding pass ID in input file?
>     // [...]
>     int id = RANGE - 2;  // "Your seat wasn't at the very front or back, though"
>     while (!pass[id])  // skip non-existing seats at the back
>         id--;
>     printf("%d", id--);  // part 1
>     while (pass[id])  // skip to first (and only) gap
>         id--;
>     printf(" %d\n", id);  // part 2
>
> which ran in 1.55 µs, but the smartypants xorsum version is twice as fast! So yeah, sub-microsecond. I defined the number of lines in my input file, but you could count those as you read it. You might not be able to infer the same simplification for part 2 where the answer is `sum^1` because min-1 and max differ by lines+1 which is 2 mod 4 for my input, so the double prefix_xor collapses to just one xor 1:
>
>     // Missing value = sum ^ xorsum(min,max)
>     // where: xorsum(min,max) = xorsum(1,max) ^ xorsum(1,min-1)
>     // and: range = max-min+1 = PASS+1 (because +1 gap)
>     //   => min = max-PASS
>     //   => min-1 = max-PASS-1 = max-(PASS+1)
>     // Given that xorsum(1,n) = {n, 1, n+1, 0}[n % 4]
>     // and (PASS+1) % 4 = 762 % 4 = 2, so the xorsums of max and max-(PASS+1)
>     // are either max and max+1, or 1 and 0, so xoring with both is
>     // effectively the same as xoring with 1.
>     printf("%u %u\n", max, sum ^ 1U);
>
>  Runs in 0.69 µs on an Apple M4. https://github.com/ednl/adventofcode/blob/main/2020/05.c
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1txefj6/2020_day_5_in_review_binary_boarding/opwdw4e/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_opwdw4e)</sub>

---

**[u/ednl](https://www.reddit.com/user/ednl/)** · Jun 5, 2026, 15:49 UTC

Awww, I had such a cute little solution:

    static bool pass[RANGE];  // boarding pass ID in input file?
    // [...]
    int id = RANGE - 2;  // "Your seat wasn't at the very front or back, though"
    while (!pass[id])  // skip non-existing seats at the back
        id--;
    printf("%d", id--);  // part 1
    while (pass[id])  // skip to first (and only) gap
        id--;
    printf(" %d\n", id);  // part 2

which ran in 1.55 µs, but the smartypants xorsum version is twice as fast!

I `define`d the number of lines of my input file, but you could count those as you read it. You might not be able to infer the same simplification for part 2 though, where my answer is `sum^1` because min-1 and max differ by lines+1 which is 2 mod 4 for my input, so the double xorsum(1,x) collapses to just one xor 1:

    // Missing value = sum ^ xorsum(min,max)
    // where: xorsum(min,max) = xorsum(1,max) ^ xorsum(1,min-1)
    // and: range = max-min+1 = PASS+1 (because +1 gap)
    //   => min = max-PASS
    //   => min-1 = max-PASS-1 = max-(PASS+1)
    // Given that xorsum(1,n) = {n, 1, n+1, 0}[n % 4]
    // and (PASS+1) % 4 = 762 % 4 = 2, means that the xorsums of
    // max and max-(PASS+1) are either max and max+1, or 1 and 0,
    // so xoring with both is effectively the same as xoring with 1.
    printf("%u %u\n", max, sum ^ 1U);

 Runs in 0.69 µs on an Apple M4. https://github.com/ednl/adventofcode/blob/main/2020/05.c

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1txefj6/2020_day_5_in_review_binary_boarding/opx9zc7/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_opx9zc7)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Jun 5, 2026, 18:40 UTC

Another lost Perl source, but I clearly remember that this was a simple binary value just with B & R as 1 bits, so the Perl code was dead simple with a tr/// followed by pack (or unpack?) the binary string.

For today's Rust I did some counting and saw that 3 lines contained exactly 33 bytes, with the three tickets in bytes \[0..10\],\[11..21\],\[12..32\] which means that they fit perfectly in an AVX register, skipping the final newline. 😄

So load 32-bytes, ignoring alignment, compare against all B and all R, or'ing together the two results (here I could use a single shift using [u/musifter](https://www.reddit.com/user/musifter/) 's idea!), then a pmovmskb which extract the 32 top bits.

After this it was just a matter of picking the bottom 10 bits, then shift down by 11 and repeat a total of three times.

The only ugly part was that the tickets are (bitwise) big endian, while all my ticket ids ended up little endian, so I had to add a bitreverse of the 10 extracted ticket ID bits, and that takes at least as long as the actual bit extraction. 😞

3 us runtime on my old Surface, I'll check the Acer as well...

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1txefj6/2020_day_5_in_review_binary_boarding/opycbni/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_opycbni)</sub>

> **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Jun 5, 2026, 19:04 UTC
>
> Tracking min/max/sum and calculating the missing seat ID ran in exactly the same 1700 ns...
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1txefj6/2020_day_5_in_review_binary_boarding/opyhfpm/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_opyhfpm)</sub>

> **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Jun 5, 2026, 21:12 UTC
>
> Now I gathered the mirrored outputs from the [u/musifter](https://www.reddit.com/user/musifter/) of shifting up by 5 bits to get the bits, then scanned this table while only inspecting the empty seats: This way the Surface ran in 1535 ns and the Acer almost certainly well below 1 us. The core loop is very short:
>
>             while i < bytes.len() {
>                 let a = _mm256_lddqu_si256(bytes[i-31..=i].as_ptr() as *const __m256i);
>                 let a3 = _mm256_slli_epi16(a,5);
>                 let bits = _mm256_movemask_epi8(a3) as usize;
>                 seats[bits & 1023] = 1;
>                 seats[(bits >> 11) & 1023] = 1;
>                 seats[(bits >> 22) & 1023] = 1;
>                 i += 33;
>             }
>
>  This is just three AVX ops followed by 8 integer ops which can run in parallel, together with the address update and loop end check, so the entire loop is probably using less than 6 cycles for 3 seats or 2 cycles/seat.
>
> Are you guys getting similar timings with pure integer code, no SIMD?
>
> 1500 ns should be about 3-4000 clock cycles on the old Surface, so using 4 cycles/seat (my input has 897 records), meaning that the total overhead is comparable to the inner core.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1txefj6/2020_day_5_in_review_binary_boarding/opz7pye/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_opz7pye)</sub>
>
> > **[u/ednl](https://www.reddit.com/user/ednl/)** · Jun 6, 2026, 00:16 UTC
> >
> > > Are you guys getting similar timings with pure integer code, no SIMD?
> >
> > [Yes](https://www.reddit.com/r/adventofcode/comments/1txefj6/2020_day_5_in_review_binary_boarding/opx9zc7/)
> >
> > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1txefj6/2020_day_5_in_review_binary_boarding/oq0530m/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oq0530m)</sub>
> >
> > > **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Jun 6, 2026, 05:35 UTC
> > >
> > > That is extremely impressive!
> > > I can't think of any comparably fast way to compress 10 bytes into 10 bits...
> > >
> > > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1txefj6/2020_day_5_in_review_binary_boarding/oq1icl7/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oq1icl7)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Jun 7, 2026, 07:46 UTC

I just checked godbolt, turns out that it compiles bit |= 1 << (b & 31) into just a BTS instruction!

[https://godbolt.org/z/8r55GWbGM](https://godbolt.org/z/8r55GWbGM)

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1txefj6/2020_day_5_in_review_binary_boarding/oq8a02b/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oq8a02b)</sub>
