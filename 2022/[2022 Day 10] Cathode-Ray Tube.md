# \[2022 Day 10\] In Review (Cathode-Ray Tube)

`Other`

Having plunged into the river and separated from the rest of the expedition, we pull out our communication device to find it in need of repair again.  This time we need to work on the clock circuit for the display.

And so we get what's marginally an assembly problem.  Two instructions, one of which is `noop`, and the other is `addx`.  For part 1 we want to collect the values at times 20 mod 40.  For part 2, we use the timing of the values with the raster beam to produce an image.

For my initial solution I just parsed the input as text and added a noop for the extra cycle that addx took.  But in doing that, and thinking about how to do this in dc (I do like to do these ASCII art problems in dc), it immediately became apparent how to turn the opcodes into numbers that dc can parse.  Namely, `noop` has one word and takes one cycle, `addx V` has two words and takes two cycles... so just turning all the opcodes into 0s provides the correct timing when we just treat the result as a list of 1-cycle adds to the register.  In Perl, that looks like:

    foreach (map {tr/a-z/0/; split} <>) {
        $display .= (abs($regX - $time % 40) <= 1) ? '#' : ' ';
        $part1 += $time * $regX  if (++$time % 40 == 20);
        $regX  += $_;
    }

And for dc I did this:

    tac input | tr -s -- '-a-z' '_0' | dc -f- -e '[d3Rd3R*ls+ssr]sS1d[1+d40%20=Sr3R+rz2<L]dsLxlsp'

    tac input | tr -s -- '-a-z' '_0' | dc -f- -e '[AP]sR[d3Rd3R*ls+ssr]sS33P1d[d40%d0=R3Rd3R-d*v2r-d.1-/32+Pr1+d40%20=Sr3R+rz2<L]dsLxlsp'

So it wasn't a typical assembly/VM machine problem, but still quite fun.

⇧ **3** ⇩ (100% upvoted) · 💬 **6** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1vkbq89/2022_day_10_in_review_cathoderay_tube/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1vkbq89>

---

**💬 Comments** (7 archived; Reddit counted 6) · Sort by: **Top**

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Aug 10, 2026, 10:56 UTC

This one is nice for golfing. I got a C version that displays the grid in 220 bytes:

    #include<stdio.h>
    #include<stdlib.h>
    int a,c,d,e=1;char*q,b[253],*p=b;int main(void){for(q=6+b;~(
    *++p=getchar());*b=*q=10)e+=*p<40?q+=!(c=d%40),a+=++d*e*!(c-
    19),c-=e,*q++="#."[c*c>1],atoi(p=b):0;printf("%d%s",a,b+6);}

And one that does OCR on the grid to display letters in 288 bytes with help from the megathread for a nice golfed OCR:

    #include<stdio.h>
    #include<stdlib.h>
    int a,c,d,e=1,x[8];char*p,b[5];int main(void){for(p=b;~(*p=getchar());)
    e+=*p<40?c=d%40,a+=-~d*e*!(c-19),x[c/5]+=((c-e)*(c-e)<2)<<d++%5*2,
    atoi(p=b):!p++;for(c=!printf("%d ",a);c<8;)putchar(
    "X L  J  G K IAHS  E   F       Y   RZOUB C P"[x[c++]%44]);}

I also squeezed m4 to 185 bytes, one of the rare solutions where m4wrap actually saved me bytes (but GNU m4 specific, where m4wrap is LIFO unlike BSD m4 where it is FIFO):

    eval(define(_,`ifelse($3,,,`+$1*($2)*!($1%40-20)_(-~$1,$2+shift(shift(
    $@)))m4wrap(substr(@.
    ,eval(($2-~- $1%40)**2>1),eval(1+!($1%40))))')')_(1,1,translit(include(i),px
     a-o,`00,,')))

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1vkbq89/2022_day_10_in_review_cathoderay_tube/p2t8vsr/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p2t8vsr)</sub>

> **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Aug 11, 2026, 15:14 UTC
>
> With a bit more effort, I reduced my m4 solution to 164 bytes (167 for BSD m4, by `sed 's/a-x/adnopx/'`). Runtime is now slower at 50ms instead of the earlier 25ms, thanks to carrying longer accumulators around.
>
>     eval(translit(_(1,1,,0,include(I)-),define(_,`ifelse($5,-,`)
>     $3',`$1*$2*!($4-19)_(-~$1,($5+$2),$3substr(@.
>     ,eval(1<($4-$2)**2),eval(1+$4/39)),$1%40,')')
>      a-x,`))')
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1vkbq89/2022_day_10_in_review_cathoderay_tube/p31weiy/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p31weiy)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Aug 10, 2026, 20:58 UTC

[u/ednl](https://www.reddit.com/user/ednl/) As noted, I don't have a fast DIV, so I used my normal approach which is to start with the first target count (20), then each time I find it, add 40. I am going to check if only looking for numbers is faster, currently my Rust code runs in 900 ns, with a very clean & understandable direct translation of the original Perl code (which needs a full millisecond).

I have not verified that x will always be positive, so I'm using i64 variables instead of usize/u64/u32:

Unsigned values allow range testing with a single branch: Instead of

if p >= low && p <= high {}

you can write

if p-low <= (high-low) {}

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1vkbq89/2022_day_10_in_review_cathoderay_tube/p2wufzr/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p2wufzr)</sub>

> **[u/ednl](https://www.reddit.com/user/ednl/)** · Aug 11, 2026, 02:08 UTC
>
> I don't know if you can skip that, depends on your output formatting. I kept it out of the loop but I do add them: outside the loop.
>
> But where do you parse the input and update x? I include that in my timing.
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1vkbq89/2022_day_10_in_review_cathoderay_tube/p2yiopl/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p2yiopl)</sub>

> **[u/ednl](https://www.reddit.com/user/ednl/)** · Aug 11, 2026, 04:37 UTC
>
> Ok, I copied your implementation but I eliminated the `cursor` variable, I reused `cycle` for that (your `t`). This also means I overwrite the last space on each line with a newline, so lines don't have to be 41 but 40 long. Unfortunately the tick/cycle is 1-based so that requires some +1/-1 in the definition and printing of `tube` (your `screen`). It now runs in 0.26 µs on an M4! 0.44 on an M1, 1.03 on a Pi5.
>
> I also tried eliminating the `trip` variable (your `look`) by using `beam` to check for the midpoint. Seemed to me like that would be fewer instructions AND comparing to constants instead of variables, but for some reason it was consistently a little slower, about 10-15 ns. Apparently rearranging the code made some compiler optimisations impossible.
>
>     static char tube[WIDTH * HEIGHT + 1];  // +1 because cycle is 1-based
>     // [...]
>     int x = 1, cycle = 0, beam = 0, trip = MID, signal = 0;
>     memset(tube, ' ', sizeof tube);
>     for (const char *c = input; *c; ) {
>         cycle++;
>         if (cycle == trip) {  // midpoint?
>             signal += cycle * x;  // part 1
>             trip += WIDTH;
>         }
>         beam++;
>         if (beam - x >= 0 && beam - x < 3)  // beam hits 3px-wide sprite?
>             tube[cycle] = '#';
>         if (beam == WIDTH)
>             beam = 0;
>         switch (*c) {
>             case 'a': /* fall-through */
>             case 'n': c += 5;                 break;
>             case '-': c++; x -= parseint(&c); break;
>             default :      x += parseint(&c); break;
>         }
>     }
>     printf("%d\n", signal);  // 15020
>     tube[WIDTH] = tube[WIDTH * 2] = tube[WIDTH * 3] = tube[WIDTH * 4] = tube[WIDTH * 5] = tube[WIDTH * 6] = '\n';
>     fwrite(tube + 1, sizeof tube - 1, 1, stdout);  // EFUGLPAP
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1vkbq89/2022_day_10_in_review_cathoderay_tube/p2z6d1u/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p2z6d1u)</sub>

> **[u/ednl](https://www.reddit.com/user/ednl/)** · Aug 11, 2026, 13:41 UTC
>
> Ok, last reply here, I promise! I managed to eliminate my `trip` (your `look`) and replaced the `switch` with a faster `if` (by combining the 'a' and 'n' cases). It's also a bit shorter and no more need for the +1/-1 awkwardness. Although setting the newlines is now too long for one line so I broke that down. This code inside a 1000x timing loop now runs in 0.25 µs (M4), 0.41 µs (M1), 0.89 µs (Pi5). [/u/maneatingape](https://www.reddit.com/user/maneatingape/) your solution is already 2 µs and you don't go below 1 anyway, so I guess you probably want to keep your neater code. Source https://github.com/ednl/adventofcode/blob/main/2022/10.c
>
>     static char tube[WIDTH * HEIGHT];
>     // [...]
>     int x = 1, cycle = 0, beam = 0, signal = 0;
>     memset(tube, ' ', sizeof tube);
>     for (const char *c = input; *c; ) {
>         if ((unsigned)(++beam - x) < 3U)  // beam hits 3px-wide sprite?
>             tube[cycle] = '#';  // part 2
>         cycle++;
>         if (beam == MID)
>             signal += cycle * x;  // part 1
>         else if (beam == WIDTH)
>             beam = 0;
>         if (*c & 64)  // 'a' or 'n'
>             c += 5;  // skip opcode
>         else if (*c == '-') {  // negative int
>             c++;
>             x -= parseint(&c);
>          } else  // positive int
>             x += parseint(&c);
>     }
>     printf("%d\n", signal);
>     tube[WIDTH - 1]
>         = tube[WIDTH * 2 - 1]
>         = tube[WIDTH * 3 - 1]
>         = tube[WIDTH * 4 - 1]
>         = tube[WIDTH * 5 - 1]
>         = tube[WIDTH * 6 - 1]
>         = '\n';
>     fwrite(tube, sizeof tube, 1, stdout);
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1vkbq89/2022_day_10_in_review_cathoderay_tube/p31bodk/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p31bodk)</sub>

---

**[u/ednl](https://www.reddit.com/user/ednl/)** · Aug 10, 2026, 13:58 UTC

As a puzzle review; I thought it was interesting that, in order to combine parts 1 and 2 efficiently, I "had to" modify my part 1 code which updated the cycle *then* checked for mod=20. Feels a bit awkward now: first div, then inc, so check for mod=19.

I tried doing manual div/mod by counting to 40 then resetting to zero, but you still need the full cycle value for part 1 so then you have two counters simultaneously. Combined with the fact that div/mod is very fast on Apple Silicon as confirmed by [/u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/) means that using `div()` was faster over-all for me. I also tried setting spaces and adding newlines inside the loop as the beam goes, but again this was faster. This runs in 0.52 µs on an M4 and 1.72 µs on a Pi5:

    int x = 1, cycle = 0, signal = 0;
    memset(crt, ' ', sizeof crt);
    for (int i = 0; i < H; ++i)
        crt[i][W] = '\n';
    for (const char *c = input; *c; ) {
        const div_t pos = div(cycle++, 40);  // first div then inc
        if (pos.rem == M)  // value 19 means 20th cycle
            signal += cycle * x;
        if (abs(x - pos.rem) < 2)  // beam hits 3px wide sprite?
            crt[pos.quot][pos.rem] = '#';
        switch (*c) {
            case 'a': /* fall-through */
            case 'n': c += 5;                 break;
            case '-': c++; x -= parseint(&c); break;
            default :      x += parseint(&c); break;
        }
    }
    printf("%d\n", signal);  // 15020
    fwrite(crt, sizeof crt, 1, stdout);  // EFUGLPAP

where `parseint()` is an optimised custom function but `abs()` is just the library version, see https://github.com/ednl/adventofcode/blob/main/2022/10.c

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1vkbq89/2022_day_10_in_review_cathoderay_tube/p2u57ga/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p2u57ga)</sub>
