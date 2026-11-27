# \[2018 Day 16\] In Review (Chronal Classification)

`Other`

Having finished with hot chocolate, we're back to slipping through time, and the alliterative word this time is Classification.  As in we've got a little logic problem to identify things.  Which is the machine language of our wrist device so that we can ultimately stop slipping and go home.

And so we get the part 1 of the assembly problems of this year.  We've got a good number of instructions this time... but that's really due to the fact that register and immediate mode versions are being treated separately.  Because the input is the machine code, this makes sense.  An assembler would normally interpret `add` and use the correct machine code depending on the modes you use on the parameters.  But here, we're starting from the other side.  We need to find both "add"s and distinguish them ourselves (and for logic puzzle sake, we can't assume that there will flags in the bits of the opcodes).

The input is in two sections.  The first is a series of tests... we're given instructions and before and after registers for them.  For part 1, we want to know how many of these match the behaviour of 3 or more opcodes.  And so I did my usual, dispatch hash table of all the opcodes:

    my %Op_codes = (
        'addr' => sub { my ($a,$b,$c) = @_; $Reg[$c] = $Reg[$a] + $Reg[$b] },
        'addi' => sub { my ($a,$b,$c) = @_; $Reg[$c] = $Reg[$a] + $b       },
        ...

Then it's just a matter of trying them all on all the tests.  Check the registers and count.

For part 2 we need to solve what the instructions actually are and run the code part of the input to validate.  It's not a particularly hard logic problem... I just looped through, found the ones that only have one option, assign it in a solution table, and delete it as an option for any of the others.  It only takes a few passes.  It's not like this requires any more advanced logic tactics (like sudoku double pairs).

I will note that initially I just output the table to look at it, and then solved it by hand and hardcoded the result.  It was only after submitting the answer that I actually automated things.  I guess I just wanted to solve it myself.

⇧ **1** ⇩ (60% upvoted) · 💬 **3** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1sn02t9/2018_day_16_in_review_chronal_classification/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1sn02t9>

---

**💬 Comments** (4 archived; Reddit counted 3) · Sort by: **Top**

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Apr 16, 2026, 11:25 UTC

Per my git history, I got my part 1 star without even looking at opcodes (parsing just 3 out of 4 ints per instruction line, then throwing all 16 ops at it); I obviously had to refactor that for part 2. But part 2 was enjoyable with figuring out how to run the program with double indirection. in C, I settled on `switch (map[op])` after populating map with the operation numbers that matched my case labels.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1sn02t9/2018_day_16_in_review_chronal_classification/ogi24ao/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ogi24ao)</sub>

> **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Apr 16, 2026, 13:31 UTC
>
> I went with a map of indices to function pointers, but the indices are so small that next time I'll just be going with an array of function pointers.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1sn02t9/2018_day_16_in_review_chronal_classification/ogiocij/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ogiocij)</sub>

---

**[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Apr 16, 2026, 13:28 UTC

This was a lovely twist on the VM puzzle flavour, very enjoyable. I'll bet the input was a bit of a pig to produce though! You need enough ambiguity so that it's not just a trivial 1:1, but not so much that you end up requiring backtracking.

There's almost certainly fancy ways to solve this one with Algorithm X, or with SIMD bit twiddling, but it's such a small set of instructions that just sweeping through assigning cases whenever there's only a single option left is more than fast enough.

I was curious how "on the edge" the input was in terms of solvability and my input seemed pretty robust. Deleting any combination of 2 reference samples the puzzle remains solvable, so there's clearly a chunk of redundancy in there.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1sn02t9/2018_day_16_in_review_chronal_classification/oginw9s/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oginw9s)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Apr 20, 2026, 17:50 UTC

I was pleasantly surprised by how readable my old rust code was!

Similar approach to the rest of you probably, i.e. an exec() function which used a match (switch) statement for the 16 possible instructions, with an initial assert!(opcode < 16). Part1 just tried them all while counting matches, then for Part2 I looped a number of times, removing any instruction with just one possible match.

Since this finished with no multi-choice situations the easiest solver was sufficient.

About 1.7 ms on my Surface, so probably just over 1 ms on my regular (Asus) machine.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1sn02t9/2018_day_16_in_review_chronal_classification/ohasjnq/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ohasjnq)</sub>
