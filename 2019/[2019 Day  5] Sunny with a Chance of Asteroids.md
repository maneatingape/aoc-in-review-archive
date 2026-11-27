# \[2019 Day 5\] In Review (Sunny with a Chance of Asteroids)

`Other`

So we're back in space on the way to Mercury.  Being in space means working on Intcode now, and "on the way to Mercury" means we need to work on the thermal regulation part of life support.

Today is just getting most of the Intcode machine done.  Part 1 deals with I/O and immediate mode (and negatives... something that was important for the version I did the other day in dc).  Part 2 is flow control, which will be done with comparison opcodes and jump instructions.  Intcode machines use C Booleans... the comparisons return 1 or 0, but any non-zero counts as true for the jumps (making them more powerful).

The use of "decimal" bitflags for flagging the mode types is interesting.  But it also really helps with reverse engineering.  You look at a list of Intcode values and 4-5 digit numbers that begin with a bunch of 1s and 2s (followed by a 0 in the tens and a final non-zero unit) stand out, allowing you to eyeball where there is code and where there is data.

The input is simply a test suite that goes through all the combinations.  Ultimately my solution for day 5 ends up being:

    intcode.pl -i1 input
    intcode.pl -i5 input

Basically, I embedded my Intcode module into a script to execute Intcode from the command line.  It'd be a few days before I did that in 2019, after which it was very handy just for poking at an input while reading the problem.  It is also has many flags, including the ability to trigger outputting debug information.  I still haven't done an actual disassembler, I just use debug disassembly of the execution to look at things (which has the benefit of also showing current values).

The first part of the code naturally redirects for the different parts.  The fact that part 2 requires sending a "5", which is the value of a jump opcode suggested that it was using self modifying code to do that.

Part of my debugging output is to assign labels to any location that gets output to.  For part 1, those are:

    $a          225         Input, then no-op testing (skipping over data... like with day 2)
    $b            6         Location of third intruction: used for switching parts
    $c          224         Various checksum calculations
    $d          223         Calculating part 1 value

The answer is calculated by shifting $d (with *8) and then adding $c to it.  $c should be 0 after any test, and a constant in the range of 1-4 is added.  If I do a grep for add lines assigning to $d and read off the $c values being added, that's my answer in octal:

    34      add     $d (0), $c (2), >$d
    56      add     $c (1), $d (16), >$d
    82      add     $d (136), $c (4), >$d
    108     add     $c (3), $d (1120), >$d
    ...

(Note that I added `$` to labels and `>` to output parameters for easy grepping.)

Part 2 doesn't a similar thing with binary.  The accumulator is shifted by a bit (*2) and 1 is added or not depending on a jump (which is what part 2 is testing).  Those 1s make are your answer in binary.  It's not critical to add in intermediate checksums here, because if things go wrong with flow control, you're almost certainly not accidentally slipping into the correct answer.

An interesting thing I just noticed today (I don't think I noticed it before) was that the second of the code from 223-237 is mostly 0s (that's where the variables are, as we've seen).  More aren't used, but the value at 226 is 677.  So I grepped for that.  And found it's used in a lot of tests (it's a constant and never gets written to... so it never got a label or attention before from me), and the address 677 is the last one (after the halt).  A data value containing 226.  So we have two locations pointing at each other.  Exactly the sort of thing you want for testing the modes and comparisons.  I hadn't really paid much attention to what the tests were, because my code worked the first time.

I know some people had a bit of rough time with getting this to work.  I seem to recall that part of that is the difference between an lvalue and an rvalue.  If you have studied languages or compilers, that's something you know about.  Lvalues are assigned to (addresses), rvalues are the assigned (data)... meaning parameters you set to, even though they have the same mode as ones you get from, are treated differently.  Basically, the lvalue position mode and an rvalue immediate mode are the same in terms of indirection (the value at IP+parameter).  So I can certainly understand people getting messed up on that.   Even though it would be an issue on day 2, I think it's much easier to miss that there.

So, just a day to get bulk of the Intcode machine going.  It does give time just to work on it, but also, I remember back in 2019, I still wasn't expecting much use from this (it wasn't clear that you should be working on a solid implementation yet... I was thinking maybe a day or three later on).  And so, I still had the opcodes in a hash:

    my %Op_codes = (
        1 => sub { my @p = &parms(2, 1, shift); $Mem[$p[2]] = $p[0] + $p[1] },
        2 => sub { my @p = &parms(2, 1, shift); $Mem[$p[2]] = $p[0] * $p[1] },
    ...

Later that becomes an array... not of subroutines but of structures that contain things like information on the parameters types (instead of each parsing its own).

⇧ **3** ⇩ (81% upvoted) · 💬 **4** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1t4cb3k/2019_day_5_in_review_sunny_with_a_chance_of/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1t4cb3k>

---

**💬 Comments** (6 archived; Reddit counted 4) · Sort by: **Top**

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · May 5, 2026, 21:18 UTC

My Rust code for Intcode was extremely "by the book", just implementing the modes and rvalue/lvalue readers/writers. In hindsight, the splitting of instructions into leading digits and two-digit opcode could have been cached, or saved directly from the input list.

Runtime (Surface) 22 us with zero optimizations.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1t4cb3k/2019_day_5_in_review_sunny_with_a_chance_of/ok4uze4/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ok4uze4)</sub>

> **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · May 6, 2026, 06:52 UTC
>
> I was having exactly the same sort of thoughts yesterday when looking over the VM; perhaps storing a second array of BCD-ish encoded instructions would save time on the repeated opcode and mode extractions, turning them into shifts and masks instead of divs and mods.
>
>
> I haven't done any checks to see if any of the puzzles use self modifying code yet though.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1t4cb3k/2019_day_5_in_review_sunny_with_a_chance_of/ok7fe7k/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ok7fe7k)</sub>
>
> > **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · May 6, 2026, 10:14 UTC
> >
> > For my implementation of Intcode in barem4, I created a generator function. Given a single op-code value, it generates 27 different opcode macros (catering to day 9, with 3 modes per digit across 3 digits), at which point the overall machine has 27\*9+1=244 non-default entries in a lookup hashtable, with each entry providing a structure holding the actual operation and three mode values with no further decoding needed at runtime (even though some of those entries are not actually used in a valid program).  This change alone cut my barem4 runtime for day 9 from 19 minutes down to 1m45s, in part because division is painfully slow in barem4 but macro lookups are a conceptually-infinite hashtable; decoding integers at runtime by division is much worse than using addition to pre-create that lookup table with O(1) matching.
> >
> > On the other hand, my Forth implementation didn't have enough spare memory to burn on a 22k table of lookups, and does not have a native hashtable; so there, I instead perform decoding on the fly using a chain of up to 6 > operations to guide which 3 mode ints to stick on the stack while subtracting down to the actual opcode to be found in the 10-item dispatch table.  In fact, since my Forth code is intended to run on HenceForth (my engine for compiling Forth into Intcode, which lacks a native division operator and therefore division is painfully slow because it calls out to a helper function that emulates division by repeated multiply/subtract), anything I can do to avoid division at runtime is important to execution speed.
> >
> > <sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1t4cb3k/2019_day_5_in_review_sunny_with_a_chance_of/ok8267v/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ok8267v)</sub>
>
> > **[u/ednl](https://www.reddit.com/user/ednl/)** · May 7, 2026, 20:42 UTC
> >
> > Yeah, today's intcode program starts with input, then the second instruction modifies the third instruction by adding the input to it, so it becomes ADD for part 1 and JNZ for part 2.
> >
> > I did it like this in C. I shifted the mode values up by one in my code (POS=1, IMM=2) to have the default zero as missing/error value. Of course the table becomes a lot bigger when you add relative mode on day 7.
> >
> >     typedef struct instr {
> >         char opcode;
> >         char parmode[MAXPARAM];
> >     } Instr;
> >     static const Instr decode[] = {
> >         [    1] = {ADD, {POS,POS,POS}},
> >         [  101] = {ADD, {IMM,POS,POS}},
> >         [ 1001] = {ADD, {POS,IMM,POS}},
> >         [ 1101] = {ADD, {IMM,IMM,POS}},
> >         [    2] = {MUL, {POS,POS,POS}},
> >         [  102] = {MUL, {IMM,POS,POS}},
> >         [ 1002] = {MUL, {POS,IMM,POS}},
> >         [ 1102] = {MUL, {IMM,IMM,POS}},
> >         [    3] = {INP, {POS        }},
> >         [    4] = {OUT, {POS        }},
> >         [  104] = {OUT, {IMM        }},
> >         [    5] = {JNZ, {POS,POS    }},
> >         [  105] = {JNZ, {IMM,POS    }},
> >         [ 1005] = {JNZ, {POS,IMM    }},
> >         [ 1105] = {JNZ, {IMM,IMM    }},
> >         [    6] = {JZ , {POS,POS    }},
> >         [  106] = {JZ , {IMM,POS    }},
> >         [ 1006] = {JZ , {POS,IMM    }},
> >         [ 1106] = {JZ , {IMM,IMM    }},
> >         [    7] = {LT , {POS,POS,POS}},
> >         [  107] = {LT , {IMM,POS,POS}},
> >         [ 1007] = {LT , {POS,IMM,POS}},
> >         [ 1107] = {LT , {IMM,IMM,POS}},
> >         [    8] = {EQ , {POS,POS,POS}},
> >         [  108] = {EQ , {IMM,POS,POS}},
> >         [ 1008] = {EQ , {POS,IMM,POS}},
> >         [ 1108] = {EQ , {IMM,IMM,POS}},
> >         [   99] = {HLT, {ERR        }},
> >     };
> >
> > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1t4cb3k/2019_day_5_in_review_sunny_with_a_chance_of/okinvy4/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_okinvy4)</sub>
>
> > **[u/Impossible-Mark8222](https://www.reddit.com/user/Impossible-Mark8222/)** · May 24, 2026, 06:11 UTC
> >
> > Considering BCD-like opcode caching for VM speed; self-modifying code might complicate it. Ironic, composed.
> >
> > <sub>⇧ **0** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1t4cb3k/2019_day_5_in_review_sunny_with_a_chance_of/onk3bq6/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_onk3bq6)</sub>

---

**[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · May 5, 2026, 15:05 UTC

I first started going through 2019 as a context for learning Python and that was mistake #1. Mistake #2 was going "oh neat, coroutines, I'll use those for input/output into the intcode VM". Debugging nightmare.

I swapped over to C++ for my second (successful) attempt at 2019 and I think the best decision I made when wrapping up a common [Intputer](https://github.com/codewhippet/AdventOfCodeWhippet-Public/blob/main/AoC2019/Intputer.h) for the puzzles was making the IO queues explicit for calling code to be able to set up. Hooking up connections between the VMs for [day 7](https://adventofcode.com/2019/day/7) and [day 23](https://adventofcode.com/2019/day/23) was substantially easier than it could have been otherwise.

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1t4cb3k/2019_day_5_in_review_sunny_with_a_chance_of/ok2kors/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ok2kors)</sub>
