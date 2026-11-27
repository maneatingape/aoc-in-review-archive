# \[2019 Day 23\] In Review (Category Six)

`Other`

Having repaired the hull, we now work on rebuilding then network.  And so we get another multi-process Intcode problem.

Up until this point, my day 7 solution was an enigma... this weird little thing that didn't use my standard Intcode module at all.  Getting a second multi-process problem meant I finally added, not the multi-process functionality, but the ability to build that functionality on top of the module.

And that was done by implementing the ability to have the machine break on input.  So I built the processes in a table:

    foreach my $pid (0 .. PROCESSES - 1) {
        $Proc[$pid]{inq}  = [$pid];
        $Proc[$pid]{outq} = [];
        $Proc[$pid]{vm}   = new Intcode( Mem => [@Code], break => OP_IN,
                                         input => \&input, output => \&output );
        $Proc[$pid]{running} = 1;
    }

And run the entire machine with:

    while (1) {
        my $op_code = $Proc[$pid]{vm}->run();
    
        if ($op_code == OP_IN) {
            &yield() if (!$Proc[$pid]{inq}->@*);
        } else { # OP_HALT
            $Proc[$pid]{running} = 0;
            &yield();
        }
    }

Co-operative multitasking.  Where processes have complete control until they `&yield`, which runs the scheduler.  In this case, they hand things back if they have nothing in the input queue or have halted.  Of course, a process doesn't really block on input, so the trick here is that when the process runs again, it's always forced to run at least one instruction before breaking a second time (and that instruction will be the OP\_IN it broke on).  This means that if the process still has no input when the scheduler comes back to it, its then forced to send `-1`.

Part 1 is done by the output handler, which buffers output in its queue until it has a message to send (3 items).  That's either to the NAT, or to another process' input queue.

Part 2 is done in the scheduler.  When pid 0 is chosen, it checks if all other processes are idle (dead or waiting), and if so, it handles the check for part 2 (and sending the message).

Overall, a simple little multitasking OS that was fun to write.  And then I went back to make day 7 use the same break feature and the standard module, making everything using the same library.

As for what this does, I never reversed engineered it myself.  Beyond that it starts with getting an input, adding that to 11, and using that to reference a jump table between 11-60 (which is followed by a bunch of 0s... there's also a big table of binary bits in there that really sticks out).  So the code is a bunch of small routines, which apparently send constants, add/multiply/divide values, and calculate some cubic polynomial.

Here's a thread on it:  [https://www.reddit.com/r/adventofcode/comments/een9mk/2019\_day\_23\_part\_2\_what\_is\_the\_network\_computing/](https://www.reddit.com/r/adventofcode/comments/een9mk/2019_day_23_part_2_what_is_the_network_computing/)

⇧ **2** ⇩ (100% upvoted) · 💬 **1** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1tldj1y/2019_day_23_in_review_category_six/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1tldj1y>

---

**💬 Comments** (3 archived; Reddit counted 1) · Sort by: **Top**

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · May 23, 2026, 11:44 UTC

When working on my barem4 implementation, I found that thread and used it to optimize my runtime while still treating intcode as a black box. Since the network as a whole is computing one of the fixed points of a cubic function, and since the fixed point it is computing happens to be -3 times the x*x coefficient, my faster runtime involves passing -1 to all nodes to start outputs while adding each node to the work queue, then running the network in topological order (any node that outputs adds one or more nodes to the work queue, and a node popped from the work queue passes in all backed up input, if any, then runs until a breakpoint at the next input request) until the work queue is empty. At that point, part 1 is complete. For part 2, I then pass n255.x,1 (rather than n255.x,n255.y) as inputs to node 0 to force it to expose 6 triples of output parameters in the sequence 1 (to the x term of the cubic), 2 (to the x*x term), and 3 (to the x*x*x term). Next, I feed just the two outputs to the x*x node and run until it produces two triples. The y value of that second triple IS -3 times the answer. So, in just 2+4 inputs and 9+6 outputs after part1, I have the part 2 answer. That hack cut my m4 runtime from 3.0s to 390ms.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tldj1y/2019_day_23_in_review_category_six/onew2ll/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_onew2ll)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · May 25, 2026, 20:17 UTC

This is one of my slowest Rust solutions, taking 13 ms on the Surface:

The code is similar to [u/musifter](https://www.reddit.com/user/musifter/) in that I simply create one main plus 50 secondary Cpu instances and run them in a big loop, with the IO operations being the natural point to yield to the next.

I remember being tempted to write a cross-compiler for Intcode to Rust, the main problem was how to handle any self-modifying code, it would probably have to be start with a tracing run of the interpreted code just to detect which parts could safely be handled that way.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tldj1y/2019_day_23_in_review_category_six/onuk95h/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_onuk95h)</sub>

> **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · May 27, 2026, 12:57 UTC
>
> I got a nice 3.5x speedup by changing a single instruction in intcode to a peephole optimization, without any other changes to the rest of my logic on how the 50 instances are called. First, I searched the intcode for all spots 109,x - the ABI used by Eric's compiler brackets function calls (entering a function uses 109,positive, exiting a function uses 109,negative,210\[56\],\[10\],0).  Only one of the functions, starting at address 436 (at least I'm assuming that address is constant across all inputs, as it matched both mine and [Eric's sample](https://github.com/topaz/aoc2019-intcode/blob/master/samples/day23.intcode)), uses 8 slots of the stack. Tracing the value of mem(base+1) and mem(base+2) on entry and exit to that function shows that it is performing integer division. So I replaced mem\[436\] with a custom opcode that does the same division stored into mem\[base+1\] then immediately jumps to the location in mem\[base\], and my program instantly runs a lot faster.
>
> I got even more speedups by exploiting the analysis of what the 50 nodes are doing, so that part 2 can be executed with just a few highly-targeted inputs rather than settling the full network, but even without that part 2 speedup, my part 1 solution calls the integer division routine enough times that my one-instruction overwrite was a nice speedup.
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tldj1y/2019_day_23_in_review_category_six/oo5xfxl/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oo5xfxl)</sub>
