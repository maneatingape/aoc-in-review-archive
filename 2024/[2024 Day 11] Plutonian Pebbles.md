# \[2024 Day 11\] In Review (Plutonian Pebbles)

`Other`

Today we find ourselves on Pluto, and leave the searching of the infinite doughnought maze to the Historians.  Our attention is instead taken by a set of what appear to be quantum-locked stones, that move and reproduce whenever we blink.  Each stone has a number, and they're in a perfectly straight line... numbers with an even number of digits split, else they get multiplied by 2024 (or incremented to 1 if 0).  The starting configuration for my input has 8 stones, with a 0 plus numbers with each of 1-7 digits.

This one is one of those one's where it emphasizes that the stones are ordered in a line, which should make you think how important that really is.  Especially since the answer we want is order independent.  And when you start looking at it that way, you see that you've got things in states, that have products that are independent and never interfere with the produces of others.  In other words, it's a Lanternfish problem.

And so typical Lanternfish approaches are going work for getting the scale up for part 2.  So with Smalltalk that's moving things from a Bag of states to a new Bag based on the rules, but with Boolean extended for promotion to Integer... making that line the same as the Perl (which uses hashes).  In Perl I used `substr` to split the numbers in half, but arithmetic is much faster in Smalltalk for this:

    stones contents keysAndValuesDo: [ :value :num |
        len := (value floorLog: 10) + 1.    " Note: floorLog returns 0 for value == 0 "
        (len even) ifTrue: [
            factor := 10 raisedToInteger: len // 2.
            next add: value // factor  withOccurrences: num.
            next add: value \\ factor  withOccurrences: num.
        ] ifFalse: [
            next add: value * 2024 + (value == 0)  withOccurrences: num.
        ]
    ].

Of course, there's one little detail to worry about with this problem and Lanternfish approaches... and that's that you should be somewhat concerned that the rules might be potentially open ended or very chaotic making the number of states explode with the stones.  But this problem is nicely designed not to do that... my input tops out at 3811 states (and only 3759 are used for the first 75 generations), with the largest at ~38.6 bits.  That's a very large matrix if you want to do that Lanternfish approach.

Since the input is numbers, I did do a dc solution for this one where you can just echo in the number of blinks you want:

    echo 75 | dc -finput -e'?st[1+]s+[*1+q]sZ[_4R++s.q]sM[+s.A0 0]sH[dZ2/Ar^~3Rd3RrlRx_3RlRx+d3R:mq]sE[d0=Zd1-3RdA0*4R+dd9d^<H_4R;md0<MrdZ2%3R=E2024*d0=+rlRxd3R:m]sR0[rltlRx+z1<L]dsLxp'

This was originally written for v1.4.1, but you needed a hacked version like mine with skip lists if you wanted it to run reasonably (otherwise it could take minutes because of all the array accessing... it's fast to 50, but then it explodes).  But the use of `?` here just to read the number of blinks and is not a problem for dc v1.5.2 with hash table arrays, so it run well with that.

⇧ **6** ⇩ (100% upvoted) · 💬 **9** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1x30ev5/2024_day_11_in_review_plutonian_pebbles/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1x30ev5>

---

**💬 Comments** (9 archived) · Sort by: **Top**

---

**[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Oct 11, 2026, 12:04 UTC

I found this one very reminiscent of the [Collatz conjecture](https://en.wikipedia.org/wiki/Collatz_conjecture); maybe a tiny nod towards [2015 day 23](https://adventofcode.com/2015/day/23)?

[u/light\_ln2](https://www.reddit.com/user/light_ln2/) did a very nice bit of maths in [this post](https://www.reddit.com/r/adventofcode/comments/1hbtz8w/2024_day_11_every_sequence_converges_to_3947/) to prove that there was a finite set of around \~4,000 attractors that everyone's solution would converge to.

<sub>⇧ **6** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1x30ev5/2024_day_11_in_review_plutonian_pebbles/pf86qz0/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pf86qz0)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Oct 11, 2026, 08:04 UTC

I really enjoyed this one!

This was both very easy, and quite hard: The logic is somewhat reminiscent of Game of Life, except everything happens in a straight line.

For Part1 we're asked to simulate 25 blinks (generations), this is just small enough that brute force works, and I used that to solve it in a few minutes, just followed the rules for every stone.

At the end of those 25 rounds I had 233K stones, but with the exponential growth in the number of stones I knew that Part2, which asked for 75 generations, would make this approach infeasible.

I did not remember the Lanternfish problem exactly (with just 8 or 9 possibe states), but realized that every stone with a given value would behave in exactly the same way, so instead of simulating all of them I could just count how many I had and propagate the count to the new value(s).

In Perl this really cried out for a hashmap converting each stone value to the result of simulating the next blink.

In Rust I used a hashmap to allocate a sequence index to each stone number as it first turned up (effectively a "perfect hash" generated on the fly), each stone was therefore a small struct:

    struct Stone {
        stonevalue:u64,
        left:u32,
        right:u32,
    }

I gathered these stones into a StoneList which had the stones themselves, a vector of the corresponding counts, and the HashMap converting stone numbers to a 1-based index, reserving 0 as a none marker.

    struct StoneList {
        stones:Vec<Stone>,
        stone_cnt:Vec<u64>,
        stone_index:HashMap<u64, u32>,
    }

The Perl version uses 94 ms on Surface while Rust reduces this to 1.1 ms, so about 80 x faster.

I used the Perl version to search for a faster but still good enough hash to handle the 3758 different stone values my input generates, but the Rust code still uses the default hasher. I suspected that a significant part of the speed difference (about 3 x) between my code and Ape lies somewhere in this region, since my core algorithm seemed sound:

        fn update(&mut self, ix:usize ) -> (u64,u32,u32){
            let cnt = self.stone_cnt[ix];
            let mut left = self.stones[ix].left;
            let mut right = self.stones[ix].right;
            if left == 0 {  // Only true the first time a new stone number is processed
                let value = self.stones[ix].stonevalue;
                let stonestr = format!("{}", value);
                let l = stonestr.len();
                if l & 1 == 0 {  // Even number of digits?
                    let half = l>>1;
                    let left_half = &stonestr[0..half];
                    let right_half = &stonestr[half..];
                    left = left_half.parse::<u32>().unwrap();
                    right = right_half.parse::<u32>().unwrap();
                    left = self.get_idx(left as u64);
                    right = self.get_idx(right as u64);
                    self.stones[ix].left = left;
                    self.stones[ix].right = right;
                } else if value == 0 {
                    left = self.get_idx(1);
                    self.stones[ix].left = left;
                } else {
                    left = self.get_idx(value*2024);
                    self.stones[ix].left = left;
                }
            }
            (cnt,left,right)
        }

To verify this I tried FxHashMap instead of the default HashMap, but this made just a tiny difference, that's when I realized that using format!() to convert a value to ascii, then check the resulting length was OK in Perl, but in Rust it is far faster to write a function to directly check both the odd/even length, and the divisor needed to split the value:

    let mut pairs = 100;
    let mut divisor = 10;
    while pairs <= value { // Max 6 itferations, often zero
      pairs *= 100;
      divisor *= 10;
    }
    if value * 10 >= pairs { // Even number of digits
      left = value / divisor;
      right = value % divisor;
    ...
    

I entertained myself considering other ways to do the integer log100(value), one idea was to borrow the Quake InvSqrt() trick: Convert the value to floating point, then extract the last 3 exponent bits and the first 3 or 4 mantissa bits for a 64 or 128-entry table. This table contains the number of digit pairs, due to the truncated mantissa it can be off by 1, so after we get the lookup result, test and do a single iteration of the code above.

Another approach is similar, starting with a findfirst1() that gets the binary magnitude. Combine with the most significant bits for a lookup like above.

Finally, to use one more Quake idea, a very simple quadratic approximation over the mantissa part can decrease the number of off-by-one guesses a lot, maybe even below one percent.

All in all, one of the more interesting puzzles this year!

<sub>⇧ **5** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1x30ev5/2024_day_11_in_review_plutonian_pebbles/pf7bwjz/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pf7bwjz)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Oct 11, 2026, 11:19 UTC

My m4 solution actually used brute force for the part 1 star. That was a 4-second runtime because of the 64-bit math emulations for some of the stone values, plus the sheer number of stones when preserving order rather than grouping same-numbered stones, with a comment guessing that I'd have to refactor into a recurrence relationship for part 2. Sure enough, my next commit was that refactor, and got part 1 down to 150ms. And unlike lanternfish where the recurrence was easy to express as a matrix for O(log n) generational computation (via matrix multiplications up to O(m<sup>3</sup>) in effort in generational skip), here the recurrence relationship would need a matrix of several thousand rows and columns, where O(m<sup>3</sup>) is decidedly out of range so O(n) generations of O(m) value-tracking is the only viable approach.

My part 2 runtime is still rather lengthy, at over 3 seconds due to the sheer number of distinct stone values all needing to undergo tracking as the counts grow into 64-bit values themselves. Still, despite this having more distinct values recurring between generations than other lanternfish problems, by now it was a well-known solution approach for me.

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1x30ev5/2024_day_11_in_review_plutonian_pebbles/pf803nd/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pf803nd)</sub>

---

**[u/ednl](https://www.reddit.com/user/ednl/)** · Oct 11, 2026, 07:46 UTC

I got a very reasonable runtime (0.6 ms) by just caching the first 1000 stones per blink, but I'll try a hash table later today.

    #define CACHESIZE 1024  // power of 2 for quicker indexing
    static int64_t cache[BLINK2][CACHESIZE];

What also helped though was figuring out an ilog10 function, so that was fun.

    const int64_t pow10[] = {
        INT64_C(1),   // 10^0: 1 digit
        INT64_C(10),  // 10^1: 2 digits, etc.
        INT64_C(100),
        // [...]
        INT64_C(100000000000000000),
        INT64_C(1000000000000000000)};  // 10^18: 19 digits (INT64_MAX=9223372036854775807: 19 digits)
    const int dig10[] = {
                        19, 18,18,18,18,  // index=0 (19/20 digits) unreachable for int64_t
        17,17,17, 16,16,16, 15,15,15,15,
        14,14,14, 13,13,13, 12,12,12,12,
        11,11,11, 10,10,10,  9, 9, 9, 9,
        8, 8, 8,  7, 7, 7,  6, 6, 6, 6,
        5, 5, 5,  4, 4, 4,  3, 3, 3, 3,
        2, 2, 2,  1, 1, 1,  0, 0, 0, 1};  // index=64 for x=0 => 1 digit
    int digits(const int64_t x)
    {
        const int approx = dig10[x ? __builtin_clzll(x) : 64];  // clz undefined for x=0
        return approx + (x >= pow10[approx]);
    }
    lldiv_t split(const int64_t x, const int evennumdigits)
    {
        return lldiv(x, pow10[evennumdigits >> 1]);
    }

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1x30ev5/2024_day_11_in_review_plutonian_pebbles/pf79nio/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pf79nio)</sub>

> **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Oct 11, 2026, 09:25 UTC
>
> When I replaced the ascii digit counting/splitting with the pair of digits loop to check for even number of digits and also find the splitting divisor, my runtime dropped by 1/3. I'm still not all the way down to [u/maneatingape](https://www.reddit.com/user/maneatingape/) (as usual).
>
> I could try an ugly hack and precalculate reciprocals for all powers of 10 up to 8 or 9 digits...
>
> Re your use of ctlz(): Unlike the find first 1 bit, CTLZ is supposed to be well defined for 0 afair?
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1x30ev5/2024_day_11_in_review_plutonian_pebbles/pf7lksf/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pf7lksf)</sub>
>
> > **[u/ednl](https://www.reddit.com/user/ednl/)** · Oct 11, 2026, 10:09 UTC
> >
> > GCC says no:
> >
> > > Built-in Function: int __builtin_clz (unsigned int x)
> > >
> > > Returns the number of leading 0-bits in x, starting at the most significant bit position. If x is 0, the result is undefined.
> >
> > From: https://gcc.gnu.org/onlinedocs/gcc/Bit-Operation-Builtins.html
> >
> > Old discussion: https://stackoverflow.com/questions/19527897/how-undefined-are-builtin-ctz0-or-builtin-clz0
> >
> > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1x30ev5/2024_day_11_in_review_plutonian_pebbles/pf7qvwr/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pf7qvwr)</sub>
> >
> > > **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Oct 11, 2026, 10:42 UTC
> > >
> > > That's sad: The actual x86/64 opcode LZCNT differs from the old BSR specifically by making a zero input well-defined. The fun part is that LZCNT is implemented as prefix byte in front of the BSR opcode, so on a CPU older than Haswell (Sep 2013), you would fail on a zero.
> > >
> > > Have you tried Godbolt to see how it is implemented?
> > >
> > > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1x30ev5/2024_day_11_in_review_plutonian_pebbles/pf7v6i6/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pf7v6i6)</sub>
> >
> > > **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Oct 11, 2026, 21:08 UTC
> > >
> > > How do you feel about bumping up to C23?
> > >
> > > stdc\_leading\_zeros\_ull has well defined behaviour at 0 and compiles nicely with the right flags
> > >
> > > |Compiler|\-march/-mcpu|Instruction|
> > > |:-|:-|:-|
> > > |x86-64 GCC|&lt;none>|BSR with explicit test for 0|
> > > |x86-64 GCC|\-march=x86-64-v3|LZCNT|
> > > |ARM64 GCC (Pi 5)|&lt;none> or -march=armv8-a|CLZ|
> > > |armv8 Clang (M4)|&lt;none> or -mcpu=apple-m4|CLZ|
> > > |armv8 Clang (M1)|&lt;none> or -mcpu=apple-m1|CLZ|
> > >
> > > (all checked with godbolt)
> > >
> > > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1x30ev5/2024_day_11_in_review_plutonian_pebbles/pfbnh9m/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pfbnh9m)</sub>
> > >
> > > > **[u/ednl](https://www.reddit.com/user/ednl/)** · Oct 12, 2026, 00:40 UTC
> > > >
> > > > Thanks!
> > > >
> > > > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1x30ev5/2024_day_11_in_review_plutonian_pebbles/pfcsxxi/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_pfcsxxi)</sub>
