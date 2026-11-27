# \[2025 Day 17\] In Review (Chronospatial Computer)

`Other`

Today we find ourselves suddenly falling through time, and need to fix the device.  Which has that trope of unfolding into an entire computer.  I like this old school touch (I like this trope, like in Brain Donors with the laptop that unfolds into a desk with CRT and printer).  Nowadays, the small device would just produce a large holographic display up in the air to poke at and I'd be suffering from sympathetic Gorilla Arm Syndrome.

The input for this one is a list of initial values for the three registers, followed by the code (which is comma delimited integers, like the Intcode problems of 2019).  We're given that this is a 3-bit machine, but the registers can be bigger (but with my input, only the bottom three bits of B and C ever matter, and so only A makes use of that).

For part 1, we just need to run the program and collect the output.  This is one of the rare problems with a string answer, in this case, it's got commas between the output values.  So I did my usual, hash of anonymous subs dispatch table approach:

    sub c_op ($)  {my $op = shift; return (($op & 04) ? $reg[$op & ~04] : $op)}
    
    my %opcodes =
        (
            0 => sub {my $op = c_op shift; $reg[A] = $reg[A] >> $op},           # adv
            6 => sub {my $op = c_op shift; $reg[B] = $reg[A] >> $op},           # bdv
            7 => sub {my $op = c_op shift; $reg[C] = $reg[A] >> $op},           # cdv
    
            1 => sub {my $op = shift;      $reg[B] ^= $op},                     # bxl
            4 => sub {my $op = shift;      $reg[B] ^= $reg[C]},                 # bxc
    
            2 => sub {my $op = c_op shift; $reg[B] = $op & 7},                  # bst
            5 => sub {my $op = c_op shift; push(@out, $op & 7)},                # out
    
            3 => sub {my $op = shift;      $ip = ($reg[A]) ? $op - 2 : $ip},    # jnz
        );

Could have been an array, but this way I get to reorder the instructions to pair them.  With that, running the machine just becomes:

    while ($ip < $#code) {
        &{$opcodes{$code[$ip]}}( $code[$ip+1] );
        $ip += 2;
    }

Part 2 reveals why the output is that way... we're asked to find the value for register A that makes it a [quine](https://en.wikipedia.org/wiki/Quine_(computing)) (technically it's not because supplying the value for A is an input, but the job is the same).

The trick with doing non-trivial quines is outputting the command to print.  After all, the print can print the rest.  For example, if I want to do a 1-line quine in `dc`, I can output a number (without a newline) with `n`, and output that number as a character string (ASCII coded on bytes) with `P`.  A duplicate `d` is needed because `n` removes the value from the stack.  And so the number that's needed is 0x646E50 (the packed ASCII encoding of `dnP`), which is 6581840 decimal:

    dc -e'6581840dnP'

You can also similarly do a two-line quine, using `p` (which outputs the top value with a newline, but leaves it on the stack).

And so we should expect something similar from the code in this problem.  Given that, all the inputs are probably something like this:

    bst A       # B = bottom 3-bits of A
    ...
    adv 3       # A >>= 3
    ...
    out B       # output bottom 3-bits of B (could also be out C)
    jnz 0       # loop until A is gone

A loop that decodes the values 3-bits at a time in A (from the little end).  Given that, it's probably safe to believe that everyone's code is 16 long... which is 48-bits to encode in A (17 would be a bus error, and 18 would be problematic for floating point native languages).

And so with that in mind, I made the code to run the machine into a function that takes a value to initialize A with and breaks to return the first output value, which allows for calculating things 3-bits (one digit) at a time:

    my %poss = (0 => 1);
    foreach my $digit (reverse @code) {
        my %new_poss;
    
        # shift left possibilities one octal digit and try all 8 lower options
        foreach my $val (map {($_<<3) .. ($_<<3) + 7} keys %poss) {
            $new_poss{$val}++  if ($digit == &try_code( $val ));
        }
        %poss = %new_poss;
    }

Here I brute force over all 8 possibilities for the next 3-bits, for each of the numbers that worked last time.  In the end, there at 42 values in that hash that work, and I just take the minimum one for the answer.

I did do dc solutions for this one... they are absolute monsters (part 2 is about 350 characters).  For tracking the possible values, I do it on the stack (the new values go into a register stack, and then I dump that out onto the main stack for the next loop) and there's no duplication of them (everything is 3-bit aligned and won't overlap), so technically, that hash could have just been a list in the Perl too.

This was a fun one, even though the reverse engineering wasn't much, the quine aspect was a nice touch.

⇧ **5** ⇩ (100% upvoted) · 💬 **31** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1x82o7o/2025_day_17_in_review_chronospatial_computer/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1x82o7o>

---

**💬 Comments** (31 archived) · Sort by: **Top**

---

**[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Oct 17, 2026, 07:35 UTC

I really enjoyed this one! It reminded me very much of a padding oracle attack, and it was incredibly satisfying to work through.

Someone is attempting a full-on brute force solution with Cuda (https://www.reddit.com/r/adventofcode/comments/1wu3kup/2024_day_17_part_2_cuda_trying_to_brute_force/) and it looks like they're very close, I have my fingers crossed for them. (Not tagging them in, to avoid spoilers)

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1x82o7o/2025_day_17_in_review_chronospatial_computer/ph9j39l/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ph9j39l)</sub>

> **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Oct 17, 2026, 08:30 UTC
>
> A saw (and responded to?) that Cuda message, seems to me like a brute force solution, with full emulation, would still work quite quickly if you pruned impossible branches, i.e those that don't put out successive bits of the program/answer. If he is actually going to try all 2\^48 possible inputs, with zero early outs, then it becomes \_slightly\_ harder. :-)
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1x82o7o/2025_day_17_in_review_chronospatial_computer/ph9phoj/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ph9phoj)</sub>
>
> > **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Oct 17, 2026, 10:30 UTC
> >
> > Full-on enumeration of the 2<sup>48</sup> search space as far as I can see. It'll take a few days of compute time to find the lowest, but should be do-able in under a week for a recent GPU.
> >
> > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1x82o7o/2025_day_17_in_review_chronospatial_computer/pha3kqe/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pha3kqe)</sub>
> >
> > > **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Oct 17, 2026, 12:16 UTC · edited Oct 17, 2026, 12:23 UTC
> > >
> > > My answer has 14 digits, starting with 37222, seems like that is less than 48 bits?
> > >
> > >     C:\GitHub\aoc\2024\day17>perl -e "print(log(37222273957xxx)/log(2))"
> > >     45.0812314277507
> > >
> > > This means that he will find the answer after testing a smidgen over 2\^45 numbers!
> > >
> > > Almost a factor of 8 smaller search space means a day instead of a week...
> > >
> > > EDIT:
> > >
> > > Assuming he wants to find an actual answer, there is no need to test numbers with less than 45+ bits, so the actual search space is really "just" from 2\^45 to the answer:
> > >
> > >     C:\GitHub\aoc\2024\day17>perl -e "print(37222273957000-exp(log(2)*45))"
> > >     2037901868168
> > >
> > > Compared to the original estimate of 2\^48 that is just 0.7% of the search space, actually doable on a regular CPU:
> > >
> > >     C:\GitHub\aoc\2024\day17>perl -e "print(exp(log(2)*48))"
> > >     281474976710655
> > >
> > > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1x82o7o/2025_day_17_in_review_chronospatial_computer/phai588/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_phai588)</sub>
> > >
> > > > **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Oct 17, 2026, 18:18 UTC · edited Oct 17, 2026, 18:34 UTC
> > > >
> > > > My answer is just over 47.5 bits.  Considering that the loop requires going 16 digits, one assumption that can be made is that the answer must have a non-zero value in that octal digit place (ie >= 1000000000000000 octal).  Other digits can be zero though.
> > > >
> > > > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1x82o7o/2025_day_17_in_review_chronospatial_computer/phcl9o8/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_phcl9o8)</sub>
> > > >
> > > > > **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Oct 18, 2026, 07:29 UTC
> > > > >
> > > > >  Yeah, the top octal digit cannot be zero, that is the same as my assertion that it has to be larger than 2\^45.
> > > > >
> > > > > Very interesting that my input was very close to minimal and you got one at the other end.
> > > > >
> > > > > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1x82o7o/2025_day_17_in_review_chronospatial_computer/phget7b/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_phget7b)</sub>

> **[u/ednl](https://www.reddit.com/user/ednl/)** · Oct 17, 2026, 08:50 UTC
>
> Will it be faster than 468 nanoseconds including parsing? :)
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1x82o7o/2025_day_17_in_review_chronospatial_computer/ph9ru2p/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ph9ru2p)</sub>
>
> > **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Oct 17, 2026, 11:30 UTC
> >
> > Probably a *smidge* slower, but still impressive in its own right if it works :)
> >
> > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1x82o7o/2025_day_17_in_review_chronospatial_computer/phabf6s/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_phabf6s)</sub>
>
> > **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Oct 18, 2026, 10:47 UTC
> >
> > Final result, six and a half days!
> > https://www.reddit.com/r/adventofcode/comments/1wu3kup/comment/phfuejd/
> >
> > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1x82o7o/2025_day_17_in_review_chronospatial_computer/phh2j28/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_phh2j28)</sub>
> >
> > > **[u/ednl](https://www.reddit.com/user/ednl/)** · Oct 18, 2026, 11:56 UTC
> > >
> > > Oof, haha. But well done to that person for persisting while exploring something new.
> > >
> > > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1x82o7o/2025_day_17_in_review_chronospatial_computer/phhbtry/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_phhbtry)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Oct 17, 2026, 06:52 UTC · edited Oct 17, 2026, 07:19 UTC

This was an interesting puzzle, both for the actual tiny VM we had to emulate, and the reverse engineering insights needed to make it usefully faster!

My initial Perl was as usual similar to yours, except I've never used anon subs, instead I have the classic C style switch statement over \[0..7\].

While solving both parts to get my stars it became obvious that the input value was consumed, 3 bits from the bottom on every iteration, but that due to the variable shift right statements up to 7 more bits could be involved in determining the output. At this point I understood that if I emulated all 1024 possibilities for those bits, I could generate a lookup table that would replace any variations in the code, as long as all AoC participants got code with the same core property, and that seemed like a very safe bet.

In my Rust version, that initial 1024-run table generation seems to take about 2 us, then I spend about 7 more for a total of 9.1 us (9096 ns) to recursively find the smallest input that works. The first iteration needs to check all 1024 table entries, while the 15 following have the bottom 7 bits fixed, so only 8 entries are actually tried.

Worst case, this could have been 1024 \* 8\^15 possibilities, or about 2\^55, but in reality most of the wrong paths stop very quickly with no possible continuation found.

Had it not been for the 2 us posted by [u/maneatingape](https://www.reddit.com/user/maneatingape/) I would have been \_very\_ satisfied with sub-10 us, but 2 us seems to be about the same time I spend on the initial table generation!

I did of course consider using the initial table to generate a secondary table over either 13 bits (2 digits output) or 16 bits (3 digits per iteration), but none of those alternatives would run in zero time, and the table generation would have taken even longer...

BTW, I assume I wasn't the only one who solved this one in octal, since that makes the program progress much easier to follow?

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1x82o7o/2025_day_17_in_review_chronospatial_computer/ph9dv6z/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ph9dv6z)</sub>

> **[u/ednl](https://www.reddit.com/user/ednl/)** · Oct 17, 2026, 07:12 UTC
>
> Because the operations are extremely elemental, a big speedup in compiled languages comes from manually translating your input program to actual statements, not interpreting them in a 0-7 switch.
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1x82o7o/2025_day_17_in_review_chronospatial_computer/ph9g8sx/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ph9g8sx)</sub>
>
> > **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Oct 17, 2026, 08:26 UTC
> >
> > It seems I forgot to hit \[Comment\] on my second message where I noted exactly this, and that the manually translated VM to Rust ran in close to the same time as a 10-bit lookup table:
> >
> >     fn _simulate(rega:usize) -> Vec<u8>
> >     {
> >         let mut ret = Vec::<u8>::new();
> >         let mut a = rega;
> >         loop {
> >             let b = (a & 7) ^ 2;
> >             let c = a >> b;
> >             let b = (b ^ 3) ^ c;
> >     
> >     
> >             ret.push((b & 7) as u8);
> >             a >>= 3;
> >             if a == 0 {break;}
> >         }
> >         ret
> >     }
> >
> > However, in order to be a truly  general solution, I stayed with 1024 fully emulated runs, then used that generated lookup table for the remaining recursive part.  
> >
> > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1x82o7o/2025_day_17_in_review_chronospatial_computer/ph9ozwh/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ph9ozwh)</sub>

> **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Oct 17, 2026, 18:21 UTC
>
> If you look closely at the c_op subroutine, you'll see that it uses the octal constant `04`.  So I was definitely thinking octal.  The `& 7`s for the bst and out instructions were probably `% 8`s at one point and changed after.  I suppose to be consistent they should be `07`.
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1x82o7o/2025_day_17_in_review_chronospatial_computer/phclze5/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_phclze5)</sub>

> **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Oct 17, 2026, 07:27 UTC
>
> PS. I wrote out a full reverse engineered version of my actual VM code input, that one can generate those octal digits almost as fast as the lookup table, but will only work for my input:
>
>     fn _simulate(rega:usize) -> Vec<u8>
>     {
>         let mut ret = Vec::<u8>::new();
>         let mut a = rega;
>         loop {
>             let b = (a & 7) ^ 2;
>             let c = a >> b;
>             let b = (b ^ 3) ^ c;
>     
>             ret.push((b & 7) as u8);
>             a >>= 3;
>             if a == 0 {break;}
>         }
>         ret
>     }
>
>   
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1x82o7o/2025_day_17_in_review_chronospatial_computer/ph9i1ez/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ph9i1ez)</sub>

---

**[u/ednl](https://www.reddit.com/user/ednl/)** · Oct 17, 2026, 07:03 UTC · edited Oct 17, 2026, 10:21 UTC

Yes, the reverse engineering insight that's important here is that every input value directly corresponds to one output value, so you can try them one at a time, in series, building up the full program. (EDIT: see concern below about overlap, so they're not QUITE independent).

One optimisation is to only work with "programs" packed in a 64-bit number (16x 3 = 48 bits needed). Translate the CSV to one number while reading the input file, and only transform it back to CSV when the program has finished running. So the "out" opcode becomes something like `outp = outp << 3 | (b & 7)`

For part 2 for some reason I went with a recursive function with an increasing mask (3 bits, 6 bits, etc.), I think that could be simpler. One simplification of the evaluation function (and a speedup) would be to cut up the translated program from my input: for part 2, only keep the part from inside the "jnz" loop that calculates the next output number. But I'm not sure if that would work with the small overlap in numbers that is shifted and xor-ed in. EDIT: I guess the recursion was my solution to the overlap problem: try a few numbers and return from dead ends.

For now, the extra work would be a little silly because my whole program already runs in under a microsecond: M4 0.47 µs, M1 0.85 µs, Pi5 1.62 µs. https://github.com/ednl/adventofcode/blob/main/2024/17.c

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1x82o7o/2025_day_17_in_review_chronospatial_computer/ph9f5w2/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ph9f5w2)</sub>

> **[u/Boojum](https://www.reddit.com/user/Boojum/)** · Oct 17, 2026, 09:17 UTC
>
> For Part 2, I took a similar approach with recursing each time an octal digit was found.  And yes, I did it because I wanted to be able to backtrack from dead ends.  Adding tracing just now, I see that there were a few minor dead ends that it backtracked from, so that backtracking was important.  But it solved it with a grand total of 60 calls, so it didn't have to look very far.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1x82o7o/2025_day_17_in_review_chronospatial_computer/ph9uy96/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ph9uy96)</sub>
>
> > **[u/ednl](https://www.reddit.com/user/ednl/)** · Oct 17, 2026, 10:18 UTC · edited Oct 17, 2026, 10:21 UTC
> >
> > Thanks for checking!
> >
> > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1x82o7o/2025_day_17_in_review_chronospatial_computer/pha25dd/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pha25dd)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Oct 17, 2026, 10:07 UTC

I don't have a proper performance monitor for Rust under Windows, so I did some testing by commenting out various parts of my code:

Parsing the input file and emulating \[0..1023\] until an output digit took 3.7 us, running the part1 Register A input using the lookup table added 1.9 us, and the final search for the quine took 4 us. I can't see any way for a general solution to get down to sub-us total!

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1x82o7o/2025_day_17_in_review_chronospatial_computer/pha0qry/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pha0qry)</sub>

> **[u/Boojum](https://www.reddit.com/user/Boojum/)** · Oct 18, 2026, 00:21 UTC · edited Oct 18, 2026, 00:32 UTC
>
> I just tried translating my [Python](https://old.reddit.com/r/adventofcode/comments/1hg38ah/2024_day_17_solutions/m2gizvj/) solutions to C++ and optimizing them.
>
> [C++ version](https://topaz.github.io/paste/#XQAAAQAhDwAAAAAAAAAX4HzGbC+WyMsj/gceekhEdRhfXAPwtZafHMlvPrCxg9yu+DaMQWM5hNENJGAY3hp5ZN/gShOqvmRy3A4oml743uK0dekrjCWXWnBYtFKY7lKaWRXaLHkD3481cNozUyM2XH0CrYaw3xmDOHplkXW3OFEVaY4qeX1XLBanMicevfwM0f0UDvlq/6J+D9WeDeccTM5c0pv5LaDtDhn8eLT6oyX3hs+kl7r1JcbIg3F4Yt3wegVSzoWONfloG49e3Q+2YBl+iIc3K1APUCSwzTebTu5A1ygL0pcj5lTMmKXhZ8Udw/q57MToW87TRDRpm3+EN/iwHP5Baexn1C2sATpEDSl4T88DZpRRfv9W/bq7z3E+TFl8WIXl8Y1JMncGH9zc6EU01GZZSDzOqD7cqtLSwlxmh8u7zAGyLW//FaYmPju2i4n7s5t8KmkbrGGeh601stPmYFPWnCrvk74vFrJWRPeN5M/lPSSGo6ejisb6arYYmSIc0gntDeFn54U6cbwfs3L8uamxXPtd9IeReIcoi4hUBFXzXWMgOslTb5tKVxfsyU0Amdbb+8TBjFyeet4vswKiDmuU5vUG6KJdCxF0z6jV+YG2fNtTP9iqsoOqKV3r62i1TutOy0kzwVOS4taQqrVTBfaYXcCvbeSyIqxQQPys6JaA+TI/TeIhHkcSjTQsJkZsZFEAiwqOr1zimNPsAmeAWeUuLJnUOxw21xrRwqhpiD86VzhylV9Cq2Fit9t2Wv/EWBQErLwtJipo0loaIPCh/0QsEzuV6uRwUzFQfmlvf3j8odJg240w/KXP34eSiu2dWs0yB4sU76fpmceBykZn4j0N1fW8bX7SvKeNt0gcF8XhfcvtLvb25A06hmaAhkKfvW5+GMOUVu+2TouDH3MuoN7EGY6ACybdFHoD1yn6Mn88GspbQWqOwJjRNlS5+AhsI/5sMm6mzu2s+IQD7H84FQ2PFOj6Y8gN0sGdH2QuD2FXxrxsQDCAuMUnhhoYrUt9a1emGJkfFug3cYxUWgQjLvfCKS+iEeVnm8rFP15NJHVIlQ5enlhz2DStw751dx7+EbFZDtZi52hir5HBGb08xBNk2YKcunjY7EMexvhxg4mFP+XMZS1E/WDm5aSD7vh6u9BRoSoU5iHF52klq85XpoXdA6d2gIk761drM1vWTWoRSQfv/53yjjo=)
>
> Not including parsing (but including output), I seem to to be right around 2 us total for Part 1 and 2, including output, on my 7950x desktop with a reasonably general solution (i.e., running as a VM on the ops, rather than hardcoding the instruction sequence):
>
>     clang++ -std=c++23 -g -O3 -ffast-math -o 2024day17 2024day17.cpp && ./2024day17 < 2024day17.txt > /dev/null
>     P1: 260.90 ns
>     P2: 1848.05 ns
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1x82o7o/2025_day_17_in_review_chronospatial_computer/phemln5/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_phemln5)</sub>
>
> > **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Oct 18, 2026, 07:24 UTC
> >
> > Nice!
> >
> > BTW. --ffast\_math doesn't hurt, but it is a NOP for these integer-only puzzles.
> >
> > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1x82o7o/2025_day_17_in_review_chronospatial_computer/phge8of/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_phge8of)</sub>
> >
> > > **[u/Boojum](https://www.reddit.com/user/Boojum/)** · Oct 18, 2026, 07:53 UTC · edited Oct 18, 2026, 08:42 UTC
> > >
> > > That's what I thought too!  I'd started with just plain `-Ofast` on GCC, but when I was testing with Clang, it gave me a deprecation warning telling me to use `-O3 -ffast-math` instead.  But when I tried timing that without the `-ffast-math`, seeing that this is supposed to be integer only, I was quite surprised to find that it actually *was* giving a noticeable speed up somehow.  And then I observed that effect with both Clang and GCC.  I haven't yet figured out why, though I've been wondering if it might be something in the guts of `printf()`.
> > >
> > > Anyway, I've got it down even faster now, at least on part 2.  Well under 2 us total, closer to about 1.45 us.
> > >
> > > [New C++ version](https://topaz.github.io/paste/#XQAAAQDbDwAAAAAAAAAX4HzGbC+WyMsj/gceekhEdRhfXAPwtZafHMlvPrCxg9yu+DaMQWM5hNENJGAY3hp5ZN/gShOqvmRy3A4oml743uK0dekrjCWXWnBYtFKY7lKaWRXaLHkD3481cNozUyM2XH0CrYaw3xmDOHplkXW3OFEVZZtElLfB+rC+uqgPOtIgw2e9UlTCXpU1R/c4lroouhNO7lnwWD7UjPPAcfit33y7B4iB6KF8s2n0ItuNwKG5mblQWlm/5Yejh50Xf69Ysrv/csH/wpRt6oXtsGAZKcl7J5lACm+75LUN+RBN9xMPQCkdCvD2GwMhWcjiJKz85W6FVs8EzHl0u8bQ7NEjbHzZoDfAVjIx2koXGvoB8H7uCt/cttYMjcfag1oXOgICaAlyrswIQvS3bVTOf7rRs5PMOMaRSGMYdbtCxH5Zvd0aiuDFgBSPaDwL+AqnuAnkKKhiRTXUFVXtqoWuamKpQNvl8n7/QkvSpgTBC78EF8q/1NsjK7YSRtYPFWD3F1n9aiqv/0soG0V8F1L3QR/hm+fJlpy3+fhxqfGb8AwXaNYZZl5t4sVvddEfCu7DoZX/5UOTli48owD/+WmiycNiqgaBV1OBGfHt6VGOvW2QsNvWY2xBYLOievzauYTZbVm5Vee1Sv1I/9QXu0HEp/w02P92QNhS2DrkUoUyjReqj8Df/Xyy91X6sphetDXcTRJyrblcYHuIdF55vPKT+Xj+qGyg7GoPDZcptMhBVkNQBj+PoJGD7SBMkt1D/hAmaFqjC11VV2Lg8pHttlwtyJO9gh9+vbAMNf6DsCtanohi2h8FgpLWZWwqce+t4Z+19ifjDe8JnLMY+Dzo/ZfkThSX6btCCSVe6njDIbT2n5N+rZ+HmqRguMzAg0ikOkG8/grudUth3qIuFwpRsNxhjhBNBSsUBVMb6bVGbMlwOAbR2w8qykoVV6bjItzMyKmCev3AW21uPYQRswNs0zKPNmQnhza1RDdEmL39P2+PYohUV+Cp3wzl5lAU+YiK9tiLpOGdlfgy9wm9Alr8jfeJQ6zsdVEAKAcEA4gv5EW6exFVkEcRgQltymDIX7CmE7pd0Y+/GS4J6Yf5NmyeGZBDJZ/fIBhTb+458HCnNEtjcb8968Gpr5f/jL6V0RukT8GbcXI/ZSivNX+H+RSXgYKcSfC8SjwYMiYsmu6B71AwfvU+KaHYvE5ew7i51DX4BhBOSNirclntSpimbbKUh+SC/4IXFM946iQJoQe1SSTf8KEfm3+97GHIH1z0wWMjq8rFNY3HORZ/zlAJwPgk0lhOU//65/Ra)
> > >
> > >     clang++ -std=c++23 -O3 -ffast-math -o 2024day17 2024day17.cpp && ./2024day17 < ~/projects/advent/2024/day17.txt > /dev/null
> > >     P1: 68.74 ns
> > >     P2: 1372.85 ns
> > >     P1: 68.96 ns
> > >     P2: 1375.08 ns
> > >     P1: 66.54 ns
> > >     P2: 1375.40 ns
> > >
> > > The new trick applied is threaded interpretation with computed goto.  (*Edit:* now with faster output for Part 1.)
> > >
> > > I don't usually bother with trying to super optimize a solution like this, but occasionally it's fun.
> > >
> > > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1x82o7o/2025_day_17_in_review_chronospatial_computer/phghofh/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_phghofh)</sub>
> > >
> > > > **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Oct 18, 2026, 10:18 UTC
> > > >
> > > > Did you actually get faster with the computed goto (an old gcc trick/extension)?
> > > >
> > > > Current CPUs have so return predictors along with the regular branch predictors, and here the VM code is basically constant until we run out of RegA bits, so every branch will be perfectly predicted. This should also apply to call-based threading according to Anton Ertl, an Austrian (?) professor and Forth freak.
> > > >
> > > > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1x82o7o/2025_day_17_in_review_chronospatial_computer/phgyup8/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_phgyup8)</sub>
> > > >
> > > > > **[u/Boojum](https://www.reddit.com/user/Boojum/)** · Oct 18, 2026, 11:03 UTC
> > > > >
> > > > > I did!  It seemed to be good for about a 25% speed up on my machine, as you can see.  And I verified in the generated assembly that each instruction type had its own indirect jump to the next, which benefits branch prediction, since there was only one instruction that appeared twice in my puzzle input.  So that meant that all the rest of the instructions had indirect jumps that always went to the same spot.
> > > > >
> > > > > My favorite explanation is [one by Mike Pall](https://web.archive.org/web/20180603053407/http://article.gmane.org/gmane.comp.lang.lua.general/75426) of LuaJIT fame.
> > > > >
> > > > > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1x82o7o/2025_day_17_in_review_chronospatial_computer/phh4grq/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_phh4grq)</sub>
> > > > >
> > > > > > **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Oct 18, 2026, 11:49 UTC
> > > > > >
> > > > > > Back around 1990 I explored exactly where the break even points occurred between various forms of state machine branching. Up to 386/486 I generated runtime machine code that loaded the next byte, then used that as the high half of a 16-bit direct jump address.
> > > > > >
> > > > > > On the Pentium it turned out to be far faster to base the state machine on data only, using 2 or 3 layers of lookup tables but zero branches for code that unrolled 256 bytes of processing. A 60 MHz Pentium could count character, lines and words, with user-specified line endings (one or two bytes) and user-specified word separators, at 1.5 clock cycles/byte. :-)
> > > > > >
> > > > > > 40 MB/s was at least an order of magnitude (possibly two?) faster than the unix wc reference C code.
> > > > > >
> > > > > > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1x82o7o/2025_day_17_in_review_chronospatial_computer/phhaw4t/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_phhaw4t)</sub>
> > > > > >
> > > > > > > **[u/Boojum](https://www.reddit.com/user/Boojum/)** · Oct 18, 2026, 18:44 UTC
> > > > > > >
> > > > > > > Nice!  Back in those days of the 486, I remember experimenting with generating runtime machine code for sprite blitting.  That way, the instantiated sprite blit code wouldn't need to check for transparent pixels in the sprite, and the pixel values would just be immediates in the instructions.  (That of course traded memory for speed, but DOS extenders could help a lot there.)  And yes, as I recall, the Pentium was the one that introduced superscalar execution to x86, so I could see how a branch-free data-oriented processing approach could allow you to benefit from that.
> > > > > > >
> > > > > > > Anyway, having slept on it, I've got a further reduction in time on this puzzle, depending on whether you consider fusing the VM op code and operands together to be part of input and parsing or not.  If you allow that as input and don't count it in the timing, then I'm down to around:
> > > > > > >
> > > > > > >     P1: 58.06 ns
> > > > > > >     P2: 1193.36 ns
> > > > > > >     P1: 55.94 ns
> > > > > > >     P2: 1195.00 ns
> > > > > > >     P1: 55.96 ns
> > > > > > >     P2: 1194.39 ns
> > > > > > >
> > > > > > > Since the operands are only three bits each (according to the puzzle description), I essentially treat them as part of the opcode itself and create a 64-instruction dispatch table with some some holes (plus one for the explicit halt that I added as a sentinel to handle running off the program end).  That let's me dissolve the combo operand into the instruction, saving the branching on it there.  And most instructions become trivially hand-optimizable.  Granted, it bumps up icache use, but this is still so small that's not a concern.  The other caveat is that jumps now must be to aligned instructions.
> > > > > > >
> > > > > > > [C++ with fused instructions](https://topaz.github.io/paste/#XQAAAQAJJAAAAAAAAAARmknGRw8TogB3OxjQrcFwGHFGinP3ukhHkdTnxj7KH81FLiuRye0IcbhD7eyEsWG6dgjNWAs/5GRPZicPowcgr+8S2RGV1YdPMtyB3iSl65dV/llZcAd8TZBCDHdiR7++TNYOQtOXcVozrY5vCPtNwajYa8YspGYEWeWEI9BQX6dVYSmEO/IOVL/he5yoW9RU3sjLOOkJZdFDyIhVBFnp6mYoT4c9oCHVBAQJJ14guYxHOTBpVQ4kOqLL8tqWKrSvnA1Adxm7x8NsOdKKzKFs73q9f2YirvWGBNwGjOD65JFdkcoLtpW5nMds/zMI62a874+OFfhSgE5z2DU30gGAyHJFXqQj+xd9Z8VyJymLc0PiqaerSqhZF24H8dkoPy4xnZ/1ZW/IC3iqpjw5CgXhQrGDsutO2CwSDNFWl1/cNwGaH8oWXMy7bSODYT12AfpaeaHtWFN+8VUisjCTQ6fzbqvDtS4FwnBG74TI8IYWwMGwapXfNe6QdznftFce0ue58WuDQIcVIEIvmM6d74CpdUBZQeUQxxZ4tD9h3oo/GAmONWeZ/K8eH0a3iOMulxSydnfw4qogbpZimzuhc9MGmPoyHke8rjqQ+Hje490dC3lK7Tccu3oDtzbc2BoAzGaWqLyNQ9feQmZPNr1SD7xNAbMVA7gT77MkpN0eIlEGGGoczFV0yEzj3JXPRzKHt3eQLC5kMENpnsZLL3hVTXoM0RDIToisCcby/ngfAOCFPp+r/g/dvVtMYH4ekh1pAZKJwcNiLsVAfMavi+yOXfVnYxc/BgMIpny9300UdCbiM/4bfbU7+/TCLxPVp6gqj/bpngSMLV5J79SK2FXstHXnvJqRvukFNhwNj9yGw2smL6+ZKKyuDoTnSXXICZulFbXWGipyXxlnduZZ/lpcLNrat0uE+PtY6czOTg8ajYRljMLHUdz3+s3eaE3uDkT+U8mBn+k17HI0p4j/ttyeDvYWd/LU7Cts/VxI4ypAc5FwybgbXJb9upqXi5A+lsHOOJbcZoPXomnQX0HYJbXYA5kNmgZsU6QvUGKU4hQ+pAacNOy8ju35ASGS/fIOapReSNlQxZpC5JUuta1zpvTtL9OkapqAftzZAGpVG3WIul6mkaC+0JvE+LGDbWRsmzPoEERnTaR8uo3CzVEfkClY5zOTs/7H4ZMHns1rGqbkjM5PicLhB4eGbsrZwPvzfcz5prLQXFVxrZ6/VLhCjrmYmqM+ccnvmvJlDABjSME0641lnvbZHznvoEsejm6MBeE90xbbErhLLCbSy7XI4TDDbCmRWRY0gXSpRdtAPzn1+rnVwNDywn//JuMzwKyLQN2nCC5pAIRwOIaWD3CjDbYSRPzAqz0d5REd9TMuvQwvLRT0QCI37LN3nWhPyRiKVUHiH8Vv/C3nqNkwJNaPLNJZjsPB/UdFSESBFAsv6E7kz1N3yR/ZCt7k7QrH5AiM59XZ3s9Y6wKqa4LL9wjkUxqei34uwDVayQvh9MGjBRPV3mij3Cz+64vo55uemFrBDtxz61Ijjw2JZpMcQ2Qz3cn2aKLufxQJeHZB0FTDtXUoVs3ilGOwK5/R6/1Smf/jbyex)
> > > > > > >
> > > > > > > If you don't count fusing as part of input and parsing, I've got a variant that does it as part of the threaded dispatch.  That also means that it doesn't require aligned jumps.  It's a little slower than the above - by about 50 ns on Part 2, but still not too bad!
> > > > > > >
> > > > > > >     P1: 65.23 ns
> > > > > > >     P2: 1248.33 ns
> > > > > > >     P1: 60.67 ns
> > > > > > >     P2: 1248.42 ns
> > > > > > >     P1: 62.21 ns
> > > > > > >     P2: 1247.47 ns
> > > > > > >
> > > > > > > [Variant version](https://topaz.github.io/paste/#XQAAAQBpLgAAAAAAAAARmknGRw8TogB3OxjQrcFwGHFGinP3ukhHkdTnxj7KH81FLiuRye0IcbhD7eyEsWG6dgjNWAs/5GRPZicPowcgr+8S13s4ifOGKaXefybzbt+//MC09oWA+ptqFJeH4b8h294JnNqtw19liafQBnuvHMuRmYJMYkF/UP+ouFtk3kE2S6sIsU++tKsACI4AlUnfLyadHPWwSY4OnTat9AxpOK/iIRKORp+IgmvlpqQebMv68lBO3m6N25Tvdbvbz4XP5ZslWNmUJhkDXTup6Tv6mLV1J9Ye7rCc5SsflsSYZFN32v3v8XYf0H/kSZlmsXHWHZOflymOxmnwpy/h9dyl9LqlK38uaoo19e40pjV8zTqbbzBRwy7tpD4Rl60h3mfaWPsiWhdc43XG5uTtPZevBipEZc9uk0vd9mD0fBq2pgP1KJalWZOuLfP1Ou/k5qmU/Jw7+YkliGYOK13Z/A4UwhPCuQUaqdUAz6Vf40VvLn6+dDLDiMWOE5c+ofczNmU3gbj+gI/q9xKaRlorRpLyXci+PeI2wb/Hn3eqKIrctNhcFLV4pjuXSvjodgR8hzAJQ7CkmTT4ihFjoYXtHNWlqNXlBWPViO0kCpT2TBT96H0CoSYqc/qRFrIHgbs3D5HQG9V2mVIeVpwB8P9GpdEjON4BknRFaniVMZt30RtZivC5jBnS1Zr8qsbo1YzI+zTXIpeVEvCHwcvqJbiPJ8Y+lP2b8pEJDtT2XTyYnLo9q/kXN9OH3lZkvw1sqsyfhJoCZacLR4T494etjV7WYdZbWMh73haS0WeSWesPdC13vEZ0c0oIQic/BlLeKLutpe6Mftal9IHudsCL3DnM7BU3o3jdDYM4uy+nztJ4MWoFCwj16U1E+wW5zcHGGNgFaMqxOkOhDhvjJlTDRlISUGJWBOflE8qLLK8r3+Z4Bmu/v7XKxWzyVilUgXDSDYH0JSxr+ZEi1ZTOCL06BC/W+NUkthBAyjQq9pIyhaA0YqEsYNNjQimFgXwvk3Wim4w/3mTKiaOg1Ukuxx8pgpsrywwPSx72e5ixStj0+ykyV1NRtOW+mx/zBlP/TMht+lPUMMjPA9NDFdUYdw7o/FmlRMhxgnEsQ2WwP9BHV/xoUkKN9um5L2Ni72HfYt4pNsJ/7mLeY5sh6E+a/On00d7nRApThZO7BiUtuqgVHbMoripsQiulMW/fuSx4kTz8oMga5dZoR3UmwMavIsd3Q1Cy7pPAHKuzmLZ958tKfANLDaYBoDJvaemHj9wvVRrRpbTMnAcws15NuePlIrXUJqPaab/WQ2GToIdLLcqBAg+1wJuyY8keezMX17JASpeNgaWLXHw/L2wSqUlTwUU6s2H7v7fC+AVNDyPlqqrSucx4R1TH1LSVSYh5qor73NCs2jJHyH5m87LCi/xbXG6w/6X76ZDJAV6Lej4JrWAHf4hBA++GTGvjhq8EOyUF5xyFsKQ4Rqp3rwf+RubnaS056U8s1l3R6ZlaLqlKSP7gQ3rCkUbpv28rIDQn9jaixAUUGD4k7m2q1xMJLOp9B/o7ddNhC337PsmQuueNqXa/3PseTbNz7RV1SMObF06JH/8V29QA)
> > > > > > >
> > > > > > > I think I'll stop here.  I'm not quite down to 1 us total for both parts, but I'm close enough that you could legitimately round down to it.  :-)
> > > > > > >
> > > > > > > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1x82o7o/2025_day_17_in_review_chronospatial_computer/phjqgol/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_phjqgol)</sub>
> > > > > > >
> > > > > > > > **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Oct 18, 2026, 18:57 UTC
> > > > > > > >
> > > > > > > > I really like the way your are thinking! Macro-fusion has been a staple of OoO CPUs for a decade or two, like joining a cmp and following Jcc into a single larger op to be tracked through the rest of the pipeline.
> > > > > > > >
> > > > > > > > Here, with just 64 possible combinations, a 64-entry state machine that jumps directly from one op to the next is very nice. I'm almost tempted to try some runtime code generation here. :-(
> > > > > > > >
> > > > > > > > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1x82o7o/2025_day_17_in_review_chronospatial_computer/phjtf6v/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_phjtf6v)</sub>

---

**[u/Betapig](https://www.reddit.com/user/Betapig/)** · Oct 18, 2026, 18:19 UTC

Am I going crazy? I could've sworn 2025 only had 12 days

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1x82o7o/2025_day_17_in_review_chronospatial_computer/phjknon/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_phjknon)</sub>

> **[u/Boojum](https://www.reddit.com/user/Boojum/)** · Oct 18, 2026, 18:45 UTC
>
> The title is a typo.  This problem was [**2024** Day 17](https://adventofcode.com/2024/day/17).
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1x82o7o/2025_day_17_in_review_chronospatial_computer/phjqo1p/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_phjqo1p)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Oct 18, 2026, 23:49 UTC

I solved this day quickly and never really revisited before now, because my first try solution took under 50ms. The hardest part in m4 was how to do a right shift of a number larger than 32 bits - but after I stepped through the assembly (it's quite a short program, after all) it was obvious that only Register A was larger than 32 bits, and that it reduces by 3 bits at a time. But rather than implement a 64-bit divider to shift right, I just coded up a split of Register A into 18 high bits and 30 low bits. From there, building up the quine right to left was fairly quick.

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1x82o7o/2025_day_17_in_review_chronospatial_computer/phlj2s1/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_phlj2s1)</sub>

---

**[comment not archived]**

*This comment is missing from the archive; its replies are shown below.*

> **[u/Betapig](https://www.reddit.com/user/Betapig/)** · Oct 18, 2026, 18:51 UTC
>
> Fair, like the other reply mentioned, the title is a typo
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1x82o7o/2025_day_17_in_review_chronospatial_computer/phjs07v/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_phjs07v)</sub>
