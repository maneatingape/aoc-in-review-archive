# \[2016 Day 5,14,17\]  The MD5 Problems

`Other`

Since I covered my thoughts on the use of MD5 for problems with the 2015 one, and don't have much more to say about these, I figured I might as well collect the three of them into a single post.  Feel free to compare and contrast.

**How About a Nice Game of Chess?**

For day 5, we're faced with finding a password for a security door in the classic "one character at a time" movie trope way.  Much like the MD5 problem of 2015, this is grinding for digests that begin with a string of 0s.  It mostly serves to verify that you have a working MD5 implementation.  

It's still memorable for me in that it had the extra challenge of visualization: 'Be extra proud of your solution if it uses a cinematic "decrypting" animation'.  When I read that, I thought for a moment and realized I could do that simply by using carriage returns and overwriting.  A thing that I've regularly used for status lines in AoC ever since.  You do need to make sure things get flushed though (typically either using stderr or setting autoflush), otherwise it will get buffered and you lose the "animation".

**One-Time Pad**

For day 14, we need to generate some more keys for a one-time pad to communicate back with Santa.  I remember thinking that part 2 was really nothing... but looking back now, I see why it's there.  It makes people that use the most basic solution for part 1 rethink what they were doing.

Because, if you were just following the instructions, you might code things so that when you find a potential key (one with a triple), you then verify it by checking the next 1000 for the quintuple.  And if you were just hammering MD5 all the time, that's a bunch of extra work that's going to be 2016 times worse with part 2.  Encouraging at least thinking about caching, because the validation is still part of the stream.

The reason I missed that though, is because this is another problem where after reading the problem the first time, I turned it around in my head, and have only ever remembered it in the backwards way.  Since we're working on a stream sequentially and the quint comes after the trips, that's when it feels right to do the validation.  You just need to collect relevant information until then.  So I just keep queues for all 16 values recording the indices of any found trips, and when I get a quint, I run the appropriate queue, and toss out the ones that are too old and grab the rest (each quint validates about 7±3 keys).

**Two Steps Forward**

For day 17, we get the last MD5 problem... and one that makes use of the PRNG nature to produce a hidden maze (of a small 4x4 grid of room leading to a secure vault).

For this one, I used basic DFS with recursion.  This is the earliest problem that made me turn off recursion warnings in Perl... part 2 goes a bit deep (but the branching and scale are such that the script completes almost immediately anyways).  This is another little problem that's a good introduction for someone wanting to try recursion... it's not too complex, and there's no need to worry about what you've visited, because different paths to the same coordinates make them effectively different rooms.  It reminds of way back when I had programmer status on an LPMud and experimented with virtual rooms and a maze of exactly this sort of thing.  My biggest contribution to that LPMud would be the ability to stuff corpses into plushies.

And so, that's the end of the problems requiring MD5.  It's an interesting chapter of AoC.  There are definitely better ways to accomplish the same benefits that can be gained from a PRNG without adding an external dependency (or requires writing MD5... which isn't so bad).  We even see it that in this year, on day 13.

⇧ **6** ⇩ (87% upvoted) · 💬 **5** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1qwbxok/2016_day_51417_the_md5_problems/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1qwbxok>

---

**💬 Comments** (6 archived; Reddit counted 5) · Sort by: **Top**

---

**[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Feb 5, 2026, 10:02 UTC

I think moving away from having MD5 puzzles in rotation made AoC more language & system agnostic, which was a great decision.

I enjoyed them, and at some point I'll write my own implementation rather than relying on bcrypt, but it did introduce a bit of an uneven playing field depending on whether the language's standard library had MD5 out of the box or not. I can't even imagine the trouble you'd have as a beginner if you only had OpenSSL available :)

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1qwbxok/2016_day_51417_the_md5_problems/o3oxpuo/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o3oxpuo)</sub>

> **[u/ednl](https://www.reddit.com/user/ednl/)** · Feb 5, 2026, 13:25 UTC
>
> This wasn't a year I did "live" because I didn't know about AoC yet, and to get a solution in reasonable time I used Python, but later when I had some free time I made [my own implementation in C](https://github.com/ednl/adventofcode/blob/main/mymd5.c) :)
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1qwbxok/2016_day_51417_the_md5_problems/o3po10x/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o3po10x)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Feb 5, 2026, 11:42 UTC

Day 17 was tolerable - my m4 solution completed in a couple of minutes. But days 5 and 14 are TOO much of a CPU burner.

Day 5 had you find, on average, 16 more sums than 2015 day 4 (6 hex digits instead of 5). By this point, Eric already had feedback from the 2015 crowd, so I'm surprised he didn't do something smarter like only requiring 4 consecutive zeroes before using the fifth digit as the password position to make the puzzle be more on par with the 2015 version in CPU complexity - which itself was already orders of magnitude more lengthy than the rest of 2015 combined. Where my 2015 m4 solution took more than 30 minutes, my 2016 day 5 took over 4 hours (although tackling it taught me a lot about what can be optimized in m4, and I eventually submitted patches to make GNU m4's eval 10% faster). But I do suspect that when designing the puzzle, Eric just picked a finite number of random seeds that happened to get their final password character at approximately the same number of md5sum calculations.

Day 14 is even worse. Although the target keys are much more frequent (5 consecutive digits anywhere rather than 6 at the front), taking 2016 sums of a sum for the stretching is painfully slow.  The day 5 (and 2015) md5 can actually stop short at step 61 of 64 (because the last three mixes don't change the first 8 hex digits and the input string being hashed is typically less than 16 bytes), at least in languages where you implement your own md5 instead of being able to use a library that calls out to pre-compiled code.  But day 14 requires a full 64-step round to inspect all 32 output hex nibbles. The complexity of tracking a sream of 1000 was a nice new challenge, but I wish it were on top of a lighter weight PRNG. My m4 solution literally runs overnight (upwards of 8 hours) to get a complete solution (even my C solution that I used to get the original stars takes seconds).

Day 17 is the first time you have to hash more than 32 bytes of input, which itself adds complexity to reuse of earlier days' handwritten md5 implementations. But mercifully there are a lot fewer strings to hash.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1qwbxok/2016_day_51417_the_md5_problems/o3p8vcc/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o3p8vcc)</sub>

> **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Feb 5, 2026, 14:30 UTC
>
> Part of what makes the solution in m4 so slow is that the best I could get things down to was one eval() macro per step (64 steps for a full md5 round), where every eval() is taking roughly 180 bytes of input consisting of several numeric strings, some repeated, that eval must convert to binary, then perform the math, then output a string answer once again in decimal.  That back-and-forth conversion between strings and integers is SOO inefficient compared to languages that can directly perform math on in-memory values, and where you can exploit processor features like bit rotations in a single instruction rather than via verbose string processing.  A random line from traced execution:
>
>     m4trace: -64- E(`-271733879+((1732584193+(271733878^-271733879&(-1732584194^271733878))+1970435945+-0x28955b88)<<7|(1732584193+(271733878^-271733879&(-1732584194^271733878))+1970435945+-0x28955b88)>>25&127)') -> `1583061935'
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1qwbxok/2016_day_51417_the_md5_problems/o3pzrdf/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o3pzrdf)</sub>

> **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Feb 5, 2026, 15:12 UTC · edited Feb 5, 2026, 15:42 UTC
>
> >But I do suspect that when designing the puzzle, Eric just tested a bunch of random seeds then filtered it to a finite set that happened to get their final password character at approximately the same number of md5sum calculations.
>
> Update - I can PROVE he did that - [he admitted so](https://www.reddit.com/r/adventofcode/comments/5gk2yv/comment/dasziuf/?utm_source=share&utm_medium=web3x&utm_name=web3xcss&utm_term=1&utm_content=share_button).
>
> Scraping the megathreads from 2015 day 4 and 2016 day 5 for various example seeds that were leaked (before the current insistence on not sharing your inputs, and intentionally partially masked here), I see quite a variation in sums required to reach a part2 answer:
>
> 2015: &#8203;<details><summary>Spoiler</summary>ckczXXXX</details> 3.9 million, &#8203;<details><summary>Spoiler</summary>bgvyXXXX</details>1.0 million, &#8203;<details><summary>Spoiler</summary>yzbqXXXX</details> 9.9 million, &#8203;<details><summary>Spoiler</summary>iwruXXXX</details> 9.9 million
>
> Oops - an order of magnitude difference depending on how lucky or unlucky you were in which input got assigned to you. On the other hand, maneatingape somehow found `cxsaadws` that solves in under 500, if you want to do fast unit testing.  Compared to:
>
> 2016 day 5: &#8203;<details><summary>Spoiler</summary>ugkcXXXX</details> 25.1 million, &#8203;<details><summary>Spoiler</summary>ffykXXXX</details> 26.3 million, &#8203;<details><summary>Spoiler</summary>uqwqXXXX</details> 26.3 million, &#8203;<details><summary>Spoiler</summary>ojvtXXXX</details> 27.6 million, &#8203;<details><summary>Spoiler</summary>wtnhXXXX</details> 27.7 million, &#8203;<details><summary>Spoiler</summary>abbhXXXX</details> 25.6 million, &#8203;<details><summary>Spoiler</summary>cxdnXXXX</details> 25.3 million, &#8203;<details><summary>Spoiler</summary>reyeXXXX</details> 25.0 million
>
> So the inputs are a bit more uniform, but ALL heavier than they were in 2015. On the other hand, if you only go by your own inputs, you can see anywhere from a 2.5x increase to a 27x increase in time spent on your particular inputs year-over-year.  And while testing scraped values, I accidentally learned that the 10-byte prefix seed `day4.input` does not see its first leading 000000 until 99 million hashes (my early code was inconsistent on whether I supplied a filename or expected the input on stdin; and not remembering the difference meant I tested the wrong string - it pays to set up a reliable framework and to document how your code should be run)
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1qwbxok/2016_day_51417_the_md5_problems/o3q7wkh/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o3q7wkh)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Feb 6, 2026, 18:48 UTC

askalski said he was nerd-sniped into doing a [Synacor VM](https://www.reddit.com/r/adventofcode/comments/3vkbzr/solution_day_4_synacor_challenge_vm_bytecode/) implementation of md5. Does that mean I will probably get nerd-sniped into producing an IntCode VM implementation?

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1qwbxok/2016_day_51417_the_md5_problems/o3y5nr4/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o3y5nr4)</sub>
