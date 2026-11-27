# \[2024 Day 7\] In Review (Bridge Repair)

`Other`

Today we need to cross a bridge which is currently under repair, only the final calibrations remain, but the engineers have a problem: Each calibration consist of a target value and a computation which is supposed to reach that value. A group of nearby elephants have stolen all the operators so that only the numbers remain, our task is to figure out where we can insert '\*' (multiplication) or '+' (addition) between the numbers to make it come out OK.

These equations ignore normal operator precedence rules, both are at the same level and will be applied as soon as possible.

In the test data set the number of values is so low that it seems OK to just try all combinations, in the real input we find up to 12-14 numbers but we would still only need to test 4096-16384 possibilities.

However, it is immediately clear that if the last operator is a multiplication, then the target value must be divisible by the last number. Otherwise it must be an addition, so then we can just subtract that value from the target and retry with the remaining set.

The obvious choice is therefore a recursive descent where we for each level first test if multiplication works, if so divide and recurse down, otherwise subtract and recurse.

This process finished in a ms or two in Perl.

For Part2 we are told that one elephant had hidden away a third operator, concatenation!

At this point all Perl programmers rejoiced since for Perl any number is both a string and a numeric value, so that checking if the last N digits match an N-digit value is dead simple, and so is removing the corresponding digits from the current target so that we can recurse.

My Rust code started out with the exact same logic, converting numbers to ascii and back for each concatenation attempt, and it took about twice as long as the Ape, even though I started with a sanity check: For concatenation to be possible, the last digits had to match so I checked this before doing the string conversion and comparison.

After I had stared at this logic for a while I realized that I could repeat the final digit check until it either stopped matching or all digits were OK, at which point the temporary target would contain the remaining leading digits, without any need for any binary-to-ascii and ascii-to-binary conversions!

At this point the inner logic was quite short & nice, it ran in 163 us:

    fn try_part2(target:u64, nums:&Vec<u64>, pos:usize) -> bool
    {
        if pos == 0 {return false;}
        let pos = pos - 1;
        let n = nums[pos];
        if pos == 0 { return n == target; }
    
        if target % n == 0 {
            let rem = target / n;
            if try_part2(rem, nums, pos) {return true;}
        }
        let mut n2s = n;
        let mut t2s = target;
        while n2s > 0 && n2s % 10 == t2s % 10 {
            n2s /= 10;
            t2s /= 10;
        }
        if n2s == 0 {
            if try_part2(t2s, nums, pos) {return true;}
        }
    
        let diff = target - n;
        try_part2(diff, nums, pos)
    }

I guessed that [u/maneatingape](https://www.reddit.com/user/maneatingape/) should have very similar logic, his time of 136 us on an Apple CPU could easily be explained by the optimized divider circuit in later Apple cores, but when I tested with cargo bench year2024::day07 I got 133 us on my Intel CPU, so he is still a fraction more efficient!

I am using the standard library to split the input into lines, I then parse each line with an extract\_u64() function. When I tried to go hardcore with a full custom input parser, it turned out to be significantly slower.

⇧ **4** ⇩ (83% upvoted) · 💬 **8** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1wzg1fj/2024_day_7_in_review_bridge_repair/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1wzg1fj>

---

**💬 Comments** (8 archived) · Sort by: **Top**

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Oct 7, 2026, 10:50 UTC

I got my stars in m4 by trying all combinations of operators running forwards - no division necessary, but 64-bit multiplication built on top of 32-bit math coupled with lots of branching meant over 5 minutes of runtime. Then I implemented working the problem in reverse; m4 being like perl where concatenation is easy to undo, but undoing multiplication requires implementing 64-bit divide. But I got my biggest speedup when I realized that many of the divisors are single digits, and that it was faster to check divisibility using 32-bit math analysis to avoid the full effort of a 64-bit divide whenever possible. For example, division by 2 is only worthwhile if the last digit is even, division by 4 if the last two digits are divisible by 4, and so on. For divisibility by 7, my fast 32-bit check is splitting the decimal number into 6-digit chunks (right justified, at most 3 chunks for our input size), adding those together, and seeing if that sum of chunks is divisible by 7 (chunking by 6 tests for divisibility by 999999 or any of its factors, and 7 is a factor of 999999). The end result is a solution completing in 3 seconds.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wzg1fj/2024_day_7_in_review_bridge_repair/peeksvo/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_peeksvo)</sub>

> **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** `OP` · Oct 7, 2026, 22:18 UTC
>
> I suspect you could make this faster with a table of 1000 64-bit reciprocals! You have a number of spare bits to work with so the reciprocals don't need full 64.5 bits of precision...
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wzg1fj/2024_day_7_in_review_bridge_repair/peitvpg/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_peitvpg)</sub>

---

**[u/maneatingape](https://www.reddit.com/user/maneatingape/)** · Oct 6, 2026, 22:31 UTC

This problem has a very satisfying [compact recursive solution](https://github.com/maneatingape/advent-of-code-rust/blob/main/src/year2024/day07.rs#L77-L88). For concantenation as the numbers are less than 1000 it was faster to just use

    fn next_power_of_ten(n: u64) -> u64 {
        match n {
            0..10 => 10,
            10..100 => 100,
            _ => 1000,
        }
    }

instead of the more general but slower [ilog10](https://doc.rust-lang.org/stable/std/primitive.u64.html#method.ilog10).

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wzg1fj/2024_day_7_in_review_bridge_repair/pebdiap/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pebdiap)</sub>

> **[u/ednl](https://www.reddit.com/user/ednl/)** · Oct 7, 2026, 01:47 UTC
>
> I used the length of the number during parsing, so only once per number which might be a little faster. Not sure if the runtime is dominated by the large number of combinations anyway.
>
>     static const int mag[4] = {1, 10, 100, 1000};  // every num is less than 1000
>     unsigned num = 0, len = 0;
>     for (; *c & 16; ++len)  // until space or newline
>         num = num * 10 + (*c++ & 15);
>     eq->num[i] = num;
>     eq->mag[i] = mag[len];
>
> But wow, what made a huge difference is putting the operations in order concat-mult-add like you did. I originally had add-mult-concat with the idea to try the fastest operation first but I should have guessed that the alternative gives a better chance of culling the branch. Time went from 116 to 67 µs on the M4. M1: 156 µs, Pi5: 284 µs. https://github.com/ednl/adventofcode/blob/main/2024/07.c
>
> <sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wzg1fj/2024_day_7_in_review_bridge_repair/pecfy7j/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pecfy7j)</sub>
>
> > **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** `OP` · Oct 7, 2026, 08:04 UTC
> >
> > It was obvious in Part1 that you want the operation that reduces the target maximally to be tried first, in order to find short solutions as fast as possible.
> >
> > For Part2 I still did mul first, then concatenation, since testing mul was so much easier when I was still doing Perl ascii operations.
> >
> > Sitting in bed with my Surface, I found that it was just a few us faster to try concatenation before mul.
> >
> > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wzg1fj/2024_day_7_in_review_bridge_repair/pedzwhh/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pedzwhh)</sub>

> **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** `OP` · Oct 6, 2026, 22:36 UTC
>
> That's unfair!
>
> I had pretty much the exact same logic, except I included explicit code for up to 10K, plus a fallback to the generic code if it was even larger.
>
> This too-general version ran in one or two us more than my original code, so I reverted it. :-(
>
> BTW,I never even considered ilog10, that would be far too slow when we only need the number of digits.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wzg1fj/2024_day_7_in_review_bridge_repair/pebenyz/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pebenyz)</sub>
>
> > **[u/maneatingape](https://www.reddit.com/user/maneatingape/)** · Oct 6, 2026, 22:48 UTC
> >
> > Ha, I went the opposite way! Started with something very similar to your code:
> >
> >     fn next_power_of_ten(n: u64) -> u64 {
> >       let mut power = 10;
> >
> >       while power <= n {
> >           power *= 10;
> >       }
> >
> >       power
> >   }
> >
> > but this was much slower at ~170µs.
> >
> > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wzg1fj/2024_day_7_in_review_bridge_repair/pebgxkp/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pebgxkp)</sub>
> >
> > > **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** `OP` · Oct 7, 2026, 07:59 UTC
> > >
> > > My main idea was to avoid div/mod operations as much as possible unless the divisor is a constant, so that's why I did the digit loop for concatenation. When I switched back to explicit checks for 10/100/1000 range and skipped both the 10K and the fallback, my code did get consistently faster, but not quite enough to make up for the entire difference. I guess I'll have to compare our codes to see what remains...
> > >
> > > PS. The desire to have exposed constants I the reason I did not try [u/ednl](https://www.reddit.com/user/ednl/) 's idea to record the length/magnitude of each input while parsing them.
> > >
> > > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1wzg1fj/2024_day_7_in_review_bridge_repair/pedzb8f/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pedzb8f)</sub>
