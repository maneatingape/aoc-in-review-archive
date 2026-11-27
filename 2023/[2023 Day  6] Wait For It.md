# \[2023 Day 6\] In Review (Wait For It)

`Other`

The ferry brings us to the location of a large pile of sand, that's most notable by its absence.  Fortunately, we see a poster for boat races that will get us a trip to Desert Island, where that sand must come from.

The boat races involve a time and a distance to beat.  The input only has 4 of them, but the data is in columns to make up some complexity for the fact that there's an unusually low number of cases.  Which gets even lower for part 2 when the numbers get concatenated (due to misreading the kerning).

I remember doing the math for the discrete physics, and submitting part 1 and then part 2, only to discover afterwards that my solution actually failed the test case for part 1.  I'm not sure if that's because I did a (now lost) brute force script for part 1, or because I just quickly eyeballed the case results and missed the mistake.  This is another one where the test covers more than the input.

The physics for this one is pretty basic.  You have t seconds, you get to hold and charge for x, and then the boat moves at speed x for t - x seconds.  And that needs to be greater than a distance d.  So,

    |--|------|      dist(x) = x * (t - x) = xt - x^2 > d
    0  x      t

So we get critical points at:

   x = t ± sqrt( t<sup>2</sup> - 4d )
       --------------------
                2

And the answer we want is the number of integers between the two roots.  So for my initial solution, I took the floor of the upper, ceiling of the lower, and calculated the size of the range:

    my $upper = floor(($t + sqrt( $t*$t - 4*$d )) / 2);
    my $lower = ceil (($t - sqrt( $t*$t - 4*$d )) / 2);

    return ($upper - $lower + 1);

Observant people will notice the bug (that I've previously mentioned) is there in this.  If the discriminant is a perfect square, the roots are on integers and you will include them... but we don't want to tie.  And so the third test of (time = 30, distance = 200) will return 11, when it should return 9.  To fix that, I added `$d++` before this, to bump the requirement to the next possible value.  None of the values in my input test this though.  So it was a bug I did not notice until after, when by chance, I tried the test case again.

Of course, that was the simple approach, because getting the answer directly from the roots is a bit more complicated.  I can't recall if I thought of trying that first, but I did look at it after and work out the adjustment.  Basically, for that, if we take the roots to be x0 and x1 (with x1 > x0):

    x1 - x0 = (t+sqrt(discrim)) / 2 - (t-sqrt(discrim)) / 2
            = t/2 - t/2 + sqrt(discrim)/2 - -sqrt(discrim)/2
            = sqrt(discrim)

But we need the number of integers in that size of range, but the range center depends on if the time is even or odd:

   |   |   |   |   |   |   |  Integers (t is even) (5)
     |   |   |   |   |   |    Integers (t is odd)  (6)
    |----------|----------|
   x0         t/2         x1

And additionally, if we truncate the difference to an integer, it depends if that ends up even or odd as to whether we're including or excluding one.  And so the factor to adjust ends up being an XNOR.

    my $len = int(sqrt( $t*$t - 4*($d+1) ));
    return ($len + ($t + $len + 1) % 2);

Coded this way with arithmetic, because this was about getting a tight dc solution:

    tr -dc '[0-9\n]' <input | dc -f- -e'1+4*rdd*4R-vd3R+1+2%+p'

To get this to do part 1, took a bit to handle the column reading:

    tr -dc '[0-9 \n]' <input | dc -f- -e'[1+4*rdd*3R-vd3R+1+2%+]sCz2/[d3Rr:n1-d0<L]dsLx1+[z1-;n3RrlCx*z1<L]dsLxp'

So it was another "good dog" day.  The most memorable thing about these days for me though, was that it emphasized that I really needed to always check the tests to make sure those weren't being broken and it made me expand the framework beyond being bare bones.  This is the year where I added sections so that all available tests get tested all the time (without relying on eyeballing and memory)... as well as a special script for "line tests", for making tests that test individual cases.  Stuff I had thought about adding before, but now considered important.

⇧ **5** ⇩ (86% upvoted) · 💬 **8** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1w8oaya/2023_day_6_in_review_wait_for_it/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1w8oaya>

---

**💬 Comments** (9 archived; Reddit counted 8) · Sort by: **Top**

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Sep 6, 2026, 07:23 UTC

Originally my part1 Perl solution was brute force, then I started to implement a binary search for part2 before realizing that this was a classic secondary-school level quadratic equation. I used floor() on the low and ceil on the high, then iterated both towards the middle until both ends satisfied the (total\_time-time)\*time > dist requirement. This ran in about 100 us, including reading the input file.

My Rust code might be the fastest clean solution I have ever written, without reverse engineering the input to turn it into a const expression: 92 ns on Acer, almost twice (176) on Surface.

I also ran "cargo bench year2023::day0\[1..6\]" to compare against [u/maneatingape](https://www.reddit.com/user/maneatingape/) for the 6 first days this year since his github page as usual claims 1 us for anything faster than that, and got about 250 ns on my Acer.

The main optimization I made was to parse part1 and part2 at the same time, no separate concatenation step:

    pub fn process(inp:&String)->(usize, usize)
    {
        let input = inp.as_bytes();
        let mut i = 9; // Skip Time: prefix
        let mut times:Vec<usize> = Vec::new();
        let mut time2 = 0;
        loop {
            while input[i] == b' ' { i += 1; }
            let mut n = (input[i] - b'0') as usize; i += 1;
            time2 = time2 * 10 + n;
            while input[i] >= b'0' && input[i] <= b'9' {
                let d = (input[i] - b'0') as usize;
                n = n * 10 + d;
                time2 = time2 * 10 + d;
                i += 1;
            }
            times.push(n);
            if input[i] == b'\n' {break;}
            i += 1;
        }
        let mut distances:Vec<usize> = Vec::new();
        let mut distance2 = 0;
        i += 10; // Skip "\nDistance:"
        loop {
            while input[i] < b'0' { i += 1; }
            let mut n = (input[i] - b'0') as usize; i += 1;
            distance2 = distance2 * 10 + n;
            while input[i] >= b'0' && input[i] <= b'9' {
                let d = (input[i] - b'0') as usize;
                n = n * 10 + d;
                distance2 = distance2 * 10 + d;
                i += 1;
            }
            distances.push(n);
            if input[i] == b'\n' {break;}
            i += 1;
        }
        let mut part1 = 1;
        for j in 0..times.len() {
            let w = ways_to_win(times[j], distances[j]);
            part1 *= w;
        }
        let part2 = ways_to_win(time2, distance2);
        return (part1, part2);
    }

  

<sub>⇧ **4** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1w8oaya/2023_day_6_in_review_wait_for_it/p84byzm/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p84byzm)</sub>

---

**[u/ednl](https://www.reddit.com/user/ednl/)** · Sep 6, 2026, 09:56 UTC

Was this the ascii graphic?

    |   |   |   |   |   |   |  Integers (t is even) (5)
      |   |   |   |   |   |    Integers (t is odd)  (6)
    |-----------|-----------|
    x0         t/2          x1

Strange timing result: my 3.2 GHz Core i5 (4570 Haswell) is a lot slower at 253 ns than my 2.4 GHz RPi5 at 190 ns. The M4 only takes 59 ns thanks to *very* specific parsing and [/u/musifter](https://www.reddit.com/user/musifter/) 's XNOR solution:

    uint64_t ways2win(const uint64_t t, const uint64_t d)
    {
        const uint64_t w = sqrt(t * t - 4 * (d + 1));
        return w + ((t + w + 1) & 1);
    }
    
    uint64_t t2 = 0, d2 = 0;  // part 2
    const char *c = input + 13;  // skip to t[0] (eqv. of "Distance:" +3 space, +1 = length diff of t[0] and d[0])
    for (int i = 0; i < RACES; c += 5, ++i)  // skip 5 spaces between times
        t2 = t2 * 100 + (t[i] = parseint(&c));  // assume 10 <= t[1..] < 100
    c += 8;  // skip "\nDistance:" -5 +3
    for (int i = 0; i < RACES; c += 3, ++i)  // skip 3 spaces between distances
        d2 = d2 * 10000 + (d[i] = parseint(&c));  // assume 1000 <= d[1..] < 10000
    
    unsigned part1 = 1;
    for (int i = 0; i < RACES; ++i)
        part1 *= ways2win(t[i], d[i]);
    printf("%u %"PRIu64"\n", part1, ways2win(t2, d2));

https://github.com/ednl/adventofcode/blob/main/2023/06.c

<sub>⇧ **4** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1w8oaya/2023_day_6_in_review_wait_for_it/p84tvxz/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p84tvxz)</sub>

> **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Sep 6, 2026, 13:11 UTC
>
> I just did a bike ride around the island,  while doing so I realized that by increasing the distance required to the minimum for a win (dist+1) it would be possible to skip my two test/increment loops, but now I see that you guys have already done so. :-)
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1w8oaya/2023_day_6_in_review_wait_for_it/p85lt7v/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p85lt7v)</sub>

> **[u/ednl](https://www.reddit.com/user/ednl/)** · Sep 6, 2026, 10:00 UTC
>
> Oh, I guess technically that's UB because I update `c` after each number parse, so the last one points outside the array (but I don't do anything with it). To fix, update before.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1w8oaya/2023_day_6_in_review_wait_for_it/p84u93x/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p84u93x)</sub>

> **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Sep 6, 2026, 16:57 UTC
>
> The ASCII graphic is from my notes on figuring out when I needed to add the 1 to fix things.  Basically, the two roots are t/2 ± sqrt( discrim ) by the quadratic formula, which means that they're centered on t/2.  Which will be an integer if t is even, and aligned on the halves if odd.  The integer solutions will be symmetric, but if there's one exactly in the middle that doesn't have a pair and things are odd not even.  Which is one of the problems.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1w8oaya/2023_day_6_in_review_wait_for_it/p86y3ux/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p86y3ux)</sub>
>
> > **[u/ednl](https://www.reddit.com/user/ednl/)** · Sep 6, 2026, 17:13 UTC
> >
> > Ok yes, but did I "draw" it correctly? Maybe the issue is only on Old Reddit and not new/mobile but for me in the post it's all on one line without fixed-width formatting.
> >
> > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1w8oaya/2023_day_6_in_review_wait_for_it/p871sln/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p871sln)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Sep 6, 2026, 11:47 UTC

https://www.reddit.com/r/adventofcode/comments/18tsxca/2023_days_6_and_24_both_parts_any_how_far_and/ explores the relativistic speeds involved, and maybe explains how Santa's sleigh travels so far in one night if it uses the same technology as these boats.

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1w8oaya/2023_day_6_in_review_wait_for_it/p8584yh/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p8584yh)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Sep 6, 2026, 11:20 UTC

My git commits mentioned I solved this by spreadsheet for both stars, before writing any code. I quickly figured out the quadratic formula, but the harder problem is m4 lacks a square root function, and I did not feel like implementing one in by bigint library. So I settled on doing a binary search instead (only one binary search from the midpoint time back to 0 needed; the other root is the same delta from the midpoint as the first but in the other direction). Still a fast day - despite having to drag in my 64-bit library for part 2, there were few enough total adds, multiplies, and divide-by-2 actions to get the result in under 50ms.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1w8oaya/2023_day_6_in_review_wait_for_it/p854c8w/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p854c8w)</sub>

> **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Sep 10, 2026, 20:56 UTC
>
> Although m4 doesn't have a sqrt function, bc does. so I created this 190-byte golf hybrid, hard-coded to valid input files but not the example, and dependent on GNU m4's translit ranges:
>
>     define(s,$0yscmd(bc<<<"_($1,$5)*_($2,$6)*_($3,$7)*_($4,$8)
>     _($1$2$3$4,$5$6$7$8)"))define(_,((q=sqrt($1*$1-4*($2+1)))+!($1+q)%2))s(
>     translit(`CD,JK,QR,XY,ghi,mnop,tuvw,{|}~',6-~,include(I)))
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1w8oaya/2023_day_6_in_review_wait_for_it/p911yp4/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p911yp4)</sub>
