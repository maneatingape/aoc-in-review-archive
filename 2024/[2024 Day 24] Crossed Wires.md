# \[2024 Day 24\] In Review (Crossed Wires)

`Other`

Next place to search is the star fruit grove, where we find that they've installed a monitoring device since the incident the last time we were here.  Unfortunately, it's malfunctioning and so we have to fix it.  And so we get a logic wiring problem.

The input consists of two sections.  The first is just a list of the 45 x and 45 y input lines with their values.  The second section is the connections of the circuit which are rules involving two inputs (with three letter labels... no vowels, y is only allowed for the input yNN lines, but w is used this time), a logic gate (AND, OR, or XOR), and an output label.

Part 1 is to just simulate the circuit and get the output.  And so I did the usual taunting of Bobby Tables, and turned the gates into code to eval:

    foreach (@$gate_rules) {
        my ($in1, $op, $in2, $out) = m#(\w+) ([A-Z]+) (\w+) -> (\w+)#;
        my @in = sort( $in1, $in2 );
        $gate{$in[0],$in[1],$out} = "\$wire{$out} = \$wire{$in1} $logic{$op} \$wire{$in2}";
    }

Where %logic is just a lookup table from the words to the operator symbols.

Then I just ran the machine until everything was stable:

    my $done = 0;
    while (!$done) {
        $done = 1;
        foreach my $g (keys %gate) {
            my ($in1, $in2, $out)  = split( $;, $g );
            if (defined( $wire{$in1} ) and defined( $wire{$in2} ) and !defined( $wire{$out} )) {
                $done = 0;
                my @in = sort( $in1, $in2 );
                eval( $gate{$in[0],$in[1],$out} );
            }
        }
    }

    say "Part 1: ", oct("0b" . join('', map {$wire{$_}} reverse sort grep {$_ =~ m#^z#} keys %wire ));

Quick and dirty just to see what could possibly be up with part 2.  Which reveals that this is supposed to be an adder (non-snake).  We manage to deduce that only 4 pairs of output gate wires have been swapped (with no overlap).  So we need to figure out what those are.

I started by writing a little exploration script, that bloated up, and ultimately I used to solve this problem by hand.  One of the first things I added was a print_tree subroutine to do a recursive infix walk from a given node (ie all the zN nodes) and output it, with the output label in front and the gate expression in parens.  

Then to simplify that output, I created a translation table (`%trans`) which allows for replacing node with a string.  The two cases that I do automatically  are the ones involving combining the input lines... `xN AND yN` becomes `bothN` and `xN XOR yN` becomes `addN`, because XOR is "add without carry".  So the bulk of the circuit, as one might expect from an adder, is going to be handling those carries.  And so the expression tree of an output zN node should look like:

            zN
             ^
             |
            XOR (sumN)
           /   \
          /     \
       addN     OR (carryN)
               /  \
              /    \
        bothN-1    AND (rolloverN-1)
                  /   \
                 /     \
         (carryN-1)    addN-1

That `carryN` subtree creates a mess, and so I started manually adding those to the translation table as I spotted them (look for a `(carryN & addN) | bothN` and call it `carryN+1`):

    $trans{vms} = 'carry01';
    $trans{kmq} = 'carry02';
    $trans{vfb} = 'carry03';
    $trans{ngk} = 'carry04';

The end goal being that (except for the start), all output zN should just be `addN ^ carryN`.  When that's not there, there's a puzzle to solve.  For example, after adding carry04 (for my input), I see this:

    z03 (carry03 ^ add03)

    z04 (carry04 ^ add04)

    both05

    z06 (trn (gnw (add05 & knc (hpm (carry04 & add04) | both04)) | gdd (knc (hpm (carry04 & add04) | both04) ^ add05)) ^ add06)

That missing `z05` hash been replaced with `both05`, which should be in `carry06`.  So I look at the `z06` line and I immediately see that `knc` is `carry05`, but `z05` wants that with a `^ add05`, and that's `gdd`.  And so one of the pairs in my input to swap is `z05` and `gdd`.  When I add that to the `%soln` table (which applies the mappings in it to the wires directly, and add the `knc` => `carry05` relabel we found, things smooth out to this:

    z04 (carry04 ^ add04)

    z05 (carry05 ^ add05)

    z06 (trn (gnw (add05 & carry05) | both05) ^ add06)

Which is good, as `trn` is clearly `carry06` so that's the next line to add and `z06` is good.  

This continued until `z37` where the last problem happened.  The second and the fourth were the same problem (basically an & and ^ gate got swapped... a mixup of rollover and sum nodes in the diagram).  The third one was a bit interesting because it was this:

    z19 (carry19 ^ add19)

    z20 (carry20 ^ both20)

    z21 (add21 ^ jgb (cjn (carry20 & both20) | add20))

That `z20` should have the `add20` (from the next line) not `both20`.  But I'd hidden the labels so I needed to grep out the original rules for x20/y20 from the input:

    y20 AND x20 -> css
    y20 XOR x20 -> jmv

And there's the labels I needed.

As I've said before, I do like doing puzzles in general, so although I spent a lot of work doing this by hand, I still enjoyed myself.  I even had fun resolving these again now (although now I can just comment out translations I don't want so it's easier to look around).  I've never actually gotten around to actually coding something to do this automatically.

⇧ **6** ⇩ (100% upvoted) · 💬 **7** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1xdzryf/2024_day_24_in_review_crossed_wires/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1xdzryf>

---

**💬 Comments** (7 archived) · Sort by: **Top**

---

**[u/maneatingape](https://www.reddit.com/user/maneatingape/)** · Oct 24, 2026, 07:49 UTC

This is the solution where I'm the proudest of the...documentation!
Made a nice [ASCII art graph](https://github.com/maneatingape/advent-of-code-rust/blob/main/src/year2024/day24.rs#L16-L40) that's crucial to explain what's going on.

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xdzryf/2024_day_24_in_review_crossed_wires/19rkn5bsnaxcz/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19rkn5bsnaxcz)</sub>

> **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Oct 24, 2026, 08:33 UTC
>
> As you know I typically never look at your code until I'm totally happy with my own, but I made an exception here: That was \_really\_ nice, bravo!
>
> BTW my own approach was to rename all the gates according to their level in the adder and their function, this also makes it obvious when something strange is going on.
>
> PS. If the circuit had mixed up the routing of two identical wires, like an XOR output, from two different levels, then I believe your fast identifier might have had some issues?
>
> <sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xdzryf/2024_day_24_in_review_crossed_wires/19rkp3tz58ew1/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19rkp3tz58ew1)</sub>
>
> > **[u/maneatingape](https://www.reddit.com/user/maneatingape/)** · Oct 24, 2026, 08:44 UTC · edited Oct 24, 2026, 08:51 UTC
> >
> > > If the circuit had mixed up the routing of two identical wires, like an XOR output, from two different levels
> >
> > Yup, the current approach won't detect every possible mixup but seems to work for the inputs provided.
> >
> > <sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xdzryf/2024_day_24_in_review_crossed_wires/19rkpke0pzujk/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19rkpke0pzujk)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Oct 24, 2026, 08:24 UTC

I really didn't like the experience of solving this one, simply because I did \_almost\_ everything right:

I simulated part1 without any eval() stuff, it was still more than fast enough, realized that it had to be a partially broken classic adder consisting of a starting half adder followed by 45+ full adders. I have worked at this level a few times writing bitslice code, so I knew that any other adder layout would require more gates, this one had to be the basic kind that ripples the carries all the way from the bottom to the top.

I then wrote a simple loop that tried inputs from 1+1 to 3+3, all shifted up by 0 to 40+ bits to detect the areas where the crossed wires caused problems, but I messed up the code to do so!

This lead me to spending far more time to solve part2 (8 hours and a second, including thinking about it while xc skiing) than I'm comfortable admitting. :-)

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xdzryf/2024_day_24_in_review_crossed_wires/19rkop9jqf59c/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19rkop9jqf59c)</sub>

---

**[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Oct 24, 2026, 16:20 UTC

I seem to remember I solved this one entirely by hand the first time through. On the first revisit I wrote some logic to recognise candidate gates, and then cycle through every N choose 8 combination, trying every permutation of swaps to see which set successfully repaired the network. The current set of logic manages to narrow down to only 8 candidates, so that final step might not be necessary on every input.

Like [u/maneatingape](https://www.reddit.com/user/maneatingape/) I also spent a chunk of time commenting the heck out of this one so that I didn't go astray. The comments summarise my approach:

    // This solution makes the following assumptions about the construction of the puzzle:
    // * The first adder is correct in all puzzle inputs
    // * Wires are ony switched within the context of an individual adder, there
    //   are no cases where part of one adder swaps with part of another adder
    
    // The puzzle specification says that gate outputs have been swapped. The input pins can therefore
    // be assumed to be pointing to the correct gates and so we can start to identify the components
    // in the individual adders
    
    // Identify the half adder and carry gates
    
    // By process of elimination we know the adder output and carry forward gates
    
    // All other gates are carry out gates
    
    // All of the half adder and carry out outputs that don't go to an adder output node
    
    // All of the adder outputs that don't go to an output node
    
    // All of the carry gates and carry forwards that don't go to a carry out

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xdzryf/2024_day_24_in_review_crossed_wires/19rl9wxdgynac/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19rl9wxdgynac)</sub>

---

**[u/Boojum](https://www.reddit.com/user/Boojum/)** · Oct 25, 2026, 07:42 UTC

I did Part 2 by hand to get the stars initially (plotting out the network via graphviz dot), but later that evening came up with a fairly general solver.

I think my approach was a little different.  Working at a chip company, I borrowed the concept that we call "pipe cleaning" around here.  Quick end-to-end tests where you see where things fail, then fix those and repeat until you get a clean run in simulation.

Since this is a ripple-carry adder, my solver's basic approach was to try a set of input pairs to exercise the adders at the boundaries, `( ( m, 0 ), ( 0, m ), ( m, 1 ), ( 1, m ), ( m, m ) )` where `m` is the input mask with all bits set, and see where the first bit that didn't match the expected output was (i.e., finding the lowest LSB that failed across those six pairs of inputs).  Then it would do that exhaustively for each unique pair of outputs that aren't already swapped, seeing which pair when swapped leads to that first failing bit now being the farthest along the pipe.  Once it found that, it would greedily make that swap permanent, recording it for the result, and then tries to fix the next broken pair until it's found all pairs.

So it basically works from LSB to MSB, not unlike a human trying to fix cascading compile errors - fix the first error, then try to compile again, and continue until it's all working.  It also means that it doesn't just find which outputs are pointing somewhere wrong, but determines the necessary swaps which is kind of cool.  (I.e., it *does* fix the circuit.)  I also like that it doesn't really assume anything about which gate is which and mostly treats the circuit as a black box to untangle by looking at the output.

The main way this could fail is if there's more than one pair swapped per adder, such that we can't find a single pair to swap that would fix that adder and make forward progress so that the next broken bit now comes later.  (I suppose I could have it check four outputs, two pairs at time, and see if any of those make progress.  But greedily looking for and fixing one pair at a time was sufficient for my input.)

It's fairly slow - about 31 s with Python 3.14 and 12 s with PyPy 3.11 on my machine.  But it does get the job done!

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xdzryf/2024_day_24_in_review_crossed_wires/19rmf1irukh9g/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19rmf1irukh9g)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Oct 26, 2026, 10:47 UTC

I got my second star with a computer-assisted hand solve. Once I recognized that the bulk of the setup was a ripple carry adder, I searched for the z outputs not fed by xor and figured out what that xor was feeding instead (two of the four pairs were immediately visible). Finding the other two pairs was a bit harder until I did some search and replace to name other signals starting from each x and y input, but again not too hard once I figured out where the patterns broke down. Coding it into m4 was trickier, taking me more than a day, but if my assumptions about all four swaps each being localized to one adder of the chain (rather than a much harder swap to anywhere else in the chain), I'm confident my automated solution will tackle any of Eric's inputs in about 20ms.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xdzryf/2024_day_24_in_review_crossed_wires/19rofijz9ejc3/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19rofijz9ejc3)</sub>
