# \[2019 Day 8\] In Review (Space Image Format)

`Other`

Today we're on Mars celebrating the Martian rovers.  They are quite the achievement, Mars has been described as pessimal to land on... just enough atmosphere to mess with a simple rocket landing, but not nearly enough to do meaningful aerodynamics.  The blowing dust storms also provide an element of luck to how long you can run a mission.  And so we find ourselves in the position of rebooting an Elven rover.  We need the BIOS password and we get it in ASCII art characters.

The image is in a special Space Image Format (I wonder if the Elves argue about how to pronounce SIF).  It's a pretty simple format... layers with transparency that we need to flatten like we're a blitter or Photoshop.  In fact, I used it for a fun solution to day 13 in 2021.  Part 1 just wants to verify the image though by doing simple data analysis.  Nothing here is particularly hard, but it does come after a rougher day, so the break is good.

For part 1, I just collected the counts of the digits on a layer (with Smalltalk, that's just throw them in a Bag).  Then you check if it's a new minimum and update the result if needed.  For part 2, I went with the simple, run through things in order, and if the image is still transparent at a location, just copy the value from the input in there (transparent or not).  An actual blitter would do this sort of masking very fast and in parallel. 

Since the input is a big number, I couldn't pass up doing this with dc.  And I spent a little time now golfing it down.  Part 2 can be done quite a bit shorter, using just iterating mod 150... but it makes things slow to work with the huge number all the time.  And it also needed the digits reversed (which would be problematic if the input ends in 0, mine ends in 1), so part of the shortness is using `rev` instead of doing that on the dc side (rip the entire number up first pushing it on a stack):

    rev input | dc -f- -e'[d3Rr:gd]sO0r[A~2-3Rd;g0=Ors.1+F0%rd0<M]dsMx[AP]sN[d;g34+P1+d25%0=NdF0>I]dsIx'

The faster version that chops up the input into small numbers (the layers) isn't that much longer, and with the pressure to be short gone, I feel a bit better about doing things like making it prettier than just outputting the numbers:

    dc -finput -e'[A F0^~rd0<L]dsLx[d3Rr:gd]sO[+F0[rA~2-3Rd;g0=Ors.1-d0<I]dsIx+z1<M]dsMx[AP]sN[1+d;g34+Pd25%0=NdF0>I]dsIx'

One of the benefits of taking apart the image into layers first is that the layers end up in the correct order on the stack... so reversing is done.  It's also more robust... 0s aren't going to confuse things unless the first layer is all 0s (and the image blank).

One little thing I do in here of note is to shift the values so the transparent value is 0 (and the others are -1 and -2).  Because things default to 0, not 2.  There was also some fun in juggling/chaining 0s on the stack starting with the remnant of the input, just to get it be the counter for the output and save some strokes.  This is why you do these things in low level languages.  Not because it's practical, but for the little things it can make you do.

⇧ **2** ⇩ (100% upvoted) · 💬 **1** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1t756vw/2019_day_8_in_review_space_image_format/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1t756vw>

---

**💬 Comments** (9 archived; Reddit counted 1) · Sort by: **Top**

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · May 12, 2026, 10:44 UTC

I just got an AVX SIMD implementation to work, I'm only using SIMD for the initial parsing of each 150-byte page into two bit planes, each consisting of three u64 variables. I do this with 5 calls to a short (inlined) function which loads 32 bytes, shifts up by 6, extract the 32 sign bits, then shifts one more and extracts the one bits:

    let mut
    a
    = _mm256_lddqu_si256(bytes.as_ptr() as *const __m256i);
    a
     = _mm256_slli_epi16(
    a
    , 6);
    let two = _mm256_movemask_epi8(
    a
    ) as u32;
    a
     = _mm256_slli_epi16(
    a
    , 1);
    let one = _mm256_movemask_epi8(
    a
    ) as u32;

On my Acer this runs in 5.8 us, so the same ballpark as [u/maneatingape](https://www.reddit.com/user/maneatingape/)'s 4 us, I'm going to take a look soon to see what he does differently while still staying within the cpu-portable SIMD subset!  

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1t756vw/2019_day_8_in_review_space_image_format/olchu2w/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_olchu2w)</sub>

> **[u/maneatingape](https://www.reddit.com/user/maneatingape/)** · May 12, 2026, 12:38 UTC
>
> Nice! [Godbolt](https://godbolt.org/z/KTofGs5vG) shows that the compiler is autovectorizing the loops, so it will be interesting to see how it compares to the explicit SIMD version.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1t756vw/2019_day_8_in_review_space_image_format/old07p7/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_old07p7)</sub>
>
> > **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · May 12, 2026, 14:07 UTC
> >
> > [u/maneatingape](https://www.reddit.com/user/maneatingape/) Using AVX2 directly made a huge difference, but only when I compiled with
> >
> > cargo rustc -r -- -C target-cpu=native
> >
> > Without this, so just compiling for a generic AVX cpu, every AVX instruction turned into a function call, resulting in 5-6 us runtimes.
> >
> > With the proper target CPU I'm getting extremely consistent 800 ns timings!
> >
> > I will have to wrap 1000 calls into an outer timing loop in order to get more accurate ns timings...
> >
> > I start the clock with the input in a String variable and stop when process\_avx(&input) returns with the part1 result and part2 as the 150-bit ones bitplane (as 3 u64 results), so I am not counting the time to convert the bitplane to an image and display it.
> >
> > [https://godbolt.org/z/od5ss5bET](https://godbolt.org/z/od5ss5bET)
> >
> > Testing inside godbolt (you can try it by replacing skylake with native) shows that even though I am using explicit AVX2 instructions to load 32 bytes and extract the two and one bits, on an AVX512 target which godbolt obviously used when I asked for native cpu, the compiler actually combined my pairs of AVX2 instructions into single AVX512 zmm operations.
> >
> > Famous last words, but I do believe my current approach is very close to speed of light since I am just doing vlddqu ymm0 to load 32 bytes, vpsllw ymm0,ymm0,6 to align with sign bits, vpmovmskb eax,ymm0 to extract the two bits, vpaddb ymm0,ymm0,ymm0 to shift up one more bit position, another vmovmskb to get the one bits, so 5 instructions per 32 bytes.
> >
> > The compiler is actually unrolling by 4 to handle the first 128 bytes, the last 22 requires a little tweak since I'm loading 118-150 instead of 128..160 which would overrun the buffer by 10 bytes.
> >
> > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1t756vw/2019_day_8_in_review_space_image_format/oldhtus/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oldhtus)</sub>
> >
> > > **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · May 12, 2026, 15:47 UTC
> > >
> > > I ran a wrapped benchmark function: 1000 calls to process\_avx() takes 601-605 us, so just about 600 ns for the core function to process the 100 150-byte pages, or 6 ns per page.
> > >
> > > Since the CPU has to execute over 50 instructions per page, including the six popcount() instructions, it must be running around 10 instructions/ns. Assuming full turbo boost on this single-threaded benchmark (up to 4.5 GHz) this still corresponds to over 2 instructions/cycle and at least one AVX operation every clock, with a few instances of dual-issue AVX in order to finish in the measured time span.
> > >
> > > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1t756vw/2019_day_8_in_review_space_image_format/ole48cp/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ole48cp)</sub>
> > >
> > > > **[deleted]** · May 13, 2026, 07:52 UTC
> > > >
> > > > *[removed]*
> > > >
> > > > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1t756vw/2019_day_8_in_review_space_image_format/oliyuvg/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oliyuvg)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · May 8, 2026, 12:17 UTC

I'm wondering whether there are any gains to be had by processing things in parallel. One frame can be represented in 5 u64, with 2 bits per cell.  If you map transparent '2' to 00, black '0' to 10, and white '1' to 01 (perhaps with a function decode\_25\_bytes that outputs a 50-bit value by computing ((ch\^(\~ch<<1))&3)<&lt;offset per ch), and have MASK=0x555...55, then iterating forward through the image can be done with `rows[i] |= ~(((rows[i] | (rows[i]>>1))&MASK)*3)&decode_25_bytes()`.

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1t756vw/2019_day_8_in_review_space_image_format/okmivv6/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_okmivv6)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · May 10, 2026, 18:04 UTC

I just took a look at my own Rust code, it ran in 28 us on the Surface without any SIMD/bitmap style optimizations, just a display\[\] of 25x6 bytes and code which processed the input in page-sized chunks.

150 cells with two bits each is 300 bits so as [u/e\_blake](https://www.reddit.com/user/e_blake/) mentioned it fits easily in 5x64=320 bits, but I wonder if it would be better to use two pages of 150 bits each since those would fit directly in a AVX register, the second of which would be the transparent signal, so a new input would be masked by that layer with a simple bitwise AND.

The most expensive part would be the conversion/packing of 150 input bytes into 2 times 150 bits, as soon as we have that the masking is easy and digit counting also doable with popcount() after OR'ing together the two layers: All bits will be set except those that contained '0'.

Bytes to bits is most easily done in 32-byte chunks, compare with '2222...22' to get a byte mask, followed by the all the top bits packed into a 32-bit register.

Similar for the '1' bytes to set the first bit plane.

BTW, I've considered doing the 5-plane flattening in 32-byte chunks but that makes the '0' counting a bit harder.

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1t756vw/2019_day_8_in_review_space_image_format/ol1brub/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ol1brub)</sub>

> **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · May 11, 2026, 06:54 UTC
>
> Some more thinking overnight have persuaded me that using two separate bit planes is absolutely the way to go:
> The first contains the 0/1 black/white pixel while the second is the transparency mask.
> Shifting all input bytes up by 5 moves the 2s into the top where they can be extracted in parallel, followed by another shl to get the 1s.
> Flattening also becomes easier this way:
>
>
> one, two are the display bit planes, o,t the new layer to be added.
>
>
> one = (two & o) | (~two & one);
> two = two & t;
>
>
> Counting zeros is most easily done by counting bits in the one plane then subtracting this count from 150.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1t756vw/2019_day_8_in_review_space_image_format/ol4uzgp/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ol4uzgp)</sub>
>
> > **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · May 11, 2026, 09:56 UTC
> >
> > Even better:
> > one |= two & o;
> > two &= t;
> >
> > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1t756vw/2019_day_8_in_review_space_image_format/ol5fd81/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ol5fd81)</sub>
