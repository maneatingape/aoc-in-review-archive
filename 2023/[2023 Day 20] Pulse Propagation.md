# \[2023 Day 20\] In Review (Pulse Propagation)

`Other`

With the parts found, and the machines fixed, next up is the boot sequence.  And so we have a circuit problem.  Cables connecting modules, sending pulses between them, and a button to push to start it.  Also a warning to never push the button again until after the pulses stop.

Reading the directions we find flip-flops, which are bits of memory, and conjunction modules, which are NAND gates (and [functionally complete](https://en.wikipedia.org/wiki/Functional_completeness)... which includes being an inverter (which the Easter Egg informs us was almost a separate thing, giving a little insight to development)).  And so just knowing that, I can already see that this could be a very interesting and complicated machine.  For the simulation there is a bunch of rules/clarifications on how to do this asynchronous machine.  There isn't a state-wide clock and turns, so the pulses take turns in a queue (so they spread breadth first).  And the pulses are describes as high and low, as that's how 1s and 0s are in hardware... a zero voltage is the ground state (binary logic is: high, low, ground, and don't-care... in yes/no question terms that's: yes, no, mu, and meh).

Part 1 wants us to just get the number of high and low pulses sent after the button has been hit 1000 times.  So naturally, to see part 2 (which I suspected was going to involve cycles and hitting the button a lot), I just used a loop to do that, and counted them at the top of the queue loop:

    # broadcaster is honourary flip-flop, always starts high
    $Circ{broadcaster}{state} = 1;
    my @queue = ([0, 'broadcaster', 'button']);
    
    PULSE:
    while (my $pulse = shift @queue) {
        my ($bit, $targ, $src) = @$pulse;
    
        $pulses[$bit]++;
        next PULSE  if (!defined $Circ{$targ}{type});   # output only nodes
    
        if ($Circ{$targ}{type} eq '&') {  # NAND
            $Circ{$targ}{$src} = $bit;
    
            my $state = int !(reduce {$a & $b} (1, map {$Circ{$targ}{$_} // 0} $Circ{$targ}{in}->@*));
            push( @queue, map { [$state, $_, $targ] } $Circ{$targ}{out}->@* );
    
        } else {  # flip-flop or 'b'roadcast
            next PULSE if ($bit);
    
            my $state = $Circ{$targ}{state} = int !($Circ{$targ}{state} // 0);
            push( @queue, map { [$state, $_, $targ] } $Circ{$targ}{out}->@* );
        }
    }

Part 2, makes use of the output node: `rx`, which is the machine to send the sand down to Island Island.  It turns on when it gets a low pulse.  We want the lowest number of presses (suggesting cycles) to do that (with a warning to reset the machine).                                                                                                                                                     

As stated, this machine is potentially capable of a lot.  And so that prompts me to reverse engineering and specializing the code.  So looking at the actual input, there are 48 flip-flops (so the answer can be expected to be on that scale... and mine does require a 48-bit unsigned).  So the brute force attempt I had started "just in case" wasn't going to complete very soon, and could be stopped.  I messed around looking at patterns with the flip-flops a little bit, but then moved on to the NAND gates.  

There are only 9 of them... one leads into rx (and thus is an inverter).  Leading into it are 4 other NAND gate inverters, and the remaining 4 NANDS each lead into one of those (but are actual NAND gates, with multiple flip-flops in and out).  So with that determined, I wanted to see when the four key inverters get triggered, and simulated that.  And each does on a prime number of pushes (all four are primes about 4000).  So I multiplied them and submitted for the answer, which was correct.  Then I wrote the code to collect them and threw on an `lcm` for safety.  Technically, I should properly confirm that the state is looping, but still haven't bothered.  But as part of my input I do dump the memory state for fun:

    say "Memory: ", map {$Circ{$_}{state}} sort grep {$Circ{$_}{type} eq '%'} keys %Circ;

If I was looking for efficiency, I probably would have arranged that first, and just stored the flip-flops as a 48-bit numbers and do bit twiddling for the pulses.  And maybe I should do that for the Smalltalk version as it takes a few seconds to do 4000 pushes with the components in a Dictionary.  But that code does use some actual OOP stuff though... it has a virtual Gate class for an interface that FlipFlop and NANDGate implement.  And so the actually process loop sees everything the same.

This was a fun day.  I guess at this point, this takes the place of an assembly VM problem, as those had been largely played out.

⇧ **4** ⇩ (100% upvoted) · 💬 **10** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1wl8vio/2023_day_20_in_review_pulse_propagation/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1wl8vio>

---

**💬 Comments** (10 archived) · Sort by: **Top**

---

**[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Sep 20, 2026, 07:13 UTC

Another day solved with the help of one of the online versions of graphviz (https://dreampuf.github.io/GraphvizOnline). Such a useful tool to see helpful structures in the input, and having an online version available is super convenient.

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wl8vio/2023_day_20_in_review_pulse_propagation/pax095d/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pax095d)</sub>

> **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Sep 20, 2026, 16:43 UTC
>
> There's better problems for that.  For this one `grep '^&' input` is pretty much all the visualization that's needed.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wl8vio/2023_day_20_in_review_pulse_propagation/paznfxr/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_paznfxr)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Sep 20, 2026, 09:16 UTC

My Perl was similar to [u/musifter](https://www.reddit.com/user/musifter/) (as usual) but a bit less elegant. It takes a fraction of a second to directly simulate the 4000+ pushes needed to find the 4 separate primes and multiply them.

This is another puzzle where it would be fun to cross-compile the input into Rust or C, I suspect major parts of the diagram would collapse into constant expressions.

I'm thinking of turning each gate into a class with internal state to handle multiple inputs as well as detecting an output change. The single input/single output inverter gates would end up inlined as "input \^ 1", while multi-input NAND need a bitmap of inputs and the output something like "new\_out = inputs & all\_bits != all\_bits; if (new\_out != out) {out =new\_out; propagate()".

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wl8vio/2023_day_20_in_review_pulse_propagation/paxf1if/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_paxf1if)</sub>

> **[u/ednl](https://www.reddit.com/user/ednl/)** · Sep 20, 2026, 10:04 UTC
>
> Not sure you've seen yet what the structure is but here's a hint: what's a common thing you build with connected flipflops? Answer: &#8203;<details><summary>Spoiler</summary>It's a binary adder. I don't think the preprocessor would be able to deduce that so I don't know if there's much of any speedup compared to just executing. Of course Maneatingape's solution takes full advantage and simply multiplies the added numbers.</details>
>
> <sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wl8vio/2023_day_20_in_review_pulse_propagation/paxkqoq/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_paxkqoq)</sub>
>
> > **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Sep 20, 2026, 11:09 UTC
> >
> > I would describe the flip-flop chains as &#8203;<details><summary>Spoiler</summary>resettable counters, not adders. When not reset, each flop toggles twice as slowly as its input; the most significant bit is closest to rx. The output conjunction collects a toggle when a specific bit pattern of ones is reached (a 12-bit prime per chain), and the feedback path to all the other bits is what allows the clean reset of the counter to 0 rather than completing the full 2\^12 cycle you would have without reset feedback.</details>
> >
> > I still find it funny that even though my degree was in electrical engineering, and so I readily recognize this circuit once I view the graph, I never actually viewed the graph when getting my stars. Rather, I just treated the system as a black box and looked for patterns on which clock cycles the four inverters feeding rx were firing, without examining why they were periodic. Once I realized each inverter had its own prime cycle, the LCM via multiplication was easy. But now I want to go back and speed up my solution to exploit the circuit layout, rather than my current 3-second emulation of every signal until all four inverters have toggled.
> >
> > <sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wl8vio/2023_day_20_in_review_pulse_propagation/paxsyao/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_paxsyao)</sub>
> >
> > > **[u/ednl](https://www.reddit.com/user/ednl/)** · Sep 20, 2026, 11:36 UTC
> > >
> > > Oops, that's what I meant of course. +1 is add, I suppose, got my terminology mixed up.
> > >
> > > <sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wl8vio/2023_day_20_in_review_pulse_propagation/paxwtfm/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_paxwtfm)</sub>
> >
> > > **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Sep 20, 2026, 13:24 UTC
> > >
> > > I did understand while initially solving it that it had to be &#8203;<details><summary>Spoiler</summary>a set of counters, and that by inverting one or more bits, the final multi-input NAND would act as a comparator that triggered only when the count equaled the target value. The problem would be to decompile the chains leading to the input gates in order to directly compute what the target would be for each of them.:-)</details>
> > >
> > > <sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wl8vio/2023_day_20_in_review_pulse_propagation/payf07n/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_payf07n)</sub>
> >
> > > **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Sep 20, 2026, 13:27 UTC
> > >
> > > BTW, in my 2023 Perl code I did short circuit the evaluation, so that after 1000 presses to collect the counts, I just multiplied out the four primes. Commenting out this early return would let it run until the final prime was generated, taking about 3 x longer. (Not 4 x since the initial parsing also needs some time.)
> > >
> > > <sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wl8vio/2023_day_20_in_review_pulse_propagation/payfkzx/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_payfkzx)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Sep 21, 2026, 03:21 UTC

Let's hope those pulses settle out quickly. If you push the button once every nanosecond, your 48-bit answer is still on the order of three days in elapsed time. Anyone brute forcing this rather than finding the LCM of the four independent cycles will take just as long as the poor elf tasked with repetitive button pushing.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wl8vio/2023_day_20_in_review_pulse_propagation/pb3e7ie/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pb3e7ie)</sub>

> **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Sep 21, 2026, 05:50 UTC
>
> I'd say to get a digital index operator like George Jetson to do it, but then I remember that sometimes it was a big deal for him to push a button once.  I figure he has his job because the Mr. Spacely was required to have a human in the loop in his sprocket factory.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wl8vio/2023_day_20_in_review_pulse_propagation/pb3zsfu/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pb3zsfu)</sub>
