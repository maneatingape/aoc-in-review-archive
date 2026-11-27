# \[2016 Day 20\] In Review (Firewall Rules)

`Other`

So today, we engage in corporate espionage by placing a small hidden computer for use later.  But we need to find IPs that get through the EBHQ firewall.

The input is a list of ranges, limited to unsigned 32-bit ints.  And we're asked to first find the minimum value not in those ranges.  Which is a nice problem because it does lead people into a good solution for part 2.  Because it encourages getting people to look at the ranges with low values, starting with the one at 0.  That tells you that the minimum is at least 1 greater than the end of that range.  At which point you might scan the list to see if there's a range contains that... and if so, you're good up to 1 past its end.  And so on.  Leading people into a sweeping scan for part 2, with prompting first sorting the list of ranges to make finding what you want next easier.

Of course, with ranges there are so many things that invoke Murphy's Law, which means that I always go into them focusing and checking the small details.  Are the ranges inclusive or exclusive?  When I'm calculating the length of a range... do I count rails or fenceposts?  At each step there are two options, and it pays to double check and make sure you're getting the right one.

Two things I did notice about my input for this one... the answer for part 2 is exactly the number of gaps I found.  So each gap is only 1 long.  Which is to say, 2 apart... not 1 apart.  And the input makes sure that your code doesn't mistakenly count 1 apart as a hole (there are 133 of those in my input).  The other thing I noticed is that my input does have the maximum in a range... so it's not checking that I've accounted for a hole above the listed ranges (which I did code for, but wasn't needed for the answer).

And so, as range problems go, this is a nice one.  It's certainly easier than what a "day 20" problem would mean later.  But it's a Tuesday problem.  There were meatier problems on the weekend, and this provides a little break so people that aren't done with those yet.

⇧ **4** ⇩ (83% upvoted) · 💬 **6** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1r9q8gp/2016_day_20_in_review_firewall_rules/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1r9q8gp>

---

**💬 Comments** (9 archived; Reddit counted 6) · Sort by: **Top**

---

**[u/Boojum](https://www.reddit.com/user/Boojum/)** · Feb 20, 2026, 09:15 UTC

For Part 1, at least in my input, I noticed that one of the blocked ranges starts at zero.  So I could conveniently sort the ranges lexicographically, take the IP just past past the end of the first range, and then iterate over the ranges until I either found it was in a gap, or found the next range that covered it and then look at the first value after *that* range, and so on.

For Part 2, I went ahead and just sorted and merged the ranges down (which would admittedly have trivialized Part 1), and then subtracted the sum of their lengths from 2<sup>32.</sup>

For range problems, I generally find it easiest to normalize them to [half-open intervals in [low, high) form](https://www.cs.utexas.edu/~EWD/ewd08xx/EWD831.PDF) if they aren't in that form already.  That was a lesson that I learned from studying the C++ standard library's containers and algorithms, and it led to a drastic reduction in off-by-one errors once I took it to heart.

<sub>⇧ **4** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1r9q8gp/2016_day_20_in_review_firewall_rules/o6e69kx/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o6e69kx)</sub>

> **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Feb 23, 2026, 21:19 UTC
>
> [u/Boojum](https://www.reddit.com/user/Boojum/) I also try to use \[start..end> on all sorts of range queries, we even had one of those in 2025 afair?
>
> I.e both then and in 2016 it made a lot of sense to extend all inclusive range ends by one to be exclusive, since that makes merging neighboring ranges trivial. I did in fact do this in my own code for a long time (since 1985 or so?), it wasn't until reading the C++ stl docs that I understood that this wasn't just a good idea, it was the RULE. :-)
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1r9q8gp/2016_day_20_in_review_firewall_rules/o70tsp6/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o70tsp6)</sub>

> **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Feb 20, 2026, 16:33 UTC
>
> >I'm going to guess everyone had a range starting at 0?
>
> Yes, because otherwise the part1 answer would have been 0 ;)
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1r9q8gp/2016_day_20_in_review_firewall_rules/o6g472x/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o6g472x)</sub>

---

**[u/ednl](https://www.reddit.com/user/ednl/)** · Feb 20, 2026, 09:42 UTC

I don't remember if I had noticed that both 0 and u32max were in the input file. Zero probably yes, for part 1, but either I didn't notice the max or I needlessly kept it general for part 2; initialising `allow=0` would have sufficed:

    // Init: max + 1 + allow = min (includes u32 overflow)
    // => allow = min - max - 1 (still works for max=UINT32_MAX)
    uint32_t allow = block[0].lo - block[n - 1].hi - 1;
    for (i = 1; i < n; ++i)
        allow += block[i].lo - block[i - 1].hi - 1;

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1r9q8gp/2016_day_20_in_review_firewall_rules/o6e92hz/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o6e92hz)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Feb 20, 2026, 11:42 UTC

I like half-open ranges for problems like these,  although the use of the full u32 range makes this interesting to cope with wraparound.
Over the years (as recently as 2025 day 5)  I've attempted range merges with different approaches. While it is possible to account for start and end ranges and overlaps in one pass (six different overlap cases to think about between the four points comprising two ranges) it really is less complex to sort by only one of the two endpoints them making a linear pass over the result to do merges.
My real story with this puzzle was solving it in m4. Most languages come with a built-in sort (my C solution used qsort, for example). But m4 does not - I get to write my own. And m4 only has signed 32-bit math - to sort that properly, I can add (or subtract, overflow makes it the same) 0x80000000 before sorting, then add it again for mapping the first value back to the part 1 answer. My original m4 answer just used an O(n<sup>2)</sup> bubble sort and took over 1.8 seconds to chew through the 1000 lines with more than half a million eval. I also tried a minheap (500ms) and AVL tree (150ms) for sorting. But my fastest solution exploited that the ranges are all fixed width 32-bit numbers - by dividing each input into an 8-bit prefix and a 24-bit suffix, I was able to do an O(n) radix sort into 256 buckets, at which point an average of 4 ranges per bucket was easy to do an O(n<sup>2)</sup> bubble sort on a much smaller n, and pop out the answer in under 60ms, and in fewer lines of code than the minheap or AVL tree (down to 15000 eval). A split into 1000 buckets of the first three decimal digits after padding out to constant width might also work nicely.

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1r9q8gp/2016_day_20_in_review_firewall_rules/o6emt2a/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o6emt2a)</sub>

> **[u/ednl](https://www.reddit.com/user/ednl/)** · Feb 20, 2026, 15:08 UTC
>
> Great idea with the buckets. Max count per bucket was 16 for my input (in bucket 0), with 7 more buckets with 10 or more. Bash:
>
>     (for n in $(cut -d- -f1 input.txt | sort -n); do echo $((n/16777216)); done) | uniq -c
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1r9q8gp/2016_day_20_in_review_firewall_rules/o6fm151/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o6fm151)</sub>
>
> > **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Feb 20, 2026, 16:29 UTC
> >
> > Mine populated 250/256 buckets, with 19 in bucket 0, and 9 other buckets with 10-12 items.  When splitting by 3-digit decimal instead of leading 8 bits, I got 382/430 buckets, with 16 in bucket 0 and only 2 other buckets with 10-11 items.  Bucket 0 being over-represented makes sense, since the part1 answer landed in bucket 0 for me.
> >
> > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1r9q8gp/2016_day_20_in_review_firewall_rules/o6g37n0/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o6g37n0)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Feb 24, 2026, 11:04 UTC

I took a quick attempt on a Rust version of this one, turned out it is so quick that parsing became the major time sink!

After I replaced the range parsing

    let r:Vec<u64> = line.split('-').map(|s| s.parse::<u64>().unwrap()).collect();

with explicitly picking up two numbers, the time dropped from 79 to 39 us:

            let mut
    s
     = 0;
            let mut
    e
     = 0;
            let bytes = line.as_bytes();
            for i in 0..bytes.len() {
                if bytes[i] == b'-' {

    s
     =
    e
    ;

    e
     = 0;
                }
                else {

    e
     =
    e
    *10 + (bytes[i] - b'0') as u64;
                }

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1r9q8gp/2016_day_20_in_review_firewall_rules/o747mju/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o747mju)</sub>

> **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Feb 25, 2026, 13:12 UTC
>
> A final note on parsing unsigned integers, where you have to multiply by 10 on every iteration:
>
>      ;; rsi input string, rax return value, rcx = string end
>      xor rax,rax
>     next:
>      movzx rbx,byte ptr [rsi]   ; First clock cycle
>      lea rdx,[rax+rax*4]        ; All operations
>      inc rsi                    ; are independent
>     
>      lea rax,[rbx+rdx*2-'0']    ; Second clock cycle
>      cmp rsi,rcx                ; ditto
>       jb next
>     
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1r9q8gp/2016_day_20_in_review_firewall_rules/o7bjjyx/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o7bjjyx)</sub>
