# \[2022 Day 4\] In Review (Camp Cleanup)

`Other`

In order to unload the ships, we've created a cleaning detail to clear sections for the supplies.  This consists of lists of ranges of section IDs in pairs.  And our task is to find the overlap between those pairs.  For part 1, we want those where one range is a subset of the other, and for part 2, we want any that intersect.

And so we have a simple range problem.  The usual intersection of ranges (max of the starts, min of the ends) is actually overkill because we just need to know the existence, and that's easily done with some simple boolean tests on the end points.  And for my initial Perl I didn't even try to be optimal.  Because I already had ideas at that point about how to do this in dc, and knew I'd be going further than just reducing a little redundancy on the checks.

And the result was this:

    tr -s ',-' ' ' <input | dc -f- -e '0[_5R3R-_3Rr-*1-d.1+/+z1<L]dsLxp'
    tr -s ',-' ' ' <input | dc -f- -e '0[_5R4R-_3Rr-*1-d.1+/+z1<L]dsLxp'

Of course, I needed to first reduce things to just the 4 numbers.  But after that, it is one of favourite solutions.  Note that the difference between part 1 and part 2 is a single number... a 3 turns into a 4.  And the `R` tells you that what's changed is size of the stack rotation on the coordinates.

How does it work?  Well the C version would look like this:

    while (scanf( "%d-%d,%d-%d", &as, &ae, &bs, &be ) == 4) {
        part1 += ((bs - as) * (be - ae) <= 0);
        part2 += ((be - as) * (bs - ae) <= 0);
    }

Nice arithmetic based logic.  Because dc doesn't have boolean stuff like an XOR operator.  It does have branching, but that would be a mess.

The idea is that for part 1 we're looking for situations like this:

    as----------ae          as---ae
        bs--be          bs-----------be

Subtraction is the compare operator with the result stored in the sign... which for part 1 we're looking for the direction of bs-as to be different than be-ae.  If they're the same, you get things like this:

    as-------ae              as------ae        as-----ae
        bs-------be       bs------be                       bs----be

So we want XOR (true if different directions, false if same), and multiplication does that with signs.  We do need to consider 0 values... which  a quick check shows are also always valid (and so not a problem):

    as--------ae    as-----ae
        bs----be    bs----------be

For part 2, we also need those intersecting cases above to count.  And the way we can get that is by looking at the directions for be-as and bs-ae (ie comparing crossed ends... much like how "max of starts, min of ends" works).  As things get pulled apart, when the ranges stop overlapping, the directions start being the same way.  So again, the answer is we want them different, and 0 is valid.   Because if there's a 0 that's really direct evidence that you have a value in both.  And one will do, like this:

    as------ae
            bs-------be

And so this is the core of the dc solution, little stack manipulation, subtract/subtract/multiply, and finally `1-d.1+/` (which turns the top into 1 or 0 based on if it's non-positive).  It's about as elegant as you can get.

⇧ **5** ⇩ (100% upvoted) · 💬 **3** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1vf0oda/2022_day_4_in_review_camp_cleanup/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1vf0oda>

---

**💬 Comments** (3 archived) · Sort by: **Top**

---

**[u/ednl](https://www.reddit.com/user/ednl/)** · Aug 4, 2026, 09:11 UTC

I got the biggest speedup from simply taking byte values instead of converting from ASCII to decimal, because only the relative values are important. The order of operations in this function looks awkward with a temporary value before returning it unchanged, because I also want to update the string pointer inside the function. But I think the compiler doesn't mind and figured out that the value can go directly into the return value. I haven't checked the assembly.

    // One- or two-digit numbers, only interested in relative values
    static int parseint(const char **s)
    {
        int x;
        if (*(*s + 1) >= '0') {  // two digits? (most prevalent)
            x = **s << 8 | *(*s + 1);  // manual ordering
            *s += 3;
        } else {
            x = **s;
            *s += 2;
        }
        return x;
    }

I tried the nifty arithmetic from the post but it was very slightly slower than what I had, 0.2 µs or so:

    part1 += (a >= c && b <= d) || (a <= c && b >= d);  // fully contained
    part2 += a <= d && b >= c;  // overlap

Program without reading from disk runs in 2.7 µs on an M4, 4.3 µs on a Pi5 https://github.com/ednl/adventofcode/blob/main/2022/04.c

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1vf0oda/2022_day_4_in_review_camp_cleanup/p1m5zju/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p1m5zju)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Aug 4, 2026, 12:46 UTC

This one is indeed very short. My golfed C weighs in at 141 bytes (it turns out that `as<=be&bs<=ae` is slightly shorter than `(be-as)*(bs-ae)<=0`). I also shaved a byte by using "a-b" as my unambiguous visual output separating the two parts by tracking b as a negative, rather than "%d %d" with b positive. As shown here, I use the inputs as negative numbers, but it was no shorter to use "%i-%i,%i-%i" for positive numbers with two fewer `-` in the computation of b.

    #include<stdio.h>
    int a,b,c,d,e,f;int main(void){for(;~scanf("%i%i,%i%i",&c,&d,&e,&f);
    a+=(c-e)*(d-f)>=0)b-=c<=-f&e<=-d;printf("%d%d",a,b);}

My m4 solution is similarly short, at 116 bytes.

    eval(translit(_(,include(I)),-
    ,`,)'define(_,`ifelse($2,,`)eval(',`+(($2-$4)*($3-$5)<=0
    )_(-!($4>$3|$5<$2)')$1,')))

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1vf0oda/2022_day_4_in_review_camp_cleanup/p1n2ev7/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p1n2ev7)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Aug 4, 2026, 19:37 UTC

I solved this one with a brute force Perl program which did not try to be clever about the signs of overlaps, just a plain list of the four possible valid situations:

    foreach (<F>) {
        chomp;
        my ($f, $s) = split(/,/);
        my @f = split(/-/,$f);
        my @s = split(/-/,$s);
        if ($f[0] <= $s[0] && $f[1] >= $s[1]) { $part1++; }
        elsif ($f[0] >= $s[0] && $f[1] <= $s[1]) { $part1++; }
        elsif ($f[0] <= $s[0] && $f[1] >= $s[0]) { $part2++; }
        elsif ($f[0] <= $s[1] && $f[1] >= $s[1]) { $part2++; }
    }

In a compiled C or Rust solution, I'm pretty confident that the parsing will take longer than the actual counting logic, right?

The Perl above ran in 2 ms.

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1vf0oda/2022_day_4_in_review_camp_cleanup/p1pp554/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p1pp554)</sub>
