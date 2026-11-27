# \[2022 Day 6\] In Review (Tuning Trouble)

`Other`

We finally leave camp and head into the jungle.  The Elves reward us for our competence by giving us the malfunctioning communication device, because we can probably fix it.  And step one is finding the start-of-packet marker (and then start-of-message) to lock onto their signal.

And so the input is a line of 4k of lowercase letters (no vowels, so trying to not look like a natural language again).  We need to find the first block of a set length (4 or 14) where all the letters are different.

So my initial Perl solution is not really a surprise:

    for (my $i = 0; !defined($part2); $i++) {
        $part1 //= $i +  4 if (substr($input, $i,  4) !~ m#(\w).*\1#);
        $part2 //= $i + 14 if (substr($input, $i, 14) !~ m#(\w).*\1#);
    }

Brute force, regex, done.  Because, again, I was looking at doing multiple languages and wanted some variety.

My initial Smalltalk solution was based on the classic string search algorithm.  Where you have the window were the string could be, and start checking from the end.  When it fails, you can then jump the window over.  Instead of stepping one step at a time and checking.  This is naturally more exciting for larger windows where you can get bigger jumps.  For example, part 2 is about 10% faster for my input.

Anyways, none of this was particularly nice for doing a solution in dc.  And so I did do an initial ugly solution where it kept track of the number of unique characters with a table and circular buffer (to handle the window and removing the old).  But coming back to it, I decided to work the Smalltalk idea until it was very dc friendly and golf things a bunch.  Resulting in this in Smalltalk:

    next := width.
    i    := 0.

    [i < next] whileTrue: [
        i := i + 1.
        next := next max: ((table at: (input at: i) value) + width).
        table at: (input at: i) value put: i.
    ].

Which in dc becomes:

    rev <input | perl -pe's#(.)#ord($1)." "#ge' | dc -f- -e'[r]sr0d[1+3Rd;t4+d5Rd3R<rs.3Rd4R:trd3Rd3R>M]dsMxp'

    rev <input | perl -pe's#(.)#ord($1)." "#ge' | dc -f- -e'[r]sr0d[1+3Rd;tE+d5Rd3R<rs.3Rd4R:trd3Rd3R>M]dsMxp'

The basic idea here is that we've got two advancing markers... `i` is the current index, and `next` is the next index that's a possible solution (when `i` catches up, it becomes the actual solution).  The table tracks the last time we've seen each character, and we jump `next` forward if we've seen the current character recently to remove the duplicate from the window.  So we're not getting the jumping of the index.  Because we're streaming the input from the stack.  So we jump the window end but still need to proceed forwards one character at a time.  It keeps this simple and short for dc.  Which is what I was aiming for.

So another fun little problem where there's a whole bunch of ways to do it.

⇧ **5** ⇩ (100% upvoted) · 💬 **5** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1vgvbsk/2022_day_6_in_review_tuning_trouble/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1vgvbsk>

---

**💬 Comments** (7 archived; Reddit counted 5) · Sort by: **Top**

---

**[u/ednl](https://www.reddit.com/user/ednl/)** · Aug 6, 2026, 06:56 UTC

I hadn't thought about it but I guess it doesn't really matter for the start and end marker where you start: start or end of the string, and which one you move: one away from the other, or the other towards the one. The last solution you describe (in dc) is one version of it; am I right that what you call the classic string search is another?

My first try was keeping a histogram and counting duplicates: add one when the histogram value goes from 1 to 2 (when advancing the end pointer), subtract one when it goes from 2 to 1 (when advancing the start pointer), advance them at the same time as a sliding window of fixed size. Pretty fast already, under 3 µs, but lots of double counting. So now I do what you describe for dc: a table of "seen last at this index", but I advance the end and catch up with the start. Runs in 1.5 µs on an M4, 4.8 µs on a Pi5 https://github.com/ednl/adventofcode/blob/main/2022/06.c

    int i = 0, j = 0;  // i = start index, j = end index of dup-free string
    while (j - i < LEN1) {
        int *const k = &seen[(int)input[j]];  // cast to avoid char index warning
        if (*k >= i)  // seen inside window?
            i = *k + 1;  // restart after duplicate
        *k = j++;  // save pos of last added, advance end marker
    }
    printf("%d\n", j);

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1vgvbsk/2022_day_6_in_review_tuning_trouble/p20gjjt/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p20gjjt)</sub>

> **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Aug 8, 2026, 08:31 UTC
>
> You typically want to scan in the opposite direction from the jumping, so that you find the furthest problem first and get a big jump.  For example:
>
>     String:    nznrnfrfntjfmvfwmzdfjlvtqnbhcprsg
>     Window:    |-------------|
>
>     Forwards:  nzn
>     Jump:       |-------------|
>
>     Backwards:            fmvf
>     Jump:                  |-------------|
>
> This is what my Smalltalk solution did.
>
> With the string search version, you'll notice two difference.  The first is that it's typically done from the back of the string.  The sequential scanning is forwards, the random access jumping is backwards.  This is because it's expecting to work on large documents that on disk or stored in pages in memory and there's layers between that are going to buffer and assume sequential forward access.  
>
> The other thing is that if you're searching for "needle" and find an "x" in the window you know you can jump the window right over that because that's not in the string at all.  But if you find an "l" in the wrong spot, then you can't.  But you can do a partial jump, so you'll probably see a prescan of the string to build a table of those.
>
> The dc solution throws this out... as I wanted to try and get a good golf from it.            It streams the input without jumping, using a state machine to jump the end point ahead.
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1vgvbsk/2022_day_6_in_review_tuning_trouble/p2fcuec/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p2fcuec)</sub>
>
> > **[u/ednl](https://www.reddit.com/user/ednl/)** · Aug 8, 2026, 11:19 UTC
> >
> > Thanks, that's clear now, I can see the advantage. I bet that for part 1 with a substring of only length 4 the direction doesn't matter. Part 2 with 14, maybe, probably? I'd have to try it.
> >
> > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1vgvbsk/2022_day_6_in_review_tuning_trouble/p2fwzwz/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p2fwzwz)</sub>

---

**[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Aug 6, 2026, 08:02 UTC

One approach I thought about that I find mathematically neat is that for a run of N unique characters the sum of the character counts is N and the product of the non-zero counts is 1.

Keep a head and a tail pointer and it's just a small bit of maths and a trivial test per update. It's just a shame that div is so expensive it's not a particularly practical way of doing it.

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1vgvbsk/2022_day_6_in_review_tuning_trouble/p20olr5/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p20olr5)</sub>

> **[u/ednl](https://www.reddit.com/user/ednl/)** · Aug 6, 2026, 08:43 UTC
>
> I think that's what my first try was, but without the sum and product, essentially:
>
>     // init dup count in first substring from beg to end, then:
>     while (dup)
>         dup += (++seen[end++] == 2) - (--seen[beg++] == 1);
>
> <sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1vgvbsk/2022_day_6_in_review_tuning_trouble/p20thj3/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p20thj3)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Aug 6, 2026, 11:04 UTC

In m4, my initial and densest approach was closer to your brute force regex setup, taking about half a second to complete with only 167 bytes. But instead of regex, I relied on the action of `translit($1,$1,A-N)` producing 14 consecutive characters only when the input has no duplicates (if $1 has any duplicates, the output still has 14 bytes, but the duplicate letters map to the same replacement letter of its first position rather than two separate replacement letters).

    define(m,`translit($1,$1,A-N)')define(_,`ifelse($4,ABCDEFGHIJKLMN,eval($1
    +10),$4,ABCD,`$1 _(3,14,$3)',`_(incr($1),$2,$3,m(substr($3,$1,$2)))')')_(
    3,4,...include(I))

A variation of that which tracked a rolling window of 4/14 bytes, rather than using substr on the entire input, was my fastest, at under 20ms (m4 has O(n<sup>2</sup>) scaling when it has to parse the same thousand-byte input a thousand times - but I have tricks via changequote abuse for getting byte-at-a-time parsing to turn into a rolling window in O(n) effort). Interestingly, while my brute force answer can short-circuit as soon as it has the answer, the byte-at-a-time approach must visit every byte of the input, even after the answer is known.

I also tried the byte-at-a-time streaming approach, where you track the last time a letter was seen as well as the earliest spot the answer could be, but that one was slightly more effort (still under 20ms, but twice as many macros expanded even though the average macro argument list was half as long).

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1vgvbsk/2022_day_6_in_review_tuning_trouble/p21buqj/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p21buqj)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Aug 6, 2026, 14:48 UTC

This is one of the shortest (fast) Rust solutions I've written, just a single iteration, a table that remembers when we last saw a particular byte value, and a variable storing the position of the last duplicated value:

    fn process(inp:&String, len:usize)->usize
    {
        let input = inp.as_bytes();
        let mut lastseen:Vec<u32> = vec![0;32];
        let mut last_duplicate = 0;
        for i in 1.. {  // The input is good, so we can just loop until we find the answer
            let b = (input[i-1] & 31) as usize;
            let ls = lastseen[b] as usize;
            lastseen[b] = i as u32;
            if ls > last_duplicate {
                last_duplicate = ls;
            }
            if i-last_duplicate >= len {
                return i;
            }
        }
        return 0;
    }

Even on my slow PC, the old Surface, this runs in 5.3 us. I can't think of any obvious ways to improve it.

If the input was \_very\_ large, then we could split the input into N overlapping parts and run N threads at once, but this would quickly run into memory bandwidth issues, right?  

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1vgvbsk/2022_day_6_in_review_tuning_trouble/p22js8x/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p22js8x)</sub>
