# \[2024 Day 1\] In Review (Historian Hysteria)

`Other`

For 2024, we're tasked by the Elvish Senior Historians with finding the Chief Historian in time for the sleigh launch.  Which serves as the conceit for revisiting past locations to celebrate the 10th year.  And so the ASCII art for this year is just a big number 10, with little bits of past years' art inside it.

The first task is working out the location IDs of where to search.  And the Elves have produced two lists, and we get to compare them.  And so we're back to just having plain numbers (5 digits) to work with on day 1... although in two columns with 1000 lines.  The numbers in the first column are unique, the ones in second column are not (as needed for part 2).  I didn't bother to make use of that, but you could.

I was really quite sick for the last half of November in 2024, and still wasn't feeling up to doing much... so I had extra low asperations for solutions right from the start in this year.  Especially after 2023 had been a step up in difficulty (but I didn't find this year quite as hard... or maybe the problems were just more my style).

For my initial Perl solution, I just read the columns into two lists (and sorted those), while also making a histogram of the values in column 2.  Then it was just:

    say "Part 1: ", sum map { abs($_->[0] - $_->[1]) } zip \@list1, \@list2;
    say "Part 2: ", sum map { $_ * ($counts{$_} // 0) } @list1;

For Smalltalk, I just threw the two columns into separate Bags, and then:

    part1 := ((lists first sorted) with: (lists second sorted) collect: [:a :b | (a - b) abs]) sum.
    part2 := (lists first collect: [:a | a * (lists second occurrencesOf: a)]) sum.

Dc added some issues, because it doesn't have a built in sort for part 1... so I needed to do one.  And with the limited values and the nature of the problem, I went with a counting sort.

    dc -e'[q]sQ?[d;b1+r:bd;a1+r:a?z0<I]dsIx[A 5^[dlGx[d0=QrdlPxr1-lJx]dsJx+1-d0<I]dsIx]sS0Sc[;a]sG[Sc]sPlSx[;b]sG[Sd]sPlSx0[Lcd0=QLd-d*v+lLx]dsLxrp' <input

The tricks here are that I first read the values into histogram arrays `a` and `b` (using `?` to do things one line at a time, so the older dc is required).  Then I have a double loop that counts down from 100000, and then pushes the index count-number of times onto a register stack.  Since I need to do this for 2 columns, I parameterized the sort macro with macros to Get and Push from/to the correct places:

    [;a]sG [Sc]sP lSx       # convert array a into sorted stack c
    [;b]sG [Sd]sP lSx       # convert array b into sorted stack d

But I did do part 2 in dc first... because it was a lot simpler because it has no sort.  But it also wants a histogram, and so it does occur to me that doing something like counting sort could be a good option for doing both parts at the same time.

    dc -e'?[d;b1+r:bSa?z0<I]dsIx0La[d;b*+Laz1<L]dsLxp' <input 2>/dev/null

Note that it's piping to /dev/null an warning message for popping an empty register stack.  Not adding a sentinel to the bottom of the register stack saves 4 strokes.

And so we've got a classic day 1 type problem... read numbers and do something simple with them.  I will note that there is the unusual use of the word "distances" in part 1, where you would normally use "differences".  So there is a bit of obscuring.

⇧ **4** ⇩ (100% upvoted) · 💬 **9** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1wupm42/2024_day_1_in_review_historian_hysteria/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1wupm42>

---

**💬 Comments** (9 archived) · Sort by: **Top**

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Oct 1, 2026, 08:03 UTC

This was one of my full Perl + Rust years, I implemented more or less the same algorithm in both:

Read all pairs into two arrays, sort them, then scan through for part1.

For part2 both Perl and Rust started with hashes to count the number of duplicates, but later on I found that it was faster to simply do a merge of the two sorted lists, counting dups in the left, then if the right had the same value, count dups in that as well.

28 us Surface, 13 us Acer. [u/maneatingape](https://www.reddit.com/user/maneatingape/) has 21, I finally got below that by parsing each input line with custom code:

        let mut i = 13;
        let ascii_offset = b'0' as u32 * 11111;
        while i <= inplen {
            let l = input[i-13] as u32 * 10000 + input[i-12] as u32 * 1000 + input[i-11] as u32
                  * 100 + input[i-10] as u32 * 10 + input[i-9] as u32;
            let r = input[i-5] as u32 * 10000 + input[i-4] as u32 * 1000 + input[i-3] as u32
                  * 100 + input[i-2] as u32 * 10 + input[i-1] as u32;
            left.push(l - ascii_offset);
            right.push(r - ascii_offset);
            i += 14;
        }

Nice start of the year!  

<sub>⇧ **4** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wupm42/2024_day_1_in_review_historian_hysteria/pd626ad/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pd626ad)</sub>

> **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Oct 1, 2026, 09:56 UTC
>
> I think it's neat that Eric puts things like fixed size lines in the input for the early days; it gives the more experienced solvers a chance to still find the fun either going for outright speed or esoteric solutions. It would be really easy for the first couple of weeks to turn into a grind for some people, so it's nice that there's plenty of scope for different levels of enjoyment in the same puzzle.
>
> <sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wupm42/2024_day_1_in_review_historian_hysteria/pd6f8wx/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pd6f8wx)</sub>
>
> > **[u/topaz2078](https://www.reddit.com/user/topaz2078/)** `(AoC creator)` · Oct 2, 2026, 00:03 UTC
> >
> > I don't always succeed at this, but I do try to do it when it makes sense. Things like parsing are definitely an important difficulty factor for beginners, so if I need to adjust an early puzzle to be easier or harder I sometimes tweak the parsing complexity, ending up with inputs like this one.
> >
> > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wupm42/2024_day_1_in_review_historian_hysteria/pdba0q9/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pdba0q9)</sub>

---

**[u/ednl](https://www.reddit.com/user/ednl/)** · Oct 1, 2026, 11:33 UTC

> I will note that there is the unusual use of the word "distances" in part 1, where you would normally use "differences". So there is a bit of obscuring.

I thought the opposite: "distances" was the clearest way possible to make sure people would take the absolute value. Differences can be negative.

I don't understand why my [manual merge solution](https://github.com/ednl/adventofcode/blob/main/2024/01.c) is so slow:

    static int col1[N];
    static int col2[N + 1];  // two columns of values, +sentinel
    int part1 = 0, part2 = 0;
    col2[N] = 100000;  // bigger than any col1 value; avoid j<N checks
    for (int i = 0, j = 0; i < N; ++i) {
        part1 += abs(col1[i] - col2[i]);  // sum distances a,b pairs
        for (; col1[i] > col2[j]; ++j);   // find matching b[j]
        for (; col1[i] == col2[j]; ++j)
            part2 += col1[i];             // add each matching value
    }

It runs in 30 µs on an M4, 62 on an M1. I also tried a [dumb histogram with 100,000 entries](https://github.com/ednl/adventofcode/blob/main/2024/01a.c), this was only 1 or 2 µs faster:

    static uint8_t hist[M];
    for (int i = 0; i < N; ++i) {
        part1 += abs(col1[i] - col2[i]);
        part2 += col1[i] * hist[col1[i]];
        hist[col1[i]] = 0;  // reset for next timer loop; faster than memset of whole array even for u8
    }

Then I tried a [simple hash table with open addressing and linear probing](https://github.com/ednl/adventofcode/blob/main/2024/01b.c), same speed again! Or should I say lack of speed.

    static int key[MAPSIZE];
    static uint8_t val[MAPSIZE];  // split up key/val for easy reset
    static uint32_t fnv1a(uint32_t x)
    {
        uint32_t h = 0x811c9dc5;
        for (; x; x >>= 8) {
            h ^= x & 255;
            h *= 0x01000193;
        }
        return h;
    }
    static void insert(const int x)
    {
        uint32_t index = fnv1a(x) & MAPMASK;
        while (key[index] && key[index] != x)
            index = (index + 1) & MAPMASK;
        key[index] = x;
        val[index]++;
    }
    static uint8_t lookup(const int x)
    {
        uint32_t index = fnv1a(x) & MAPMASK;
        while (key[index] && key[index] != x)
            index = (index + 1) & MAPMASK;
        return val[index];
    }

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wupm42/2024_day_1_in_review_historian_hysteria/pd6szic/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pd6szic)</sub>

> **[u/ednl](https://www.reddit.com/user/ednl/)** · Oct 1, 2026, 11:54 UTC
>
> I haven't profiled but maybe it's a case of the `qsort` or `abs` library functions being not as fast?
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wupm42/2024_day_1_in_review_historian_hysteria/pd6warl/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pd6warl)</sub>
>
> > **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Oct 1, 2026, 17:00 UTC
> >
> > I used u32 for the numbers, so my code has to use alternate paths depending upon which is larger, basically a manual abs:
> >
> >         let arr_length = left.len();
> >         for i in 0..arr_length {
> >             let l = left[i];
> >             let r = right[i];
> >             let diff = if l < r {r-l} else {l-r};
> >             part1 += diff;
> >         }
> >
> > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wupm42/2024_day_1_in_review_historian_hysteria/pd8phst/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pd8phst)</sub>

> **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Oct 1, 2026, 16:57 UTC
>
> I notice that your code take advantage of knowing that there are no duplicates in the first list?
>
> If I do the same then I can merge part1/part2 processing, which should provide at least some speedup...
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wupm42/2024_day_1_in_review_historian_hysteria/pd8oy51/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pd8oy51)</sub>
>
> > **[u/ednl](https://www.reddit.com/user/ednl/)** · Oct 1, 2026, 18:24 UTC
> >
> > Yes, I did take advantage of that because at some point I decided to no longer care about solving the example(s). But I completely understand why you want to keep that.
> >
> > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wupm42/2024_day_1_in_review_historian_hysteria/pd99nm7/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pd99nm7)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Oct 1, 2026, 11:31 UTC

This one was a fun golf in m4; 380 bytes and 4 second runtime:

    define(_,`ifelse($#,1,`eval($1)',$1$2,~,`_(+b(_(,,-1))b(_(,,-1,
    0)))',$1,~,`_(~,a($2)a(0$5)_(^$@))))))',$2,100000,,$3,-1,`_(
    !,_($2+1),_(defn($4_($2+1))-1),$4)',$1,!,`$2,_(!,$2,_($3-1),$4)',
    $1$2,+,`) _(',$1,+,`+($2-$4)*(1-2*($2<$4))_(+b(_$3)b(_$5))+$2*(defn(
    0$2)+0)',`shift($@)')')_(_(~,translit(include(I),define(b,`,$1,($@)')
     ,`,,')define(a,`define($1,_(defn($1)+1))_(_(')))

I also golfed a variant that used no temporary macros (a single define, all state passed as parameters to each recursive call). That one took 546 bytes and 11 minutes of runtime.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wupm42/2024_day_1_in_review_historian_hysteria/pd6sj13/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pd6sj13)</sub>
