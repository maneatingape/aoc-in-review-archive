# \[2016 Day 23\] In Review (Safe Cracking)

`Other`

Having finally reached the Easter Bunny's office, we now need to unlock the safe.  Unfortunately, the interface is broken... fortunately, we can finally use our assembunny computer again.

And, so that we have something to do for part one... we have a new opcode.  Toggle `tgl` which makes our input self modifying.  Because part 1 runs plenty fast.  It's only when we get to part 2, and recount the eggs in the painting, increasing to 12, that that changes.  And the problem description makes it clear up front that this will take a lot longer, and is nice enough to actually tell us why... assembunny doesn't have multiply (in case you missed that Easter Egg in the first problem).  If you print out the registers on the `tgl` statement you should see some clue as to what the first (and expensive) part is trying to do... it's calculating the factorial of the number of eggs.

If you look at the actual code, that's pretty apparent as well.  Because the self modifying doesn't actually mess around with that part, only the part that comes after.  In fact, if you were looking for a big `jnz` backwards for the main loop, you might have noticed this:

    tgl c
    cpy -16 c
    jnz 1 c

It's somewhat obscured... the `jnz` is being used as just a `jmp` by testing `1`.  The key is the `tgl` before... `c` at that point has just been calculated to be `2 * b`.  And b's the iterator for the main factorial loop... so the end of our loop is going to rewrite every second line of the last section going backwards, until it hits the `jnz 1 c` and turns it into `cpy 1 c`... breaking the loop and setting `c = 1`.  That's the main self modifying trick done here... since all the stuff after is changed before it's ever run.  So toggling there mostly just serves to obfuscate the last bit of the calculation.  Which is like the first assmembunny problem, it's going to multiply two numbers together and add that to the answer.

For this one I decided to add the `mul` instruction that assembunny should really have.  Initially, I also rewrote my input, replacing the factorial multiplication with that instruction and changing that -16 to a -9 (although I suppose I could have added a `nop` instruction as well to fill the space... or written a `nop` sequence).  Modifying input by hand doesn't fit with the testing system I developed for AoC later though... so I just changed it to have the script find and replace that section after loading the real input.

Self modifying assembly was an interesting twist (it moves the abstract machine to being a RASP (Random Access Stored Program)).   And this problem did step up from the previous assembunny.  That one did Fibonacci numbers which are a growing sequence of additions, this one moved up to multiplications.  So it's much less easy to accept brute forcing this one as the answer is over 50x larger.

⇧ **3** ⇩ (80% upvoted) · 💬 **5** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1rc9s0s/2016_day_23_in_review_safe_cracking/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1rc9s0s>

---

**💬 Comments** (5 archived) · Sort by: **Top**

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Feb 23, 2026, 11:25 UTC

My C solution in 2017 just brute-forced the assembly as described, without any analysis of the program. It took over 3.5 billion instructions and over 12 minutes of CPU time, but I got my star without ever realizing why the program was taking so long (at least it was churning out millions of steps per second). But in 2021 when I ported my solution to m4, I already had a (compile-time) peephole optimization for add on every jnz -2, and it wasn't much harder to inject a peephole for mul on jnz -5 (the harder part was making it be detected at runtime) that got the solution in around 20ms. This week while revisiting, I determined my m4 solution was running about 200k steps/sec, so without the peephole, it would be about 25x slower than the C solution which already took minutes.

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1rc9s0s/2016_day_23_in_review_safe_cracking/o6xnx3h/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o6xnx3h)</sub>

> **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Feb 23, 2026, 11:45 UTC
>
> My C++ solution runs through the unmodified asm in ~15s when running Release on my dev machine, but I suspect I'll be reaching for peephole optimisations too when I try to port everything over to a Pi Pico.
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1rc9s0s/2016_day_23_in_review_safe_cracking/o6xq8kp/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o6xq8kp)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Feb 23, 2026, 12:50 UTC

I have to wonder if Eric's thought process behind the introduction of tgl as self-modifying code was more of a way to obscure the code a bit, or more of a way to keep the machine at just 4 registers instead of needing to add a fifth register or addressable memory. Either way, self-modifying code is what makes Intcode powerful in 2019 without any registers.

The addition of tgl allows Assembunny to treat an (arbitrarily long) program as a memory tape that can store a sequence of 0/1. Combined with cpy, jnz, and inc, and four registers, it can emulate a stack, which means with encodings based on prime factorizations it can emulate parallel stacks (albeit with exponentially more steps), which is enough to emulate a universal Turing machine. Although painfully slow without mul, it is more powerful than the Collatz machine from 2015.  (Anyone wanting a nerd snipe should try implementing Intcode in assembunny...)

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1rc9s0s/2016_day_23_in_review_safe_cracking/o6xyvo6/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o6xyvo6)</sub>

---

**[u/ednl](https://www.reddit.com/user/ednl/)** · Feb 23, 2026, 13:21 UTC

Nowadays, the parameter for part 2 would probably need an update to compensate for faster computers: my unmodified interpreter runs in 3.2 sec on an Apple M4 from 2024. However, just one higher (register A = 13) already takes 42 seconds.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1rc9s0s/2016_day_23_in_review_safe_cracking/o6y3o82/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o6y3o82)</sub>

---

**[u/ednl](https://www.reddit.com/user/ednl/)** · Feb 24, 2026, 09:46 UTC

Ok I finally got around to reverse engineering the `jnz -2` as `r1 += r2` (happens once), and `jnz -2 ... jnz -5` as `mul` where the multiplication is always `a += c * d` (happens twice). I left the big `jnz -16` loop as is. If you start to fiddle witht hat, you might as well just implement a native factorial function. Luckily, the `tgl` instruction exactly misses the new `mul` opcode at the end, so I didn't have to change that at all. I also didn't change the other instructions after add (2) or mul (4) because I skip over them in the exec loop anyway. And it wasn't necessary to reset the counter registers to zero.

Now runs in 1.08 µs on an M4, 1.79 µs on an M1, 4.09 µs on a RPi5.

    // Reverse engineer dec+jnz as add, twice as mul
    for (int i = 0; i < n; ++i)
        if (src[i].p[1] == -2) {          // "jnz x -2"
            if (src[i + 2].p[1] == -5) {  // "jnz x -5"
                // Multiply: A += C * D
                // params always the same, handled in exec loop
                src[i - 2] = (Assembunny){MUL, {0}, {0}};
            } else {
                // Add: reg[accu] += reg[counter]
                // params are always registers
                const int counter = src[i].p[0];
                const int accu = src[i - 1].p[0] == counter ? src[i - 2].p[0] : src[i - 1].p[0];
                src[i - 2] = (Assembunny){ADD, {accu, counter}, {REG, REG}};
            }
        }

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1rc9s0s/2016_day_23_in_review_safe_cracking/o73z0k6/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o73z0k6)</sub>
