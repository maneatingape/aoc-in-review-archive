# \[2022 Day 11\] In Review (Monkey in the Middle)

`Other`

While making our way upriver, some monkeys grab some of the stuff from our backpack and we need to get it back (while they keep away), while trying not to worry too much.

The input describes 8 monkeys, each with a starting list of items (with 2-digit worry levels), an expression for how to modify the worry level for an item for that monkey, and a section that describes a divisibility test (using the first 8 prime numbers) with the monkeys to throw to if it passes or fails.  And so the input requires a bit of parsing... although for the most part you can ignore everything but the numbers.  The exception being the "Operation" line which has a simple arithmetic expression: either adding/multiplying with a constant or squaring the old worry level.

And so, I naturally turned the input into code (hello, Bobby Tables):

    my %p = map { (m#(\w+):#) => [m#(\d+)#g] } @desc;

    $desc[1] =~ s#new = (.*)#$1#;
    $desc[1] =~ s#old#\$_[0]#g;
    $monkeys[$n]{op} = eval "sub { $desc[1] }";

    $monkeys[$n]{pass} = eval "sub {(\$_[0] % $p{Test}[0] == 0) ? $p{true}[0] : $p{false}[0]}";

For part 1, we get a rule to reduce the worry levels by dividing by 3.    For part 2, that's removed.  And the description mentions multiple times that this means "ridiculous levels" of worry and the need to "find another way to keep your worry levels manageable".  And it means it.  

Because this isn't one where you can just invoke "bignums"... the fact that one monkey squares the worrying means that the worry levels quickly exceed the number of protons in the observable Universe (not a problem), and soon after they have a number of digits that exceeds the the number of protons in the observable Universe (which is very much a problem).  So the numbers cannot be stored... this is a case where it's very good to have limits set on how much resources your processes can use.

But not being able to store all the digits isn't a problem, because we can easily describe how to compute the number, and so we can use that to extract information about the number.  And that's what we need to do to keep the worry level manageable.

As for how... well, it's divisibility and so the answer is pretty much always LCM (Least Common Multiple) and modular arithmetic.  And since I was using anonymous subroutines for  other parts, I did that here too:

    print "Part 1: ", &run_monkeys(    20, sub { floor( $_[0] / 3 ) } ), "\n";
    print "Part 2: ", &run_monkeys( 10000, sub { $_[0] % $modulus   } ), "\n";

Where `$modulus` is just the LCM of all the test values (which, since the values in the input are all different primes, is just the multiplication of them).  Which for the first 8 primes, is 9699690.  I do remember someone doing this problem on a C-64 with 16-bit integers, and IIRC, they broke it into two parts covering 4 monkeys each.  Although, you could also just track all 8 modular values for each number.

In coming back to it, I was curious how big my worry levels get... and so I quickly modified it to also track the log of the length of the numbers.  And the answer I got was about 9 * 10<sup>504</sup> bits in length.

This probably is definitely a memorable one... maybe not for the job that needing doing, but for the size of the bomb the input contains.

⇧ **3** ⇩ (100% upvoted) · 💬 **6** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1vl7zyb/2022_day_11_in_review_monkey_in_the_middle/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1vl7zyb>

---

**💬 Comments** (9 archived; Reddit counted 6) · Sort by: **Top**

---

**[u/maneatingape](https://www.reddit.com/user/maneatingape/)** · Aug 11, 2026, 07:23 UTC

This is very brute-forceable, but a couple of insights make part two even faster:
* Each item can be handled independently
* Each item eventually forms a cycle, so the computation cab be shortcut before reaching 10,000 cycles.

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1vl7zyb/2022_day_11_in_review_monkey_in_the_middle/p2zrmuz/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p2zrmuz)</sub>

> **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Aug 21, 2026, 15:58 UTC
>
> Very useful insight. My original time in m4 was 4.3 seconds, with 681k throws requiring 2.04 million eval, 681k define, 691k incr. Once I refactored things to use lookup tables for 8 integers (one per monkey, rather than a single combined number; since CRT says the two representations are equal but a lookup table requires less division) and to track last times seen, I now complete in 300ms, with only 25k throws before all cycles have been detected, and only needing 5611 eval, 97k define, and 65k incr.
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1vl7zyb/2022_day_11_in_review_monkey_in_the_middle/p51qkkp/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p51qkkp)</sub>

> **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Aug 11, 2026, 08:57 UTC
>
> I was looking through your repo this morning wondering how you'd approached this one! I suspect the runtime for me on the Pico is going to be dominated by the number of modulo operations; my original brute-force simulation does \~2 million %s for part 2, which would equate to \~128ms.
>
> If the cycles are all relatively short I might have enough memory to store the intermediates needed, but if they're all >1,000 and I have to use a tortoise and hare method then I might end up approaching 10,000 rounds anyway.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1vl7zyb/2022_day_11_in_review_monkey_in_the_middle/p302lvn/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p302lvn)</sub>
>
> > **[u/maneatingape](https://www.reddit.com/user/maneatingape/)** · Aug 11, 2026, 11:10 UTC
> >
> > Distribution of cycle length by item. Interestingly, they bucketed into only 3 unique values.
> >
> > | # Items | Cycle length |
> > | --- | --- |
> > |  23 | 320 |
> > | 10 | 35 |
> > | 3 | 90 |
> >
> > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1vl7zyb/2022_day_11_in_review_monkey_in_the_middle/p30k3mg/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p30k3mg)</sub>
> >
> > > **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Aug 21, 2026, 16:14 UTC
> > >
> > > Mine were a bit more varied:  
> > >
> > >
> > > |\# items|Cycle length|
> > > |:-|:-|
> > > |12|10|
> > > |8|1530|
> > > |8|16|
> > > |1|36|
> > > |3|46|
> > > |4|81|
> > >
> > > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1vl7zyb/2022_day_11_in_review_monkey_in_the_middle/p51u5dl/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p51u5dl)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Aug 11, 2026, 10:50 UTC

>I do remember someone doing this problem on a C-64 with 16-bit integers, and IIRC, they broke it into two parts covering 4 monkeys each.

I [did that](https://www.reddit.com/r/adventofcode/comments/zjkhvg/2022_day_11_part_2m4_solving_without_64bit/) in m4, although it would also help for C-64. Avoiding 64-bit division is an interesting way to code. And this was the first problem of 2022 needing 64-bit math (for the lone multiply of two 32-bit numbers at the end of my CRT), hence the first one that I did not golf. My post mentioned a possible challenge of implementing this via CRT lookup tables in order to skip any hardware division, although I have not tried that yet.

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1vl7zyb/2022_day_11_in_review_monkey_in_the_middle/p30h38l/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p30h38l)</sub>

> **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Aug 21, 2026, 16:07 UTC
>
> I've now completed the lookup table approach. With just 616 rules of the form rule\[slot\]\[monkey\]\[value\] (slot varies 0-7, monkey varies 0-7, and value varies 0-(m\[slot\].divisor-1), and tracking 8 bytes for worry values, I just have to do 8 lookups per throw and no further divisions after pre-computing the tables. For example, on the example input, my rule\[1\]\[2\]\[5\]=6 sees that if slot 1 started with 5, monkey 2 performs squaring, and monkey 1 checks divisible by 19, then the new value in slot 1 after the throw is 5\*5%19=6.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1vl7zyb/2022_day_11_in_review_monkey_in_the_middle/p51snlb/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p51snlb)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Aug 12, 2026, 01:50 UTC

I do have a specific memory on this day - the instructions were VERY explicit about each monkey throwing items in the order they are listed, and items going to the end of the next monkey's list. I initially coded that up exactly (which is rather inefficient in m4, as tracking a FIFO requires multiple macros to track head and tail offsets), and later convinced myself that the items are independent of one another (the path any one item takes is unaffected by how many other items a monkey throws), which immediately sped up my solution from 10 seconds to 4 seconds by just changing over to a stack instead of a queue (m4 handles stacks natively, with much less overhead). It made for a nice red herring for the instructions to be that explicit about throwing order.

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1vl7zyb/2022_day_11_in_review_monkey_in_the_middle/p35q5f3/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p35q5f3)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Aug 11, 2026, 11:58 UTC

This was in fact a memorable puzzle:

I remembered it just from your initial description, without looking at the aoc site, or my own code. :-)

Unlike other "heat death of the universe" puzzles, this one was still easy to brute force, after inserting that modulus operation on the worry levels, but it took significant time: 3 ms for part1 and 1.5 seconds(!) for part2, all in Perl.

My solution uses the same code for part1 and part2, with parameters for # of rounds and modulus.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1vl7zyb/2022_day_11_in_review_monkey_in_the_middle/p30rohg/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p30rohg)</sub>
