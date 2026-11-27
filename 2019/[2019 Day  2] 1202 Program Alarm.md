# \[2019 Day 2\] In Review (1202 Program Alarm)

`Other`

Today we get a 1202 error while approaching the moon.  A clear reference to [Apollo 11](https://en.wikipedia.org/wiki/Apollo_Guidance_Computer#1201_and_1202_program_alarms) (as is the target value of 19690720, conveniently in YYYYMMDD format which gives a size ordering and months before days, thus helping match more date locales).

Unconveniently, our 1202 program alarm didn't save our computer from overloading and losing its magic smoke.  So we need to start building a new one that runs Intcode.  And since it's day 2, it's only three instructions (add, mul, and halt), no comparisons, I/O, flow control, different access modes to worry about yet.  Input is done by changing addresses 1 and 2. Something that part 1 makes us do in preparation for part 2.

The values is wants are two digit numbers called "noun" and "verb" (just like the Apollo computer).  So there aren't many options, and it's easier at first to just try them until you get the result for part 2.  After all, you don't really know exactly what the code is doing until you look.  Still, you know that the only opcodes available are add and mul, so the values only get bigger with increasing noun and verb.  So you can use that to search.   Which was my follow up solution after getting the result.

Looking at the code, we see the first 4 instructions are essentially no-ops... they set a value that's not used.  This is because it's actually a data table we're executing over.  Then there's a statement involving the only use of noun, followed by a chain of statements feeding their values to the next (combining with something in the data table), then the penultimate statement adds in the verb (only use), followed be a final add storing in address 0.  And since this is one of the samples we got with the official Intcode compiler... we can say that that's consistent for all.  Here's the relevant bits:

    add noun:*0 verb:*0 dump:dump
    add v1:*1 v2:*2 dump
    add v3:*3 v4:*4 dump
    add v5:*5 v0:*0 dump
    mul v3 noun o0:o0
    add o0 v2 o1:o1
    add v3 o1 o2:o2
    ...
    add o27 v5 o28:o28
    add verb o28 ov:ov
    add ov v3 *0
    hlt
    mul v0 *0 *0

And since `add` and `mul` are linear transformations and compositions of linear transformation are linear transformations, we know that there's some `Ax + B` that describes the result.  If we take noun to be the `x`, then the expression can be considered `A*noun + (B + verb)` for some positive A and B.  This gives multiple ways to solve the problem.  Binary search on noun to find the closest without going over (and then taking verb to be the remaining needed) is one simple way (and you could just do that on the assumption that it's increasing, and that verb+1 only adds +1... that's what follow up observation lead to without reading the code).  Or you could calculate the A and B, and solve noun and verb from them.

Which might seem a little much now, and unneeded... but it does come into play again later.

⇧ **3** ⇩ (100% upvoted) · 💬 **2** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1t1n0tc/2019_day_2_in_review_1202_program_alarm/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1t1n0tc>

---

**💬 Comments** (4 archived; Reddit counted 2) · Sort by: **Top**

---

**[u/ednl](https://www.reddit.com/user/ednl/)** · May 2, 2026, 17:24 UTC

I didn't reverse engineer the input but I did use the linear transformation property for part 2:

    const int base  = run(&vm, 0, 0);
    const int dnoun = run(&vm, 1, 0) - base;
    const int dverb = run(&vm, 0, 1) - base;
    if (dverb == 1) {
        const int target = TARGET - base;
        const int noun = target / dnoun;
        const int verb = target % dnoun;
        printf("%d\n", noun * 100 + verb);
    }

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1t1n0tc/2019_day_2_in_review_1202_program_alarm/ojjdlq9/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ojjdlq9)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · May 3, 2026, 16:54 UTC

My slow Perl & Rust solutions simply ran the VM for all (potentially) 10K input combinations, finding the solution after nearly 5500 iterations, it still took just 1 ms.

For the fast Rust code I used the Part1 run as one benchmark, then added 1 to the first parameter (the noun) and ran again which immediately told me how much it increased for each stop of that parameter.

Using that to get an approximate value for the noun my code would then increment it until the remainder for the verb was in range, except that the first calculation hit at once so in reality I only ran the VM twice. I could have done it once more just the verify the solution I guess. 😄

Anyway, the result was 3.2 us on the old Surface, I'm guessing 2+ on my main machine. The obvious way to speed this up would be to write a faster text to opcode array parser, this should bring it into the 1 us (rounded) territory which is the fastest timing [u/maneatingape](https://www.reddit.com/user/maneatingape/) tends to record.

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1t1n0tc/2019_day_2_in_review_1202_program_alarm/ojpm7xv/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ojpm7xv)</sub>

> **[u/ednl](https://www.reddit.com/user/ednl/)** · May 4, 2026, 10:34 UTC
>
> Yeah, even on a Pi5 [my version](https://github.com/ednl/adventofcode/blob/main/2019/02.c) now runs in 0.66 µs. Like I outlined before though, it depends on how you measure. This is with 1000 internal loops (includes parsing but not reading from disk). Without that, it's just above 1 µs even on an Apple M4.
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1t1n0tc/2019_day_2_in_review_1202_program_alarm/ojuarb5/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ojuarb5)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · May 4, 2026, 15:41 UTC

Intcode has been one of my all-time favorites.  Over the years, I've dabbled in multiple implementations: originally C, then branching out to bash, m4, barem4, and Forth.  My C implementation in 2019 for day 2 just blindly slams through all 10000 noun-verb pairs until finding a match (actually, I didn't even do that - I wrote a shell script wrapper to call the C program with up to 10000 different inputs to get my star, then never revisited it).

In 2021, I used 2019 day 2 as the first day where I specifically wrote a solution in m4 to see whether I could, and it turned out to be enjoyable enough that I subsequently went back and solved all other days in m4 as well. So my git history of this day shows quite a few experiments on how to parse the input before settling onto the framework I use today (I originally required a command-line something like `$ m4 day02.pre day02.input` [`day02.post`](http://day02.post), whereas now I use include() plus a framework that guesses at the default filename from the name of the script that m4 itself is running, so it is down to just `$ m4 day02.m4`).  For that solution, it took over 90 seconds to get the star with my original parser, then down to 11 seconds once I figured out more efficient parsing and program restarts, then down to 46ms when I switched to a binary search over noun\*100+verb values.

[Barem4](https://www.cs.dartmouth.edu/doug/barem4.txt) is a demonstration by Doug McIlroy (yes, the same guy who invented libc's realloc decades ago) of how m4 is still Turing complete with just the define() macro to the point of doing simple arithmetic by text manipulation - his demo included a nerd snipe that claimed that it should be possible to implement an entire VM on top of barem4.  When I read that in 2025, I immediately thought of intcode, since it is a VM using just integers, so I didn't even have to add new data types to barem4 (well, I \_did\_ have to figure out how to represent negative numbers).  Then later in the year, I spent a lot of time developing HenceForth (an implementation of Forth written in intcode), so my end-of-year demo for 2025 was running an Intcode program that can compile itself into intcode, and therefore run my Forth intcode solution on top of C (decently fast: 2025 day 12 solved in under 1 second) or barem4 (closer to 10 minutes).  Oddly enough, the slower the engine, the more important it is to come up with ways to optimize getting the answer to solve a problem by NOT running (quite as much) intcode, so it was my barem4 solution for day 2 where I first played with solving the linear equation by just running prog(12,2) for part 1, and prog(0,0), prog(1,0), and prog(0,1) for part 2, rather than a binary search (4 executions is smaller than 15) - but of course, as I type this, I see that could extrapolate part 1 from the part 2 numbers rather than actually run prog(12,2) for another speedup.

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1t1n0tc/2019_day_2_in_review_1202_program_alarm/ojvuwpg/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ojvuwpg)</sub>
