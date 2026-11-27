# \[2020 Day 8\] In Review (Handheld Halting)

`Other`

Back in the air we find ourselves helping a kid with their handheld console that won't boot.

And so we get a VM/assembly problem... although the language is very simple.  So it's very easy to build a VM for it, as there's no flow control... the code is just unconditional jumps.  So it's really just a fixed graph.

Part 1 involves finding the point where it loops, and the description is helpful in telling you what to look for ("The moment the program tries to run any instruction a second time").  Part of that is almost certainly to make it exactly clear when to return the accumulator.  And it's simple to write a VM and run it and track the statements that have been run to catch that (and that list can also be useful for part 2).

Part 2 introduces a nice twist.  We're told there's one error, and that it's a toggle of jmp/nop or nop/jmp.  With a VM and the code being short, it's easy to brute force this (especially since you don't even need to try everything... just the non-accumulator statements that were marked as run in part 1 (which is less than 100)).  And because it's a toggle you don't even need to copy the code for making changes for the attempt... toggle, run, toggle-back, loop.  And so, that's my initial part 2 solution... it got the answer very fast.

But I quickly followed it up by an approach that's actually analytical.  The basic idea was to start at the end and work backwards to find all the addresses that flow to the end.  For Perl I did this be finding executable blocks that lead to a single jmp statement.  One catch with that is that there are multiple `jmp +1` statements (including the last line of my input)... which is a no-op (and so toggling it means nothing).  These do not break up a block.  Anyways, I used BFS with a queue, start with the last block, and queue up anything that jumps into it, collect the visited addresses.

For Smalltalk, which I did after, I didn't bother with blocks like that.  Instead, when loading the input, when I added an instruction, I added its address to the "from" set of its destination.  Then just did a standard recursive tree walk to mark the addresses starting at the end.  Much simpler.

Once we have the set of addresses that flow to the end, then we just need to find the instruction that ran in part 1, that when toggled, jumps into it.  Toggle that and run again for your answer.

So, this was a fun problem, although as an assembly problem it's mostly thematic.  Which is fine, 2019 was filled with machine code to look at and reverse engineer.

⇧ **4** ⇩ (100% upvoted) · 💬 **6** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1u00i97/2020_day_8_in_review_handheld_halting/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1u00i97>

---

**💬 Comments** (7 archived; Reddit counted 6) · Sort by: **Top**

---

**[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Jun 8, 2026, 10:04 UTC

I like the idea of working back from the ending state to analytically find the incorrect instruction; it seems more elegant. What's the performance difference like? I'm assuming it's not too dissimilar to the brute force because the VM script is pretty quick to execute.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1u00i97/2020_day_8_in_review_handheld_halting/oqf7gz3/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oqf7gz3)</sub>

> **[u/ednl](https://www.reddit.com/user/ednl/)** · Jun 8, 2026, 22:11 UTC
>
> Yeah, I got ~3.5 µs by a) doing one run for part 1 while setting visited, b) collecting visited jmp/nop that don't have argument +1, c) flipping them from back to front. https://github.com/ednl/adventofcode/blob/main/2020/08.c (predefined number of lines, not counting reading from disk, and 1000 internal loops)
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1u00i97/2020_day_8_in_review_handheld_halting/oqj7jtp/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oqj7jtp)</sub>
>
> > **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Jun 8, 2026, 22:26 UTC
> >
> > That sounds \_exactly\_ like my own solution. 😄
> >
> > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1u00i97/2020_day_8_in_review_handheld_halting/oqja5cg/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oqja5cg)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Jun 9, 2026, 14:38 UTC

I've done some more testing of an analytical solver which starts from the end and colors instructions that will terminate the program, basically tracking backwards past acc and nop instructions, as well as any jmp which hits an already colored instruction.

The problem is that on my two or three attempts so far, this is consistently slower than the brute force method both I and [u/ednl](https://www.reddit.com/user/ednl/) first implemented.

With the same 1000 iterations as him, I'm getting 4329 ns (+/- 10) on my Acer x64, while the coloring alone takes longer than this. 😞

I do replace all jmp/nop +1 instructions with acc +0 during the initial parsing...

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1u00i97/2020_day_8_in_review_handheld_halting/oqndj31/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oqndj31)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Jun 8, 2026, 18:45 UTC

I actually started to write an instruction-coloring algorithm, exactly the way you did, but I started by optimizing the input parser (converting all instructions to a pair of name (0,1,2 for nop/jmp/acc) and delta).

On the part1 run I saved the Vec&lt;bool> of visited instructions, then I started from the end of the code and toggled each candidate: This ran in 5.0 us, so the analytical approach would probably not be a \_lot\_ faster?

BTW, among the optimizations I tried and discarded was a hack where I changed all "jmp +1" instructions into "acc +0", I had 16 of these in my input, but only 3 that occurred after the jmp that I needed to toggle, so this wasn't a win for me. 😞

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1u00i97/2020_day_8_in_review_handheld_halting/oqi0o59/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oqi0o59)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Jun 8, 2026, 20:15 UTC

I pondered upon other possible optimizations, one was to introduce a new sum +n/jmp +m combo instructions, so that all runs of acc operations (including those that started out as jmp +1 or nop +1) could replace the leading ones with a add of the sum of the remaining acc ops and a jump past them:

This would be easy to do starting at the back: If this is an acc and previous one was the same, sum them and add one to the starting +1 skip distance. Later on, any jump into such a slide would only have to execute a single instruction.

HOWEVER, if we run such a slide and then later one should terminate because we hit somewhere in the middle of it, it would not be detected before the end, so the accumulator sum would be wrong. 😞

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1u00i97/2020_day_8_in_review_handheld_halting/oqikc6v/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oqikc6v)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jun 10, 2026, 12:30 UTC

Fairly easy to solve part two with O(n\^2) work (set a different instruction to its toggle, then run and see if you have a loop, reusing the part 1 code).  More interesting to realize you can solve part two with O(n) work.  Start by running the program without tagging memory; but every jmp or nop behaves as if you do the opposite action and turn tagging on. Then follow that branch of execution until you run to the end or attempt to execute a tagged instruction. Because the tags are shared between all speculative execution forks, if two or more paths converge into the same infinite loop, the second time reaching that loop will see the tag left over from the first time through that path. If the forked path loops, then the speculative toggling of that instruction was wrong, so proceed with the instruction as it originally appeared, looking for the next instruction to toggle.  In this way, you execute a given instruction at most twice.  Tracing my m4 solution, I only have 630 run() calls (where run() attempts a single instruction) between both part 1 and part 2; out of 619 lines of input.

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1u00i97/2020_day_8_in_review_handheld_halting/oqtqrki/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oqtqrki)</sub>
