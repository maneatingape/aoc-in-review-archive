# \[2015 Day 23\] In Review (Opening the Turing Lock)

`Other`

Today we continue helping another child who's a reference to Neuromancer (probably the original Jane Marie, and not the clone).  Turns out we might be partially responsible for Wintermute escaping its guard rails.  But, it's more than a decade later, and it still hasn't killed us.

Although she might have wondered what the program does, the op codes (triple, half, jump-if-even) told me immediately that this had to be hailstone numbers and the infamous Collatz conjecture... presented as a register machine.

For implementing these, in Perl I do the dispatch table of opcode to subroutine (it's clean, simple, and organized):

    my %Op_codes = (
        'hlf' => sub { my ($r) = @_; $Reg{$r} /= 2 },
        'tpl' => sub { my ($r) = @_; $Reg{$r} *= 3 },
        'inc' => sub { my ($r) = @_; $Reg{$r}++    },

        'jmp' => sub { my ($o) = @_;     $ip += $o - 1 },
        'jie' => sub { my ($r, $o) = @_; $ip += $o - 1  if ($Reg{$r} % 2 == 0) },
        'jio' => sub { my ($r, $o) = @_; $ip += $o - 1  if ($Reg{$r} == 1) },
    );

You can see one of the usual things that needs checking... how jump offsets are handled.  Here we subtract one to account for the fact that we always increment the instruction pointer, but the machine wants to set it instead of incrementing.

The input itself follows a pattern that will be seen in future problems of this type.  The first part has the calculation of the values to be used for the parts (which will be different between inputs), and the final bit is the code that performs the operation (and will be the same).  And sure enough, it's a short loop calculating the number of steps to reach 1... very simple because the opcodes are designed for exactly this.

And so the code for this one runs really fast (part 2 actually takes about half the loops of part 1 for my input).  It also helps that the values are small and the number of steps doesn't grow quickly.  The longest stopping time for a number under 10<sup>12</sup> is only 1348 steps (for 989345275647).  I even implemented a method in the Smalltalk version to set the registers and calculate the values using the machine to test things like that:

    hailstone: n [
        reg at: #a put: n; at: #b put: 0.
        ip := 40.
        ^self run
    ]

I always like these problems... it's like getting a Christmas present, because part of the problem is wrapped.  Also, I used to do assembly work on device drivers.  This problem didn't require reverse engineering or anything fancy... just implement and run the machine.  You didn't even need to unwrap it if you didn't want to.  But that's good enough for the first one in a year that's clearly designed to be very accessible.  Later on we get to get our hands in there.

⇧ **6** ⇩ (80% upvoted) · 💬 **7** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1qkikaa/2015_day_23_in_review_opening_the_turing_lock/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1qkikaa>

---

**💬 Comments** (7 archived) · Sort by: **Top**

---

**[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Jan 23, 2026, 09:29 UTC

I had a nice closed form solution to this one, but I forgot to check it in. Shouldn't be too hard to work it out again...

;)

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1qkikaa/2015_day_23_in_review_opening_the_turing_lock/o17kt4b/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o17kt4b)</sub>

> **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jan 23, 2026, 12:18 UTC
>
> Was it anything like Fermat's proof that didn't fit in the margins? 😉
>
> <sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1qkikaa/2015_day_23_in_review_opening_the_turing_lock/o184zr8/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o184zr8)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jan 23, 2026, 11:18 UTC

This puzzle has the annoying property that some people get lucky with inputs that never exceed 31 bits, while others get a puzzle where the sequence uses bit 32 along the way (I couldn't find any evidence in the megathread of needing more than 32 bits, but absence of evidence is not proof). Of course, I got to be one of the unlucky people assigned an input that required 32 bits - and it was quite a head-scratcher to me to figure out why my answer was wrong until I saw negative numbers when stepping through the execution. Thankfully my input didn't go to 33 bits; but my m4 code can now handle any integer size (even an input that exceeds 64 bits) - although not necessarily very fast (my m4 bigint library that I wrote for advent of code for other years does not have optimal big-O behavior when the integers get big - this was the first puzzle of 2015 that needed to use it). Moral of the story - if your language only has signed integers, and lacks easy access to unsigned or bigint math, you have a bit more work to do on this one.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1qkikaa/2015_day_23_in_review_opening_the_turing_lock/o17x2tb/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o17x2tb)</sub>

> **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jan 23, 2026, 16:26 UTC
>
> If you want to test your arbitrary-width integer implementation, solve for a starting n of 14727207461063895711 (the largest number listed in this [OEIS](https://oeis.org/A006877/b006877.txt) sequence); I got &#8203;<details><summary>Spoiler</summary>2442</details> in just 635ms of runtime.
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1qkikaa/2015_day_23_in_review_opening_the_turing_lock/o19gr56/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o19gr56)</sub>

> **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Jan 23, 2026, 12:00 UTC
>
> That's very interesting... I never thought to check how high the values go in the calculation here.  In my case, both parts fit in 27-bits.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1qkikaa/2015_day_23_in_review_opening_the_turing_lock/o182jnm/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o182jnm)</sub>

> **[u/ednl](https://www.reddit.com/user/ednl/)** · Jan 23, 2026, 13:02 UTC
>
> Oh hah. I had just used uint64_t after reading "The registers [...] can hold any non-negative integer" but it turns out that for my input part 1 fits in 26 bits, part 2 in 30 bits.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1qkikaa/2015_day_23_in_review_opening_the_turing_lock/o18bozn/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o18bozn)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jan 23, 2026, 12:33 UTC

[https://www.reddit.com/r/adventofcode/comments/3xxhxl/day\_23\_further\_exercises/](https://www.reddit.com/r/adventofcode/comments/3xxhxl/day_23_further_exercises/) was a fun diversion on whether the virtual machine you implemented might be Turing (tarpit) complete. Plus it got a reference to the obligatory xkcd, as well as responses from Eric (always fun to hear from the puzzle's creator). Your input file will never execute hlf on an odd number, but depending on what your implementation of hlf does, it might be usable for some interesting effects.  At the time, no one concluded whether two registers and the set of instructions was enough, but I was led to understand that with a third register, copying becomes easier, at which point you can emulate a stack, at which point you can emulate multiple stacks (albeit with exponentially more work), at which point you can emulate a universal Turing machine.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1qkikaa/2015_day_23_in_review_opening_the_turing_lock/o1878jo/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o1878jo)</sub>
