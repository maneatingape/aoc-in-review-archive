# \[2022 Day 25\] In  Review (Full of Hot Air)

`Other`

Extraction is going to be hot air balloon, and to get them to fly requires heating the fuel with "Bob" the anthropomorphized (with a pair of googly eyes) fuel heating machine.  And in order to do that, we need to sum the requirements, which are in balanced quinary (aka SNAFU numbers).  More on balanced numbers (albeit ternary) can be found here:

https://en.wikipedia.org/wiki/Balanced_ternary

And so the input is a list of balanced quinary numbers, one per line, with - and = for the negative digits.  All the numbers in the input start with a 1 or 2, which means they're all positive, and so add to a positive value.  This makes the problem easier.

My initial solution in Perl didn't use any outside requirements.  I did the base conversions myself, and so I did it directly from and to balanced quinary (with the summing done with the regular `+`).  Of course, with everything being positive, and bringing in base conversion from the `ntheory` module, it can be done with shifting of the values by half the power (and back):

    my $sum = 0;
    while (<>) {
        chomp;
        tr/=\0550-2/0-4/;
        $sum += fromdigits( $_, 5 ) - floor( 5 ** (length $_) / 2 );
    }

    my $part1 = todigitstring( $sum + floor( (5 ** ceil(log($sum) / log(5))) / 2), 5 );
    $part1 =~ tr/0-4/=\0550-2/;

    print "Part 1: $part1\n";

This only works because everything is +'ve, though.

However, my initial Smalltalk solution does do negatives... it can handle cases like:

    -1
    =0

Which is `-21`.  You can also test that with `10-1 + 10=0 - 2000` with a solution that only handles positives.

And the way it does that, is by subclassing Array for SnafuNumbers.  So they're treated as arrays of digits, and I do the addition digit by digit handling the  carries:

    + other [
        | res val |
        res := SnafuNumber new: maxDigits + 1 withAll: 0.  " +1 to catch overflow "
        (1 to: maxDigits) do: [ :i |
            val := (self at: i) + (other at: i) + (res at: i).

            " do appropriate carry, if needed "
            (val abs > 2) ifTrue: [
                res at: i+1 put: val sign.
                val := val - (5 * val sign).
            ].

            res at: i put: val.
        ].
        ^res
    ]

maxDigits is set to 32, and 5<sup>32</sup> is a 75-bit number, so that should be more than enough.

I also did a dc version, and in converting the input I went with an unusual order of `012=-`, because it makes for a cleaner tr command than `tr '=\055012` '0-4'`.

    tr '012=-' '0-4' <input | dc -f- -e'1d:t2d:t[=]3:t[-]4:t0[r0r1r[A~2+5%2-3Rd5*_4R*4R+_3Rd0<L]dsLx*++z1<M]dsMx[5~d_3R1-2/+d0<C]dsCx+[;tnz0<P]dsPx'

And so we come to the end of another solid year (and I see that this time I remembered to submit part 2 before reading the story).  This is the year where people using AI started to make some noise, but it was not a big thing yet.

⇧ **5** ⇩ (86% upvoted) · 💬 **5** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1vxqwqc/2022_day_25_in_review_full_of_hot_air/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1vxqwqc>

---

**💬 Comments** (5 archived) · Sort by: **Top**

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Aug 25, 2026, 12:23 UTC

Just for completeness: By moving the SNAFU decoding into the byte reading loop I dropped the processing time down to 610 ns, while generating the full byte lookup table at runtime:

    pub fn process(inp:&[u8]) -> (i64,String)
    {
        let mut part1 = 0;
        let mut value:[i8;256] = [0;256];
        value[b'-' as usize] = -1;
        value[b'1' as usize] = 1;
        value[b'2' as usize] = 2;
        value[b'=' as usize] = -2;
        let mut n = 0;
        for i in 0..inp.len() {
            if inp[i] == b'\n' {
                part1 += n;
                n = 0;
                continue;
            }
            n = n*BASE + (value[inp[i] as usize] as i64);
        }
        part1 += n;
        (part1,tobase(part1))
    }

I verified in Godbolt that by having a full 256-byte lookup table, rustc understood that table overruns are impossible, so it generated almost exactly the same code as I would have written myself, using MOVZX and MOVSX to load and zero/sign-extend the byte values.

    .LBB0_10:
            xor     ecx, ecx
    .LBB0_11:
            movzx   edi, byte ptr [rsi + rax]
            cmp     rdi, 10
            je      .LBB0_12
            inc     rax
            lea     r8, [rcx + 4*rcx]
            movsx   rcx, byte ptr [rsp + rdi + 80]
            add     rcx, r8
            cmp     rax, rdx
            jb      .LBB0_11
            jmp     .LBB0_2
    .LBB0_12:
            add     rbp, rcx
            inc     rax
            cmp     rax, rdx
            jb      .LBB0_10
    .LBB0_1:
            xor     ecx, ecx
    .LBB0_2:
            add     rbp, rcx

<sub>⇧ **5** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1vxqwqc/2022_day_25_in_review_full_of_hot_air/p5sfj77/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p5sfj77)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Aug 25, 2026, 07:46 UTC

This is the day I picked for myself during our January AoC Tech Talk:

Not because it was particularly hard, but because it ties directly into the 1994 Pentium FDIV bug!

The divisor in all x86 CPUs up to the 486 had used a single bit/iteration algorithm, but for the Pentium Intel had doubled the speed by generating two bits/iteration (clock cycle).

It works by taking the top bits of the divisor and the top bits from the current remainder, using that as in index into a lookup table which can return -2,-1,0,1,2. Since there are 5 possible lookup values this provides sufficient redundancy compared to the 4 values needed for two bits, so that when a lookup value is slightly wrong it will be corrected in the following iterations!

This algorithm is named SRT after the inventors.

The actual bug was an error in the lookup table where 5 entries were missing, our software fix was based on two very smart guys (Tim Coe who designed FPUs for a living, and who reverse engineered the actual bug mechanism, and Peter Tang who had designed all the transcendental functions in the FPU) being able to prove that only when the divisor started with one of 5 combinations in the top 10 bits, could those missing table entries ever be accessed.

My software workaround inspected those 10 bits, using a 128-byte bitmap. If found, we switched the FPU from 64 to 80-bit mode, multiplied both divisor and dividend by 15/16 (which was exact due to the 80-bit range), switched back to 64-bit mode and did the FDIV.

This added less than 10 cycles for 1019 out of 1024 divisors, about 40 for the buggy ones. In reality, since FDIVs are quite rare in optimized sw, the actual slowdown was negligible.

PS. My Rust code runs in nanoseconds even on my slow Surface.

<sub>⇧ **4** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1vxqwqc/2022_day_25_in_review_full_of_hot_air/p5rda6r/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p5rda6r)</sub>

---

**[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Aug 25, 2026, 09:04 UTC

I took the approach of converting the snafu numbers to integers, performing the addition and then back to snafu. And for some reason I decided that I needed to support negative numbers in my solution, not sure why.

The only algorithm I could come up with at the time for converting integers back to snafu numbers worked for positive integers only, but thankfully snafu numbers have a really neat property: negating them is just a character for character swap ('=' <-> '2' and '-' <-> '1'). So my conversion routine ended up with a wrapper that included:

    ...
    if (number < 0)
    {
        return NegateSnafu(ToSnafuAbs(-number));
    }
    ...

2022 was my first year taking part in tandem with a friend who suggested it, and I'm pleased that I managed to get a clean sweep. Some of my solutions were as ugly as heck and the runtimes weren't anything to write home about, but it was really nice to be able to sit down and throw some code together without any of the usual constraints for production-ready code. Malformed input? Not going to happen, don't worry about it! Raising user-readable error messages and recovery mechanisms if something comes in that's unsolvable? Won't happen! It's the programming equivalent of going outside for a walk on a cool and windy day to blow the cobwebs away.

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1vxqwqc/2022_day_25_in_review_full_of_hot_air/p5rmdpj/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p5rmdpj)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Aug 25, 2026, 10:36 UTC

I loved this one. Especially since the input has SNAFU numbers larger than 32 bits, which meant my m4 solution could not simply convert to decimal, add, then convert back to SNAFU. So instead, I got my star by solving without any explicit math, by [open- coding a lookup table](https://www.reddit.com/r/adventofcode/comments/zvduql/2022_day_25m4_solution_without_doing_any_addition/) per pair of input bytes and carry-in.

I then later golfed that down to 230 bytes, by using eval with / and % instead of lookup tables, but still generating SNAFU a digit at a time with no intermediate decimal.

define(_,`ifelse($#,4,`_($1,$2,$4($3/5))$4($3%5+3)',$2$3,'define(l,`substr(`
    '$*,len($1))')`,$1,$3,,`_(_($@,2),',$1$3,2,$2,`_(l($1,0),l($2,0),($3+l(5$1)
    +l(5$2)),eval)')')translit(_(,translit(include(I),--=l,4(4-A3))),43-7,-=/-2)

I also golfed a C program to 239 bytes:

    #include<stdio.h>
    char*q,a[75],*p=a,d;int main(void){for(q=p+50;q-p;*p++=5)++*q--;for(;~scanf(
    "%s",q=a+50);){for(p=a+25;d=*q;*q++=d>2?d-2:-d)d=d%9%6;for(++d;q--,p---a;
    d/=5)d+=*p+*q,*p=d%5+3;}for(;*++p;d||putchar("=-012"[*p-3]))d&=*p<6;}

Here, I was really pleased to discover `d%9%6` as a way to distinguish SNAFU digits from ASCII into a value I could work with.

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1vxqwqc/2022_day_25_in_review_full_of_hot_air/p5ry0ol/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p5ry0ol)</sub>

> **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Aug 25, 2026, 18:01 UTC
>
> A different approach got the C version down to 163 bytes:
>
>     #include<stdio.h>
>     long s,d,c;int main(){for(;~(c=getchar());)d=c<40?s+=d,0:d*5+")* ' &("[c%7]-40;
>     for(;s;s=c/5)d=d*5+(c=s+2)%5;for(;d;d/=5)putchar("=-012"[d%5]);}
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1vxqwqc/2022_day_25_in_review_full_of_hot_air/p5ukaqa/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p5ukaqa)</sub>
