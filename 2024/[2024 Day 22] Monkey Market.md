# \[2024 Day 22\] In Review (Monkey Market)

`Other`

Today we're back in the jungle where the item-stealing monkeys are at it again.  This time they've stolen The Historians' device, and to get it back we'll need a lot of -money- bananas.  So we turn to the Monkey Exchange Market, where monkeys are buying good hiding spots, and our experience in the jungle means we have some to sell.  We just need to know when to sell.  And fortunately for us the monkeys use a fixed PRNG... a 24-bit XORshift.

The input is just an ordered list of over 2000 numbers to seed the PRNG.  They run from about 160k to just short of 2<sup>24</sup> .  As is typical for problems using a PRNG, part 1 is just a test to verify that we've got the PRNG correct (iterate on each seed 2000 times and sum).  I was happy to have this little break, this day was one where I was dealing with brain fog and feeling slow, and it took 15 minutes just to read the question.  And so I just did the thing:

    foreach my $num (@input) {
        for (my $i = 0; $i < 2000; $i++) {
            $num = (($num <<  6) ^ $num) & 0xffffff;
            $num = (($num >>  5) ^ $num) & 0xffffff;
            $num = (($num << 11) ^ $num) & 0xffffff;
        }
        $part1 += $num;
    }

For the Smalltalk version I removed the unneeded 24-bit bitmask from the right shift... because there it makes a difference because there's no special handling for expressions, it's all message passing.  With the Perl, I left the copy-pasta in the part 1 script (I removed it for part 2).

With part 2 we get asked to use the generator.   It turns out that the buy offers are only the ones digit of these secret numbers.  We don't speak monkey to negotiate though, and so The Historian has found us a helper monkey to do that job.  This monkey is capable of recognizing a single sequence of four consecutive changes in price and then selling for us.  We can't change it between buyers, we need to pick the pattern that works the best across them all.

And my idea was just to build a hash of the "last four deltas" => "sum of last digits".  So I coded that, but it returned 25 bananas for the test case instead of 23.  So I needed to figure out how I was "cheating"... and the answer was that I forgot that the helper monkey isn't smart.  He always takes the first match (not all, not best, just first).  So I and invoked `//=` to set things only once.  Resulting in this simple code in the loop to collect all values for the sequences of a buyer:

    push( @window, ($num % 10) - $last );
    $last = $num % 10;

    if ($i >= 3) {
        $tmp{"@window"} //= $last;
        shift @window;
    }

And then collecting those into our hash (of the amount that that sequences across all buyers) after the 2000 iterations are done:

    $hash{$_} += $tmp{$_} foreach (keys %tmp);

And finally, the answer is just the best value in that after all seeds are processed:

    say "Part 2: ", max values %hash;

I did do a dc version of part 1... it is quite slow (it was 90 minutes on the old hardware, but with the trick of preallocating constants in registers it gets to 30 minutes):

    dc -f- -e'0s0 1s1 2s2 3s3 4s4 5s5 64sa32sb2048sc2000sd24se_1sf[l0d[l3Rl4Rl4~l3Rl4~l3Rdlfr^l3R*+l4dl3R+r%l4Rdl2r^l3R*l5R+rl2+dle>L]dsLxl3Rl4R++s.]s^[ld[rdla*l^xdlb/l^xdlc*l^xrl1-dl0<I]dsIx+lp+spzl0<M]dsMxlpp' <input

The difficulty here is that dc doesn't have bitwise XOR.  That's what takes the time (I did do a version using my version of dc with embedded Perl (so I could just call out to that for the XOR)... that only took 90s to run).  And most of the time I spent on this problem was experimenting with ways to do that dc to find a good one (there's an `xor` directory in this problem's directory of scripts and tests for this).  

1-bit XOR is "add without carry" so that is simply `+2%`.  It's also "absolute difference", and so `-d*` will work (again, this is only for 1-bit values)... and that's slightly faster.  However the ultimate winner, that's in that code above, was this 2-bit XOR arithmetic function I found online: `(a + b * (-1)^a ) % 4` looped 12 times.  It's still a relatively simple function to code and execute at this point and so it's a good balance.  Trying for more bits, the function's going to get uglier... this is part of the reason why XOR is good for the PRNG.

So this is essentially a break day after the daunting problem of controlling a chain of robots.  It is computationally heavy.  If we had to do a tremendous amount of this, it might start to make sense to calculate and store the full cycle (it's only 24-bits) and work from that.

⇧ **5** ⇩ (100% upvoted) · 💬 **9** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1xcbdsx/2024_day_22_in_review_monkey_market/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1xcbdsx>

---

**💬 Comments** (8 archived; Reddit counted 9) · Sort by: **Top**

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Oct 22, 2026, 15:38 UTC

My Perl version here took about 2.2 seconds for a brute force single-threaded solve.

My Rust code did the same as I've later seen pretty much every fast solver do, i.e a base-19 accumulator, as well as allocating 1/8 of the search space to each of 8 cores. (My Intel CPU has 12 total, but some are efficient and the rest are faster, choosing 8 threads seemed to find a local max speed, but with little spread from 7 to 10 threads.)

I did not consider SIMD here, even though I should have! The inner hashing code is nicely suitable for 8x32-bit SIMD.

I did get a 33% speedup when I switched from a bool array to a bitmap to check that only the first instance was valid. Since this must be zeroed for every candidate number writing less data helps.

    fn iterate(secure:u32) -> u32
    {
        let mut sec = secure;
        sec = ((sec << 6) ^ sec) & 16777215;
        sec = (sec >> 5) ^ sec; //) & 16777215;
        sec = ((sec << 11) ^ sec) & 16777215;
        sec
    }
    
    //const INIT_ATOMIC_U16: AtomicU16 = AtomicU16::new(0);
    //static mut SUM: [AtomicU16; 19*19*19*19] = [INIT_ATOMIC_U16; 19*19*19*19];
    //static mut PART1: AtomicI64 = AtomicI64::new(0);
    
    fn inner(nums:Vec<u32>) -> (i64,Vec<u16>)
    {
        let mut part1= 0;
        let mut sum:Vec<u16> = vec![0;19*19*19*19];
    
        for i in 0..nums.len() {
            let mut secret = nums[i];
            let mut sp = secret % 10;
    
            secret = iterate(secret);
            let ap = secret % 10;
            let mut d3 = (ap+9-sp)*19*19*19;
    
            secret = iterate(secret);
            let bp = secret % 10;
            let mut d2 = (bp+9-ap)*19*19;
    
            secret = iterate(secret);
            let mut cp = secret % 10;
            let mut d1 = (cp+9-bp)*19;
    
            let mut seen:[u64;(19*19*19*19+63)>>6] = [0;(19*19*19*19+63)>>6];
            for _ in 4..=2000 {
                secret = iterate(secret);
                sp = secret % 10;
                let d0 = sp+9-cp;
                let index = (d3 + d2 + d1 + d0) as usize;
                let word = index >> 6;
                let bit = 1 << (index & 63);
                if seen[word] & bit == 0 {
                    seen[word] |= bit;
                    sum[index] += sp as u16;
                }
                (d1,d2,d3) = (d0*19,d1*19,d2*19);
                cp = sp;
            }
            part1 += secret as i64;
            //println!("Secret 2000 = {}", secret);
        }
        (part1, sum)
    }
    
    

  
BTW, as you can see from the commented-out parts of my code, I briefly tried a single accumulator array, with AtomicU16 elements, but this was much slower: It is almost always better to limit the amount of cross-thread communication as much as possible!

Anyway, without SIMD I'm still only 1/3 the speed ot [u/maneatingape](https://www.reddit.com/user/maneatingape/).

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xcbdsx/2024_day_22_in_review_monkey_market/19rhnl3og9a0y/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19rhnl3og9a0y)</sub>

> **[u/maneatingape](https://www.reddit.com/user/maneatingape/)** · Oct 22, 2026, 16:16 UTC
>
> My non-SIMD code takes 1.2ms and is essentially identical as your approach. The difference could be the multi-threading. Are you using a work-stealing iterator (e.g. Rayon)? This would allow the slower E cores to pickup some of the work efficiently.
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xcbdsx/2024_day_22_in_review_monkey_market/19rhp9ywpnpqa/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19rhp9ywpnpqa)</sub>
>
> > **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Oct 22, 2026, 16:34 UTC
> >
> > Thanks! No, I have intentionally used nothing but the core language, so my multi-threading is somewhat naive:
> >
> >         let mut handles = vec![];
> >         let num_threads = 8;
> >         let chunk_size = (nums.len()+num_threads-1) / num_threads;
> >         for i in 0..num_threads {
> >             let start = i * chunk_size;
> >             let end = if i == num_threads-1 { nums.len() } else { (i+1) * chunk_size };
> >             let mut numbers = Vec::<u32>::new();
> >             for j in start..end {
> >                 numbers.push(nums[j]);
> >             }
> >             let handle = thread::spawn(move || inner(numbers));
> >             handles.push(handle);
> >         }
> >         for handle in handles {
> >             let result = handle.join().unwrap();
> >             part1 += result.0;
> >             for i in 0..(19*19*19*19) {
> >                 sum[i] += result.1[i];
> >             }
> >         }
> >
> >   
> > I have heard lots of good stories about Rayon, time for me to try it!
> >
> > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xcbdsx/2024_day_22_in_review_monkey_market/19rhq2t5vsr28/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19rhq2t5vsr28)</sub>
> >
> > > **[u/maneatingape](https://www.reddit.com/user/maneatingape/)** · Oct 22, 2026, 17:14 UTC
> > >
> > > Rayon will get you much closer, making sure all cores are occupied. Alternatively you can [write your own work-stealing](https://github.com/maneatingape/advent-of-code-rust/blob/main/src/util/thread.rs#L16-L62) iterator to stay on `std` only!
> > >
> > > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xcbdsx/2024_day_22_in_review_monkey_market/19rhrv3it9iio/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19rhrv3it9iio)</sub>
> > >
> > > > **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Oct 22, 2026, 18:58 UTC
> > > >
> > > > I have actually done this several times over the last 30 years! My approach has been to first split the work into 2 chunks, then split the first into N parts and the second into 2N to 4N parts. Each thread starts with a large part, then each time it finishes it can use XADD to allocate one of the remaining smaller chunks. A lock-free queue which has a single producer which can setup everything up front makes it very easy for all the consumers.
> > > >
> > > > The only real limitation is the need to still keep the chunks large enough to not spend too much time aggregating the partial results.
> > > >
> > > > <sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xcbdsx/2024_day_22_in_review_monkey_market/19rhwj7x5b8xv/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19rhwj7x5b8xv)</sub>

> **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Oct 22, 2026, 18:34 UTC
>
> Yeah, I didn't talk much about my Smalltalk version which does the base accumulator thing, because hashing on things tends to always be the bottleneck and using a nice Array instead is a lot faster.  I did do it base-20 though... it's easier to check things in my head, and numbers look less magical:
>
>         idx  := ((idx * 20) + (num \\ 10) - last + 10) \\ 160000.
>         last := num \\ 10.
>
>         (i >= 4) ifTrue: [
>             tmp at: idx ifAbsentPut: [last].
>         ]
>
> Note that I'm still doing tmp as a Dictionary because its better for many reasons (most notably the sparseness) and so is a lot faster.
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xcbdsx/2024_day_22_in_review_monkey_market/19rhvfj3wyepu/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19rhvfj3wyepu)</sub>

---

**[u/thondat](https://www.reddit.com/user/thondat/)** · Oct 22, 2026, 07:48 UTC

i just redid this one myself yesterday. with this challenge, i'm a little disappointed with the apparent lack of a smart solution that would allow for the global maximum to be computed more efficiently in part 2. there's packing the four-differences sequence into a 20-bit integer, yes, but apart from that there doesn't seem to be anything in the way of being asymptotically faster than the naive solution. maybe someone did find a way and i just haven't seen their post.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xcbdsx/2024_day_22_in_review_monkey_market/19rh2nfxurshv/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19rh2nfxurshv)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Oct 22, 2026, 10:50 UTC

This one is a staight-up CPU burner. My m4 solution took 20 seconds for part 1 (over 4 million shift/xor computations) and originally over 42 seconds for part 2 at the time of my star (an additional 4 million hash stores to track the best sequences), although I later squeezed it to 31s by minimizing the m4 macro work per iteration. This one solution takes longer than all of 2023 combined :)

I do recall seeing a post (but couldn't find the link quickly) on how part 1 can be sped up to just 24 operations per input line (a linear-feedback xor shift register can be reverse-engineered into the ability to look up an arbitrary nth next term from any starting point), but that does not help part 2. Using a base-19 array to encode the last time a given 4-term sequence of deltas was helpful. Maneatingape resorts to parallel computation to take advantage of each input line being an independent computation before summing results, and some SIMD magic to run 8 hashes at once (but mapping hashes back to last-seen sequence indices is too random-access to do via SIMD).

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xcbdsx/2024_day_22_in_review_monkey_market/19rharf7wscn8/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19rharf7wscn8)</sub>
