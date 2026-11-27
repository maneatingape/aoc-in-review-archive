# \[2019 Day 9\] In Review (Sensor Boost)

`Other`

So we're back in space and working on Intcode on the way to Ceres.  It's nice that Ceres got included.  In the whole kerfuffle of Pluto losing its planet status, people forgot that Ceres had lost it first, and was finally getting some justice by being upgrading to dwarf planet.

Today we finish the Intcode computer with the addition of relative mode and register for it.  This also means that we now need to handle extra space for the program stack.  The examples include a quine, and seeing if we can handle numbers in the 50-51 bit range.  Which is also tested by the input in part 1.

The rest of part 1 is just relative mode address checking where it first sets a bunch of memory with values, then runs a bunch of test calculations on them.  The thing to note here is that Intcode doesn't have a set, it's done by one adding 0 or multiplying by 1, it either order.  Four different ways, picked randomly.  And so the inputs get a little randomized on where key values are with that.  A common feature of my reverse engineered solutions is a function to extract the value from a set instruction.

Part 2 tests our new mode and register in it's main use.  It's for implementing a program stack with stack frames so we can have nice subroutines.  And here it does some heavy recursion to calculate a sequence.  What's that sequence... well, we could look at all the code, or we could get the return address (set before calling in position 0 of the frame... and find the instruction that gets the return values.  Then `grep '^942' | sort | uniq -c | sort -n`:

       1 942     add     0, [1] (14537), >[-1]
       1 942     add     0, [1] (6768), >[-1]
       1 942     add     0, [1] (9919), >[-1]
       2 942     add     0, [1] (4618), >[-1]
       3 942     add     0, [1] (3151), >[-1]
       4 942     add     0, [1] (2150), >[-1]
       6 942     add     0, [1] (1467), >[-1]
       9 942     add     0, [1] (1001), >[-1]
      13 942     add     0, [1] (683), >[-1]
      19 942     add     0, [1] (466), >[-1]
      28 942     add     0, [1] (318), >[-1]
      41 942     add     0, [1] (217), >[-1]
      60 942     add     0, [1] (148), >[-1]
      88 942     add     0, [1] (101), >[-1]
     129 942     add     0, [1] (69), >[-1]
     189 942     add     0, [1] (47), >[-1]
     277 942     add     0, [1] (32), >[-1]
     406 942     add     0, [1] (22), >[-1]
     595 942     add     0, [1] (15), >[-1]
     872 942     add     0, [1] (10), >[-1]
    1278 942     add     0, [1] (7), >[-1]
    1873 942     add     0, [1] (5), >[-1]
    2745 942     add     0, [1] (3), >[-1]
    9919 942     add     0, [1] (2), >[-1]

Clearly lots of small calculations combining up.  Takes about 371k instructions, and my dc version does it in 10 seconds.  What's this sequence?  Well it occurs multiple times in the OEIS.  For example, A097333 and A003410, and is related to A000930 (Narayana's cows sequence).  Which is like Fibonacci numbers, only it's a_n = a_n-1 + a_n-3 (which you might just guess looking at the above).  The answer is ultimately the sum of every third term of this, with a constant added at the end.  It's pretty simple to write a reverse engineered fast solution from that that doesn't involve a VM at all (the first two things that section does is set a stack frame with the depth and the return address to the instruction that adds the constant).

It's only after this day that I finally got into thinking about a module and API for this.  What I did, depends on the language used.

First was Perl, where I went with Perl's loose OOP model.  Typically, it just looks like:

    my $vm = new Intcode( Mem => [@Code], input => \&input, output => \&output );
    $vm->run();

Supply a memory core to work on, and subroutines to run for input (return a value for the machine to assign) and output (get a value as a parameter and do what you want with it).  If the subroutines are very short I just put them in this call.  Since Perl is a scripting language, it feels appropriate that I just put the state stuff in globals for all parts to communicate with.   Scripts will be simple and short, so this doesn't get out of hand.  There are other values that can be set: verbose, stats, dump, and break.  All that data collection and checks add kruft, so I created an Intcode::Fast without them a few days ago.  It can make things twice as fast in some cases, but since none of the VM runs take very long, it wasn't really needed at the time.

For Smalltalk, I went more formal with the OOP.  The IntcodeMachine is created from the code and an I/O device, which is an object of a subclass of the virtual class IODeviceInterface:

    Object subclass: IODeviceInterface [
        input       [ self subclassResponsibility ]
        output: val [ self subclassResponsibility ]
    ]

The module supplies two actual device classes: SimpleIO (basic input and output queue) and AsciiOut (added later, this supports the text problems).  This format is quite nice in some ways, when a problem involves working with a bot, we create a bot IODevice class for it and attach:

    vm := IntcodeMachine from: code device: (PaintRobot new: 0).
    vm run.
    vm device drawGrid.
    ('Part 1: %1' % {vm device painted}) displayNl.

That's part 1 of day 11.  You can also see that I didn't attach a handle to the PaintRobot object.  I let the vm store that, and access the device through the vm (`vm device <message>`).

My dc interpreter was never done with an intent of doing the later problems (I just got around to finally doing this one a few days ago).  It's not refined, it's just functional.  It uses the register stack `-` to provide input:

    perl -pe'y/-/_/;s/,/\n/g' <input | dc -e'1S-' -f- -e'z[1-d3Rr:cd0<L]dsLx[s.d]sI[A~3R1+d;c3Rd2/l$*3R+r1=ISArLA]sA[lAx;c]sP[_3RlPx_3RlPx4R5Rx_3RlAx+3Rr:c]s0[1-_3R]sJ[_3RlPx_3RlPx4R0 6Rx+s.]sB[1+]s+[_3RlPx_3RlPx_3RlAxr4R5R6Rxr:c]sC[[+]l0x]1:O[[*]l0x]2:O[lAxL-r:c+]3:O[lPx+ps.]4:O[[!=J]lBx]5:O[[=J]lBx]6:O[[<+]lCx]7:O[[=+]lCx]8:O[lPxl$++s$]9:O[q]99:O[d;cA0~;Ox1+lMx]dsMx'

And here's the commented source: https://pastebin.com/yGwraRjM

I also had a basic C version started, and I finished that up to day 9.  My model there was to have an opaque struct... you call `intcode_init` to get one, and pass the pointer to it as the first parameter to all the intcode module functions.  Standard C OOP practice, you're not supposed to know or mess with the internals of the struct, just let the API calls do the work.  For input and output support, I was thinking that the machine would break on an empty input queue or output call.  Running the VM would return the opcode that halted things, the outside code could then handle the details before restarting the machine.  It's an approach that I used with my Perl solutions on day 7 and 23... where there's this additional process layer, and it made sense to low level hook like this.  With C, low level hooks are more standard practice.  Although, I suppose I might have eventually gone to using function pointers to input and output functions and made it more like the Perl module.  I just never got that far with it, because Intcode VMs never got extremely taxing (which is the reason I started the C one, just in case).

But, this API design part is part of AoC 2019 that professional programmers jump on and just do (once we notice there's a reason for it and have enough details).  It's not ever asked for in any problem.  But it is something that everyone should have done... but I suspect a lot of people were copying and modifying the same machine and again instead.  Having a good API makes a lot of the Intcode stuff quicker and easier, and with simpler code to look back on.

⇧ **6** ⇩ (100% upvoted) · 💬 **3** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1t82dfa/2019_day_9_in_review_sensor_boost/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1t82dfa>

---

**💬 Comments** (5 archived; Reddit counted 3) · Sort by: **Top**

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · May 19, 2026, 17:30 UTC

Thanks for making me revisit whether to do disassembly analysis! This one was indeed easy enough to decipher out to the recursive function call at the end of part 2; and adding a single peephole to a fixed address relative to the end of the file cut the recursion from 37119 function calls to a single hard-coded result (speedup from 1.8s to 10ms), before the caller adds its constant.  Oddly enough, my input file was not the same number of integers as yours; in fact, my function returned f(27) (21305) while your trace implies that you were only asked to compute f(26) (14537), so making my peephole robust to those sorts of differences was interesting.  But while it's hard to definitively state that my solution is universal (since we aren't supposed to share inputs), I have confidence in my relative-to-end distance computation rather than anything depending on a hard-coded offset.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1t82dfa/2019_day_9_in_review_sensor_boost/ompin1y/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ompin1y)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · May 9, 2026, 17:26 UTC

It's possible to write fully-reentrant functions without the use of opcode 9, just quite a bit more verbose. It's nice that Eric added it, and it's also nice inspecting the [demo of his official compiler](https://github.com/topaz/aoc2019-intcode/blob/master/samples/macros.intcode) to see the ABI he chose: he starts his program by calling `rbo &auto_end` (op 9 with the address of the end of the program serving as the start of the stack), so that the base register serves as the stack pointer from then on.  Then all other uses of rbo are hidden behind his convenience macros.  In the caller context, an instruction like `in ~1` uses opcode 3 to read input into a destination of 1 in relative mode (aka current sp+1), to make user input become the first parameter to the function (a second parameter would be in ~2, and so on).  Next, `@call factorial` is a macro that expands to two intcode instructions and a label: the first instruction copies the absolute return address (learned by the label to be the instruction after the jump) into ~0, then the second instruction does an unconditional jump to the function (that is, the current position of stack pointer is always reserved for storing the address of where the called function should return).  Once the function returns, the caller uses `out ~1` (opcode 4 with source of 1 in relative mode) to output SP+1 as the result of the function (a function can return more than one value, using ~2, and so on).  Eric's stack is the last thing in memory, so essentially unlimited in size (in practice, my day 17 input file needs more than 2000 but less than 2100 bytes in the stack).

On the callee side, Eric's compiler uses `@fn 1 factorial(n) global(tmp)` for the boilerplate to start a function, and does not permit nested functions.  There's quite a bit to unpack there, but it basically outputs only one instruction: `rbo $stack_size` to increment the stack pointer by the frame size needed by the function body.  And what is that frame size?  Well, reading the source, his function declaration first states how many return slots to permit (factorial returns one value) and creates temporary label(s) valid during the body of the function; return0 becomes ~-$stack_size, return1 becomes ~-$stack_size+1 (leaving the return value at ~-$stack_size-1). Then it reserves up to three groups of labels that can be used in the function body: parameters (those named in group after the function name, starting at ~-$stack_size), locals (in the example file, factorial doesn't have one, but fib does) starting at ~-$stack_size+size_params and ending at ~-1, and globals (names which point to memory outside the function, no stack size reserved).  $stack_size is thus the number of parameters and locals.  Eric also has a set of convenience labels pass0 for ~1 and so on (parameters to pass to a sub-function call).  When the function is complete, `@endfn` expands to two instructions: `rbo -$stack_size` to roll back the stack frame, then `@jmp ~0` to do an unconditional jump to the address stored at the top of the stack (which is what the caller wrote into place before jumping to the function).

Knowing this pattern makes it easier to disassemble the various Intcode puzzles, if you are interested in peeking inside the black box.  None of the 2019 puzzles requires disassembly (unlike some other years where if you did not do some sort of rudimentary peephole optimizations, but just ran bare VM instructions as a black box, you had no chance of timely completion), but I found it quite fun to do; when we get to day 25, I'll mention more about how I made my solution generic to any input file by intentionally hacking the intcode program to rewire motion between rooms.

When I was developing HenceForth (a Forth implementation on top of Intcode), I inherited a [code base from Lukas Himbert](https://git.sr.ht/~quf/advent-of-code-2019/tree/trunk/item/intcode/hence/hence.icpp) that had a totally different ABI, and did not use opcode 9 at all.  Forth is interesting because it needs two stacks, not one: the data stack (where you pass arguments and read results in caller context) is separate from the return stack (where the compiler stores the return address, and also where it places storage needed for reentrant tasks such as DO loops).  Since at least one of the stacks needs manual management, Lukas decided it would be easier to manipulate both manually.  His solution was to maintain two arrays in memory: \*ds and \*rs, where array+0 holds the current size of the array, array+1 holds the first entry in the stack, array+2 holds the second, up to a fixed size (he picked 32 entries for ds and 64 for rs) - which is different than the unlimited stack of Eric's compiler.  Then Lukas' stack access was a multi-instruction affair, such as: 101,1,\*ds,\*ds to grow the stack by one position, 101,\*ds,\*ds,\^+3, to copy the address of the stack plus the contents of ds[0] into the relative location 3 slots forward (aka self-modifying code that writes the current absolute address of the top of the stack in the next instruction), then 101,1,\^-3,addr to store the addition of 1 + contents of the address just modified by the earlier instruction to a destination address.  It also meant that every return from a function took multiple steps: first, an unconditional jump 1105,1,\*return to jump to the common handler, then that handler does a self-modifying code update to copy the return address off rs, adjust the size of rs, and finally jump back to the caller.  In my [later edits to Henceforth](https://repo.or.cz/henceforth.git/blob/HEAD:/intcode/hence/hence.icpp), I changed the ABI slightly for more speed, and use opcode 9 for ds (in Forth, ds changes more frequently than rs), so every push or pop to the data stack uses 109,1 or 109,-1, and reads become simpler with 2101,1,1,addr (to store 1 plus sp[1] to addr); although writes still need self-modifying code (one instruction to load the address where to write something into the next instruction, then the next instruction to actually utilize that address).  I also revamped from the caller always incrementing rs (and thus all functions have to jump through a boilerplate \*return) to instead having a global \*next that contains the address of the return spot; callers do 1101,0,\^+5,\*next,1105,1,func to call a function; a leaf function can do 105,1,\*next to return without any intermediate trampoline, and a more complicated function is compiled with a header and footer, where the header uses 1101,0,<sup>5,\*enter-next,1105,1,\*enter</sup> and the footer uses 1105,1,\*exit, with the logic for storing and retrieving \*next into \*rs is encapsulated in the helper functions (this sped up execution of leaf functions that no longer have to manipulate the return stack).

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1t82dfa/2019_day_9_in_review_sensor_boost/okust84/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_okust84)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · May 9, 2026, 18:52 UTC

Looking back I either did not write an initial Perl solution, or I've managed to lose it. :-(

My Rust code is still using the same struct Cpu {} to encapsulate the VM state, but here I went to the trouble of writing a full disassembler which probably means that I had some issues getting the new relative/base register address mode correct.

I kept the original Vec&lt;i64> for one-way IO lists and VecDeque&lt;i64> for those that could be accessed from both ends. Runtime 2+ ms so no reverse engineering attempts here.

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1t82dfa/2019_day_9_in_review_sensor_boost/okv9qmp/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_okv9qmp)</sub>

> **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · May 13, 2026, 22:43 UTC
>
> Oddly enough, there's no original Perl solution in my day 9 directory either.  There's the reverse engineered one from much later, and a shell script using the Perl module using command script:
>
>     ../Intcode/intcode.pl -i1 input
>     ../Intcode/intcode.pl -i2 input
>
> What this tells me is that my initial Perl solution from the day is the original Intcode.pm file.  When I brought in version control later, the file from day 9 had been moved to the Intcode directory, leaving only the script.   But the early days had legacy original versions left around, along with a separate module version (that were written after the module was done as a way to test and apply it).
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1t82dfa/2019_day_9_in_review_sensor_boost/olnnjkq/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_olnnjkq)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · May 9, 2026, 19:31 UTC

Write-only registers are weird - there's no way for an intcode program to learn what value the base register has at runtime, which means in-code debugging of hand-written intcode that takes advantage of op 9 is hard without baking in some debug features into your intcode machine (such as an opcode 10 to read the register value into a location). Good thing opcodes 10-98 are available if you want to extend intcode. But once again, without introspection, there's no way for an intcode+ program to learn what extensions you added without using one of those extensions. If you ever design your own instruction set or VM, put some more thought into forward compatibility than intcode did. (I'm a fan of RISC-V and it's extensible instruction set). Of course, for advent of code, forward compatibility was not the driving design factor, but rather black-box puzzle generation. Eric's synacor VM was another interesting design, and probably a bit easier to write programs in than intcode.

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1t82dfa/2019_day_9_in_review_sensor_boost/okvh3ad/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_okvh3ad)</sub>
