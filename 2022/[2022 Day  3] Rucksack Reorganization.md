# \[2022 Day 3\] In Review (Rucksack Reorganization)

`Other`

In preparation for the journey, we need to sort out the rucksacks.  First to find the accidental duplicate in one of the two compartments of each bag, and then to find the shared item between groups of three bags (which serves as the "badge" of the group).  So the same general task, which is to find the singleton intersection of sets.

The contents are represented with strings made up of letter characters.  For part 1 we need to find the letter that matches between the halves... and regex can do that easily, especially if we just insert a divider:

    substr( $_, length() / 2, 0, '#' );
    $part1 += index( $table, $1 ) if (m/(\w).*#.*\1/);

Where table is a string of "<sup>abc...XYZ".</sup>

For part 2, the divider can just be the new lines from the input... just append three lines together and do a multiline regex: `m/(\w).*\n.*\1.*\n.*\1/m`.

For Smalltalk, since this is an inherent set problem, I used Sets:

    comp1 := Set from: (sack first: sack size // 2).
    comp2 := Set from: (sack  last: sack size // 2).

    part1 := part1 + (comp1 & comp2) anyOne priority

Where `#priority` is an extension I added to return the "priority" value of a character.  And `#anyOne` here should be read as "only one".  For part 2, I did it with a stream to group the lines:

    sacks := ReadStream on: (stdin contents lines collect: #asSet).

    [sacks atEnd] whileFalse: [
        badge := (sacks next: 3) fold: [:a :b | a & b].
        part2 := part2 + badge anyOne priority
    ].

For C, I made these bit sets (since there's only 52 letters), choosing the bit order such that using "count of trailing zeros" is the priority, which is available as a built in with GCC, but I still coded my own:

    int pri = 63;

    // Binary search to find the number of trailing zeros.
    // This version assumes exactly one bit set.
    if (bit & 0x00000000ffffffff)  pri -= 32;
    if (bit & 0x0000ffff0000ffff)  pri -= 16;
    if (bit & 0x00ff00ff00ff00ff)  pri -=  8;
    if (bit & 0x0f0f0f0f0f0f0f0f)  pri -=  4;
    if (bit & 0x3333333333333333)  pri -=  2;
    if (bit & 0x5555555555555555)  pri -=  1;

And I also did a dc version (in January 2023), using `?`... not doing it on the day is probably because it would be inelegant without using that.  And I golfed them a little further today:

    perl -pe 's#(\w)#ord($1)." "#eg' input | dc -e '?[z2/[rd:h1-d0<L]dsLx[s.;hd0=L]dsLx32~r3-26*-l1+s10Shc?z0<M]dsMxl1p'

    perl -pe 's#(\w)#ord($1)." "#eg' input | dc -e '[rl2+s2Scc3Q]sP[d;c1+d3=Pr:c0]sI?[[32~r3-26*-d;cls=Is.z0<L]dsLxls1+3%ss?z0<M]dsMxl2p'

Basically, dc doesn't have the nice features or bit operations of the other languages, so we're using arrays to track what we've seen.  For part 1 here, I loop through the first half of a line setting h[val] to val... then a second loop for the second half, looking things up in the table until it comes back non-zero.  For part 2, I'm using a conditional increment... a letter count is only increased if the existing count is equal to the line number % 3.  So multiples of a letter are ignored, and if a count hits 3, we score it.

So I did manage to get some good variety out of this one.

⇧ **5** ⇩ (100% upvoted) · 💬 **6** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1ve4s0o/2022_day_3_in_review_rucksack_reorganization/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1ve4s0o>

---

**💬 Comments** (6 archived) · Sort by: **Top**

---

**[u/tobega](https://www.reddit.com/user/tobega/)** · Aug 3, 2026, 09:08 UTC

I thought this was a really fun problem.

For even more variety, this is a perfect use of the relational algebra divide operator [https://github.com/tobega/sql-code-camp/tree/main/session3](https://github.com/tobega/sql-code-camp/tree/main/session3)

I have that operator also in my Tailspin language [https://github.com/tobega/aoc2022/blob/main/day03/app.tt](https://github.com/tobega/aoc2022/blob/main/day03/app.tt)

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1ve4s0o/2022_day_3_in_review_rucksack_reorganization/p1eve6e/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p1eve6e)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Aug 3, 2026, 13:01 UTC

I had a blast getting this 370-byte C program to compile warning-free on 64-bit platforms:

    #include<stdio.h>
    #define f(g)s]|=1l<<(*g&31)+26*(*g<95),g++
    long a,b,s,d[6],e;char c[20000],*m,*n,*p,*q;void u(long*t){
    for(;e/=2;++*t);}int main(void){for(q=c+fread(m=n=p=c,1,2e4,stdin);q-m;)
    *n-10?*p-10?n+=(++p-m)&1:(d[f(m),d[1+f(n)):*p<11?m=n=++p,e=d[s]&d[s+1],
    u(&a),d[s]=d[s+1]=(s+=2)>5?e=(*d|d[1])&(d[2]|d[3])&(d[4]|d[5]),u(&b),
    s=0:0,p:p;printf("%ld %ld",a,b);}

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1ve4s0o/2022_day_3_in_review_rucksack_reorganization/p1fu44s/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p1fu44s)</sub>

> **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Aug 3, 2026, 15:04 UTC
>
> I also golfed my m4 solution to 311 bytes:
>
>     define(e,defin$0($@))e(o,a(E(y($1,0),y($1))))e(a,`+index(..bcd.fgh.jklmn.pqrst
>     vwx.z.BCD.FGH.JKLMN.PQRST.VWX.Z,substr($1,0,1))')eval(translit(u(,include(I)),.
>     ,()e(E,`translit($1A,$2A-z,$2_)')e(y,`substr($*,eval(len($1)/2))')e(u,`ifelse(
>     $2,,`) eval($1',$4,,`u($@,',`o($2)o($3)o($4)u($1a(E(E($2,$3),$4)),')')))
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1ve4s0o/2022_day_3_in_review_rucksack_reorganization/p1gkg9a/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p1gkg9a)</sub>
>
> > **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Aug 3, 2026, 16:09 UTC
> >
> > Yeah, this would definitely be at the point where steps were taken so that the input was less likely to be recognized as a language.  Trying to avoid auto-translation for people that have that on and were cutting and pasting the input from a browser.  
> >
> > I believe 2020 was the year when that was being a issue.  I say that because I remember checking my inputs every day just to see (I download them with a script normally) and getting Xhosa (which was a new one).  And sure enough, day 24 of 2020 (hexagonal grid walking) is still coming as Xhosa for me.
> >
> > The usual culprits also came up like Polish for day 6 (the questionnaires).   I remember back in University, one of my friends walked in and with a momentary glance at another friends screen said, "You can type in rot13?"... it was Polish.   Welsh was also a likely thing to register (for Wordle I typically use what I call the "Welsh opening" of "crwth").
> >
> > Still looking at 2020, I see that my day 19 input comes up as Somali.  And the translation is interesting... entire lines translated as things like "destroy your lungs", "bubbles, and you may be in the midst of your lungs", "your father", and "organize your training".
> >
> > <sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1ve4s0o/2022_day_3_in_review_rucksack_reorganization/p1gziwq/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p1gziwq)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Aug 3, 2026, 15:19 UTC

I did the beginning of 2022 in Perl only, then from day6 I added Rust.

For this one I took the very lazy way out by defining hashes containing the character codes present, then for every three lines I joined the three sets together.

Looking at the code, it really cries out for a 64-bit bitmask in Rust since that can contain all letter values after masking the letter with b &= 63;

It would be doable the same way in Perl, but since Perl numbers are f64 under the hood, with just 52 mantissa bits, bitmask ops would have required subtracting 65 from uppercase and (52+32-26) from lowercase.

Even with the slow Perl approach it runs in less than 3 ms, so I expect a Rust or C version to be down in the low microseconds!

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1ve4s0o/2022_day_3_in_review_rucksack_reorganization/p1gnu80/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p1gnu80)</sub>

> **[u/ednl](https://www.reddit.com/user/ednl/)** · Aug 4, 2026, 02:27 UTC
>
> I didn't get it to VERY low microseconds with my self-imposed restriction of starting the time after getting a blob of the input, so: without knowing the line lengths. While combining parts 1 and 2, I think getting line lengths first is the fastest way because otherwise you're constantly checking if you've seen a letter before yet. But I didn't put it to the test. Maybe it doesn't change much because this way I am checking for newlines char-by-char. I got 3.4 µs on an M4, 16 µs on a Pi5. https://github.com/ednl/adventofcode/blob/main/2022/03.c
>
>     // Check presence of letters in string
>     // Bit index ("priority"): a=1..z=26,A=27..Z=52
>     static u64 itemize(const char **s, const int len)
>     {
>         u64 items = 0;
>         const char *const end = *s + len;
>         for (; *s != end; (*s)++)
>             items |= UINT64_C(1) << ((**s & 31) + ((**s & 32) ? 0 : 26));
>         return items;
>     }
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1ve4s0o/2022_day_3_in_review_rucksack_reorganization/p1kn4td/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p1kn4td)</sub>
