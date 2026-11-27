# \[2020 Day 15\] In Review (Combo Breaker)

`Other`

Having finally managed to reach the check-desk we find out that registration is offline and the room keys have just been created this morning.  The elevators are also out of service.  However, we don't do anything to try and fix any of the problems, until we get to our room and the RFID keycard doesn't work.  And so we need to reverse-engineer the cryptographic handshake.  And so the title "Combo Breaker", which also breaks the combo of alliterative titles since day 1.

We're given a description of the handshake and without looking too much at it to check what it exactly was doing, I just did the think, quickly blatted out what it said, and brute forced it.  Which is plenty fast for the numbers here (1s for Perl on old hardware).  When I initially did it, I used the keys in the order given.  Which for my input, is the faster way.  Switching the order makes brute for 5x slower.  But unlike with Crab Combat, this time it's symmetrical, so we can do both:

    my $val = $SUBJECT_NUM;
    while ($keys[0] != $val and $keys[1] != $val) {
        $val = ($val * $SUBJECT_NUM) % $MOD;
        $loop++;
    }

Then we find the one that didn't match and do the second loop:

    my $other = ($keys[0] == $val) ? $keys[1] : $keys[0];
    
    my $val2 = $other;
    while ($loop--) {
        $val2 = ($val2 * $other) % $MOD;
    }

But seeing that second loop, it's clearly a power mod.  And the first loop is a discrete logarithm.  It's easier to see once I coded it than in the problem description.  So we do have a standard [Diffie-Hellman](https://en.wikipedia.org/wiki/Diffie%E2%80%93Hellman_key_exchange) thing.  The question is looking up the function names in the `ntheory` module.  Had I been using that module and these features a lot, I might have jumped straight to:

    print "Part 1: ", powmod( $keys[0], znlog($keys[1], $SUBJ_NUM, $MOD), $MOD ), "\n";

Of course, Smalltalk doesn't have those in its library.  So I needed to write them.  Now normally I do powmod with recursive divide and conquer, but this time I actually went with the iterative version:

    [pow > 0] whileTrue: [
        (pow odd) ifTrue: [res := (res * base) \\ mod].
    
        pow  := pow bitShift: -1.
        base := (base * base) \\ mod.
    ].

For the discrete logarithm, I went with [Baby-step, Giant-step](https://en.wikipedia.org/wiki/Baby-step_giant-step).  There are other algorithms, but this one is nice, simple, and fast with prime mods.  The idea is that we build a table of baby-steps up to ceiling(sqrt(mod)), and then do giant-steps looking for a hit on the table.  It's a nice little application of group theory with a meet-in-middle approach.

Of course, with the input just being two numbers, I couldn't not use dc (and it does have powmod as the `|` operator).  The short and slow brute force (\~30s on old hardware) is just:

    dc -finput -e'20201227sm[s.3Q]sD1[d4Rd_6R=D]sC7[lCxlCx7*lm%r1+rlLx]dsLxlm|p'

Adding spaces for clarity:

    20201227sm [s.3Q]sD 1 [d4R d_6R =D]sC 7 [lCxlCx 7* lm% r1+r lLx]dsLx lm| p

Store the modulus in m.  D is a macro that junks the top (getting rid of the table key we don't need anymore) and exits 3 levels.  The 1 is here between macro definitions to save a stroke... if it was over by the 7, we'd need a space.  The C macro does the comparison, but with a little fancy stack manipulation so that `val i key1 key2` in, becomes `val i key2 key1` out.  That swapping of the keys means that we can (a) just run it twice `lCxlCx` to check both keys and (b) it leaves the other key in the third spot, exactly where we want it for the `lm|` powmod when we hit.

Of course, I also did a baby-step, giant-step version... it's a bit longer, but much, much faster:

    dc -finput -e'sdsc[3Q]sQ[ln*3Rd_4R-dlm>Q]sT20201227dsmv1+snln[ddln*7rlm|:t1-d0<I]dsIx1r[rdld*lm%;td0!=Ts.7*lm%r1+dln>I]dsIxlcrlm|p'

In any case, having finally arrived at our room, the Elves call about an emergency with the soft serve ice cream machine, and so we don't get a vacation at all, as we're picked up by reindeer on the balcony (and we know those things are fast... next time, maybe we should see about just hitching a ride with one).

And so we come to the end of what I consider one of the best years for people that want to start doing AoC... the problems are all pretty approachable.  There's no big search algorithms required (instead we get multiple automata).  I have dc solutions for the last 4... problems in the 20s typically don't lend themselves to it in most years (other than day 25).  Day 20 mostly stands out because it's a lot of work compared to others in this year... the actual input plays very nice (the alignments are all unique and I only had to match one side to place them).  Two days of parsing in a row was a nice treat.  Now Compilers was one of the "Big Three" 4th year lab courses in my University.  But it was the softest of them, because compilers are a lot simpler to debug than Graphics or a Real Time OS.  What made Compilers part of the Big Three was that it was one large project (that's what these three have in common that other courses didn't).  Here it's small parser exercises, and you don't need to do machine code generation.

This is certainly one of my favourite years... and 2019 is probably my favourite.  And looking forward, 2021, with all its dc friendly problems (first 11 were really nice for it... making this Combo Breaker part of a combo of 15), that's another year I really remember fondly.

⇧ **4** ⇩ (100% upvoted) · 💬 **5** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1uf24rh/2020_day_15_in_review_combo_breaker/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1uf24rh>

---

**💬 Comments** (11 archived; Reddit counted 5) · Sort by: **Top**

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jun 25, 2026, 12:12 UTC

Year in summary - I enjoyed 2020, even though computationally it was heavier than 2019 (and intcode still remains my personal favorite). This was the first year that I solved every day in m4 before anything else; compared to earlier years where I had solved in other languages, and then added an m4 solution in 2021 or later, based on how much fun I had doing this year in m4. I think I managed to get all the stars without referring to the megathreads (none of the problems stumped me for how to solve, even if my initial solution was not efficient, and a couple puzzles dragged on past release day before I turned my ideas into working code), and my git history says I got my 50th star when completing day 25 on the 26th, at which point I did go back and use the megathreads to speed up my solutions. At the point of my 50th star, my cumulative runtime was 6m44s when using GNU extensions, and quite a bit slower when sticking to just POSIX constructs; by the start of this year, my cumulative runtime for 2020 was 3m14s. But this series of posts has let me revisit the year and add further optimizations, I now have a cumulative runtime of 2m13s (that minute shaved is more than 30% of my runtime!) with no GNU extensions needed. Days 15 and 23 remain the heavyweights, each requiring more than a minute of runtime.

This year also hammered home how important it is to size a hash table to the expected number of elements. At the time I wrote it, GNU m4 1.4.18 was the latest version, but it defaults to only 509 buckets in the hash table. I had several puzzles where O(1) devolves very quickly into O(n) lookups when there are more macros in play than buckets; in some cases, I experimented with solutions that require less memory (such as tortoise-hare rather than hash storage for cycle detection on day 22), but days like 23 that require 1 million storage locations forced me to revisit how to make m4's hash table more efficient (my boilerplate code can now detect if it is being run by GNU m4 on Linux, and if so, use /proc/self to re-exec with a larger -H command line argument), and I later released m4 1.4.19 with a default 64k hash table.

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1uf24rh/2020_day_15_in_review_combo_breaker/otpnu50/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_otpnu50)</sub>

> **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Jun 25, 2026, 13:42 UTC
>
> I've definitely come to appreciate open address hash tables a lot more since I've been going through re-doing my solutions for the Pico. std::map and std::set have been my default go-to containers for AoC since I first started going through the puzzles a few years ago, but I've now spent the time putting together a couple of fixed-size table templates and it's surprising just how much faster they are. The absolutely monstrous speed of modern PCs lulls you into not noticing the O(log n) look-ups and the extra allocations.
>
> It also helps that I've restricted the tables to only be power-of-two in size, so that I can & instead of % for the wrap.
>
> <sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1uf24rh/2020_day_15_in_review_combo_breaker/otq5owk/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_otq5owk)</sub>
>
> > **[u/ednl](https://www.reddit.com/user/ednl/)** · Jun 27, 2026, 05:35 UTC
> >
> > Here's a good minimalist open addressing implementation in C based on a fixed size array (good if you can guess the size which we almost always can in AoC), and a 4-way trie that dynamically expands into an arena (arena no bueno on an MCU but a statically allocated array of trie nodes might work well as an alternative for many open addressing collisions) https://nullprogram.com/blog/2025/01/19/
> >
> > <sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1uf24rh/2020_day_15_in_review_combo_breaker/ou2r4st/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ou2r4st)</sub>
> >
> > > **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Jun 27, 2026, 21:03 UTC
> > >
> > > Thank you, I don't have a trie yet so I'll check it out!
> > >
> > > I'm relatively happy with the [HashMap](https://topaz.github.io/paste/#XQAAAQBxFgAAAAAAAAARnApGIyFuIUAMGFeAH+tbG6+C+Mu8cPTx8uEB8/PDHhfcAw8B1wD1QMsLWt7j3uU7FaniES+hzCGr6hvefCdMBDylJ3YelYF+ewFilpa/zCl4YjQwwGEe8RTwUqpPfMj8aV0xwh7hp3wKxFCUUrscwzMRl+Mw7WkH+skrbO/u3exWer+hcdeTKvwfoXDM+j0NHihGACRCGMOhb7K8CxoIMF0d6tOR5WTCNyFUALfbpoHadG/mYJs2P58WsZf383RcqqySEJ+8o8sEA3FHX8ZFCQsDRL7sQrG/OyD3GF0V8QGKZjy5dczDKw8xo0zBspWUHgcrx/G3g6bcS5drG6f505kxi4TxEHPsidWfF5pfqiXICASZ0ALJIFnXOGlb36RffyMdnT/abDJ2lN1DY7OcprbSyp/1XmzaeoKyfXrzVe0mcmCu/9xJy/2oO4HUTjvoSw6Jbk1dqqTE/ldQgn9qaTYip7rwkEtP9vsq+o2EoWfePszKLc+Iu3/ZxnrhoYHtVGfcH0+wKtVZaMP2sjVoeB4I/6FJOAu/fvblYtMr4/wQ/Jc0LKDRzXXu27gwBd6Fzylm+noNwj5qHejdBprN5wftX0L7YFV9TZjwnyB75k890Pl4aAOz5RGdi/O0XMghvtwFxTy15TNu/WdzTIXbNqS0hRQMx40qbU7Mx/0tdjjm+J9tXOrG7a3wbW3VLo23IkFSUkX7PALCRXd2rOkgMVztEE+pp1PcIp2lXc9X6CQKXtvjYAAGTElHl+1ZbnWuaa+b5CczkpiE+J5Oz2rWn2kEz0Eqh68ztPFxRnzyOOMMWcmm4oQb49EG3iv/3mN46G2nytlbAZDLMMJmpcOBMHhXkmeTmnZdw1TzhKrWn6D9GGh22toxKxvExX43ej7GLdbpDxxWydzePRl1NyGZommIXQuf+CqOc9htDPgVe30jwLm/aFHHPbtwkkRZnFClB+4O3GQCG/OPzQ+0DhOpxg2X4O29cZEvW8t1SX41kHBPAN4JhvtuXNr83KOOSQnhaujvhoghfkafdmT7HC005Kd8NRhEzaCDQa2oLz+2vJZlF2UmNtF3HAWNOz7HMF7Id0taVuk0tIZFgJSb3JK84Hg4BqR5fouXvZ0mXVAW7mHmRW5VEyTx+5/UXZvZZyapYfWNNfPvcjwsHKKzcA/8tu22kSNZHeRNihPWk1VHqmNgMvi4bMLHcIqtgZzrVNo6XJScGJVHSWCF6MoRWjQ4qkygP5b9PlpJCPSblbL01THHTANHvSDacPhmuSLKXCNPyFXMBlwA9flVC76MmAtBCWDGXkd3MvAqdDbW7Y8SOQ8Uh+e0udaJqP1c8n0E3gbxRUtnTxqv5F6QLSN5e+dZ3OnwZWQmZHUI30sTNSPO3l4Yxh3ktSqrkeLWlSS5WP2pvhdnfci954IKsmq2SNEmeSuZq4R2DIMypuJoZy+mre7Xu4wf9G/LJ49NQ714NEFxEpldSizSR+GnXRSH3DtRYdDiX6/dkLiUdoR7/OlF8e+Zr+urD0ytqEJggB2ThpjfHPA/mEC+VkRaezxRNie8ofjSjnZ38AYR6texbsXpSskrFsMzVoEAnazqNMDBKypXy7D/+0vVFA==) I've iterated towards, which includes an iterator compatible with both ranged-for and the [ranges](https://cppreference.com/cpp/ranges) library, although I think it could probably do with a constrained Increment member function that will create entries on-demand. There are so many puzzles which require a 'count occurrences of thing', that's always been my main reason for picking std::map as a go-to. Very difficult to beat 'myStlMap\[id\]++' in terms of concise code, but 'myCustomMap.Increment(id)' looks neat enough to my eye.
> > >
> > > I've actually used a thread-local arena concept many years ago on a device with a modest memory budget: \~24Mb for user-space applications. We had to use a 3rd party video encoding library that was written expecting to run once, encode and then for the containing exe to shut down. As a result, it leaked memory like a sieve if you tried to encode multiple videos. Popped the whole thing on a thread, redirected malloc to go to an arena allocator for that thread, binned the whole thing off when encode finished and the thread shut down.
> > >
> > > <sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1uf24rh/2020_day_15_in_review_combo_breaker/ou73xrd/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ou73xrd)</sub>

---

**[u/warlock415](https://www.reddit.com/user/warlock415/)** · Jun 26, 2026, 03:47 UTC

This was not my first try at AoC, but it was the first year I kept up with it and the first year I finished. I agree with you, this is a good starter year.

Again, my full writeup of the year [here](https://whatsfwsaid.com/aoc_2020.html).

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1uf24rh/2020_day_15_in_review_combo_breaker/otv2vk4/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_otv2vk4)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Jun 26, 2026, 19:29 UTC

This was my first AoC year in Cognite and their internal leaderboard, so my first solution was brute force, with 7+ million iterations in both stages. It still finished very quickly letting me submit the answer before my family woke up on Christmas day. Oslo starts each puzzle at 06:00!

Later in the evening I recognized the modular exponentiation in the second half and halved the runtime before I figured out using the test data that I could construct a landing runway by propagating the target through a number of iterations.

When I had to rediscover all of this two days ago I felt all of my 69 years, but I did figure it out!

Current runtime is 32 us which from the ideas mentioned here could be improved slightly, but not by enough to overcome the huge modulus speed advantage of current Apple CPUs. The ape lists 20us.

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1uf24rh/2020_day_15_in_review_combo_breaker/otzpqk0/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_otzpqk0)</sub>

> **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Jun 27, 2026, 07:09 UTC
>
> One possibly interesting snippet:
> Due to the higher relative cost of map.insert() vs map.contains_key(), I found that for my input which had 7.1 and 7.7 million iterations, the square root would estimate the optimal size of the landing strip to be around 2800, right?
>
> In reality the lowest runtime happened around 1700, with a small caveat: I calculated the big step linearly at the same time as I generated that landing strip,  using powmodexp instead would have saved 1689 mul+modulus operations and pushed the optimal point slightly upwards. However, since the 1700 value was part of a very shallow minimum between 1500 and 1800, probably not too significant?
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1uf24rh/2020_day_15_in_review_combo_breaker/ou32vny/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ou32vny)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jun 25, 2026, 11:09 UTC

I took the 25th off, then solved this on the 26th with brute force and my own bit-at-a-time modmul (I think I had to Google for that algorithm; while I've used it in other m4 solutions, 2019 didn't need modmul and I didn't solve earlier years in m4 until after 2020) to stick within m4's 32-bit math limits - but I did see the obvious speedup of exploiting the symmetry of trying both card and door in each iteration to find the answer with whichever hit first. Then I finished up my stragglers and got my 50th star, before coming right back to this one to start optimizing runtime below its original 36 seconds.

(Askalski's post)[
https://www.reddit.com/r/adventofcode/comments/kkq6r3/2020_optimized_solutions_in_c_291_ms_total/gh730cw] explains the number theory on using baby-step-giant-step to cut the runtime from O(n) to O(sqrt n) - it is basically a meet-in-the-middle approach that says since the end result is two modpow operations, you can do a meet-in-the-middle approach where you set up a table of the first term's impact, then see if the second term can reach one of those entries in the table (similar to how when breaking a large number into prime factors, you can cut O(n) work of checking every divisor from 1 to n to instead checking only the divisors from 1 to sqrt n, because any small divisor will pair with a big one one the other side of that point). And in the vein of comparisons to prime factors, askalski then went on to show the Pohlig-Hellman algorithm - which says that because of Fermat's little theoem, when hunting for modular prime factors of n, you can instead use the Chinese Remainder Theorem to combine the outcomes of the prime factors of n-1. In this case, combining the answers to 2 \* 3 \* 29 \* 116099 means you can solve the problem in three hard-coded table lookups for 2, 3, and 29, plus baby-step-giant-step over 116099 (340 iterations rather than 4495). I further optimized my modmul to run 6 bits at a time (a 25-bit divisor chucked by 6 bits does not overflow 31 bits, and completes in 6 iterations instead of 25. 2015 day 25 has a similar 25-bit divisor in modmul). And with all of that, my m4 solution now completes in 40ms, quite a bit faster than the original 36s.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1uf24rh/2020_day_15_in_review_combo_breaker/otpdn25/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_otpdn25)</sub>

> **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jun 25, 2026, 17:12 UTC
>
> [Here](https://github.com/maneatingape/advent-of-code-rust/pull/88) is a demo of Pohlig-Hellman in Rust, cutting runtime from 31us to under 3us on my laptop.
>
> <sub>⇧ **5** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1uf24rh/2020_day_15_in_review_combo_breaker/otrik68/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_otrik68)</sub>
>
> > **[u/ednl](https://www.reddit.com/user/ednl/)** · Jun 25, 2026, 18:17 UTC
> >
> > Have you tried with the players reversed? For me the difference was gigantic. I counted how many times I needed to create a new "game" (=new hash set), how many times it needed to grow from the initial 256 entry size (by 256 each time, not doubling), and its max size:
> >
> >     ini=35 grown=8 maxsize=768
> >     ini=5656 grown=1176 maxsize=5632
> >
> > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1uf24rh/2020_day_15_in_review_combo_breaker/otry5kk/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_otry5kk)</sub>

---

**[u/ednl](https://www.reddit.com/user/ednl/)** · Jun 25, 2026, 07:46 UTC

I don't think you can edit titles, right? Perhaps a quick delete & repost?

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1uf24rh/2020_day_15_in_review_combo_breaker/otoo1oq/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_otoo1oq)</sub>
