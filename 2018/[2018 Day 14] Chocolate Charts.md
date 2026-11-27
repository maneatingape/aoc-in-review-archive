# \[2018 Day 14\] In Review (Chocolate Charts)

`Other`

Today we work on perfecting the recipe for the hot chocolate.  Which oddly enough involved generating a sequence of numbers.

And for this one, I fell back on Perl's string handling capability.  I stored the sequence as a string, pulled the two digits out, summed them, and concatenated the result.  For part 1, it wants the ten digits about a half million in... which doesn't take long at all.

For part 2, we need to find the first occurrence of the input in the sequence... going the other way, as the examples try to show (9 -> 51589... is now 51589 -> 9, etc).  The description might be very in-universe, but the examples really helped clear things up for me.

This requires generating over 20 million digits for my input.  But the only really particularly special thing I did to speed things up was to not check every iteration.  Perl can very quickly generate a million digits of this string.  And quickly search a string for a 6 character needle.  But generating and checking every time, adds up (even if it is only checking 1 or 2 positions).  So I just waited until I had another million digits before checking... using `index`, because, like string searches in a lot of languages, it has the ability to start the search at a position (so I never double checked anything).  And so, I could brute force this in about 8 seconds on old hardware.  Which I considered fine... without cracking the the sequence somehow, it's going to be hard to beat Perl's internally compiled string search with an interpreted checker.

⇧ **1** ⇩ (67% upvoted) · 💬 **9** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1sl3t92/2018_day_14_in_review_chocolate_charts/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1sl3t92>

---

**💬 Comments** (11 archived; Reddit counted 9) · Sort by: **Top**

---

**[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Apr 14, 2026, 10:13 UTC

I think this is another one where I'm going to have to use the 8Mb PSRAM in the Pico Plus 2.

I checked the overall sequence with OEIS, no hits. I checked the sequence of indices that each elf was reading from, no hits on that either.

For my part 2, the elves read from a total of \~4.1M unique indices, the bytes of which would fit in PSRAM, but without a clear pattern on the indexing that doesn't help all that much.

I think the best I'm going to be able to do is bit-pack the array into digit triples that take 10 bits each. Using the full 8Mb PSRAM I can store \~20.1M digits, which is just shy of my puzzle answer so I'll need to split the storage into a \~300-400Kb 'fast' block in RAM for the working end of the sequence; flushing out to a bigger 'slow' block periodically.

I compressed the whole \~21Mb sequence into a zip file and it came out at \~8.3Mb, which I'm taking as an indication that the 10-bit triple approach is getting close to the optimum.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1sl3t92/2018_day_14_in_review_chocolate_charts/og3s8pc/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_og3s8pc)</sub>

> **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Apr 14, 2026, 10:52 UTC
>
> You are on to the trick askalski documented - store only those 4.1M bytes for use after special-casing the first few iterations at wraparound. If you search output matches as you go, you can then discard bytes that are not in the visited indices, rather than having to futz around with compression of the overall output sequence. [Here's](https://repo.or.cz/aoc_eblake.git/blob/HEAD:/2018/day14c.c) my C solution that only allocates an oversized 5M array, if it helps inspire you.
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1sl3t92/2018_day_14_in_review_chocolate_charts/og3xbny/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_og3xbny)</sub>
>
> > **[u/ednl](https://www.reddit.com/user/ednl/)** · Apr 14, 2026, 12:24 UTC
> >
> > Cool storage optimisation! It is slower than my naive version with statically allocated 20 MB: about 85 ms vs. 69 ms. I check every digit if it starts a match or extends a running one, that could probably be done smarter.
> >
> > https://github.com/ednl/adventofcode/blob/main/2018/14.c
> >
> > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1sl3t92/2018_day_14_in_review_chocolate_charts/og4bm5e/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_og4bm5e)</sub>
>
> > **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Apr 14, 2026, 12:31 UTC
> >
> > I had seen your other reply (good memory btw!) so I had already started thinking about how to use that to compress down the part of the sequence I'm storing.
> >
> > I'd assumed that because there was no closed-form way to map from uncompressed to compressed indices then I wouldn't be able to make use of the unique indices, but of course storing index deltas and maintaining a read-head position for each elf is the answer to that. I'd discarded the idea of storing the list with deltas a bit too quickly because I assumed that there would be loads of overhead manipulating the list; knowing that it's a fixed access pattern relatively early gets rid of that worry.
> >
> > Thank you for sharing your solution! I'm going to avoid the temptation of looking at it until I've got my own working version, but knowing that it's possible is at least half of the battle.
> >
> > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1sl3t92/2018_day_14_in_review_chocolate_charts/og4cul8/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_og4cul8)</sub>
>
> > **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Apr 14, 2026, 13:24 UTC
> >
> > For simplicity in the main() function, my C code stores both a recipe number and the offset to the next array entry per byte.  However, other than the first 15 entries of the array, the offset to the next entry is the constant 1.  The alternative is to add a bit more special-casing to the code to handle when an elf is visiting index 0-22 and jumping by non-uniform deltas (what askalski calls the premix array), vs. the main array storing only recipes and no deltas at all.  And then you can get even more compression for the list of visited recipes in the hot loop: it is not hard to store 9 recipes per 4 bytes (since 2<sup>30</sup> \> 10<sup>9</sup>), at which point I think the puzzle can be solved in less than 2 megabytes of space.
> >
> > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1sl3t92/2018_day_14_in_review_chocolate_charts/og4mutp/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_og4mutp)</sub>
>
> > **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Apr 14, 2026, 15:40 UTC
> >
> > Managed to iterate to a working [\[proof of concept\]](https://topaz.github.io/paste/#XQAAAQBzBAAAAAAAAAAEnctTpUH7z0FljJhoHNclv+5TY2JCPdAMMotS0eBYa/CKJvpkiAkCZZZzm/booczT7vjiGdW8+g1I/n2LDVi9llPPyR+kCvnOWz09v4FDWPA1KsO4BIEz75NaF+0wCDmHwteRP4hkdarVZH+NEfg+Xw63xcHSBcXA2eAW857ahjqr4/HLf/8Dmqr+1ohsvBZXgQs7/A5KQjC+LdEKgzc0OJNPiJniPxyJ6bReFGDXdsuHaVN8PlffmgpL38jY2ox/WSONSUvF9JJx8rb7G7e4gevwGvp08epMIFsMh1R6sJDmU0denIcSi+N7if3udIHxfIm0hogiEM0qQ75ZLdlLDNZ9LtQUy4rP1Qi9h+JgWgmfiO3DmsDthZ67mz5NRX/RGbjupF//IQiw9qhBh/S/ImZTZiDufLP3hK0clKt71YI5KyqQphNh9Pkmn1j4Cwp5R7PJwek68bXU27obdr52fns+ySmKi1IdTLKheQ7ztWXosv9NhgR0VwdgszB6/HhcotrbKbVcZgNCcDMe/JT6hIl3bfM9T8xGdDYeFvHeL+R70YCOx26RTR2u9Mjp2Iv/Xoi5AA==) for the storage that only needs \~4.3Mb, thank you for flagging up this as a workable approach! I'll not be setting any speed records, but as you say at least I won't have to futz around compressing the whole sequence with a gnarly split-memory solution.
> >
> > It'll need an external ring buffer to keep around the last 6 digits, but that's easily done.
> >
> > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1sl3t92/2018_day_14_in_review_chocolate_charts/og5fvvd/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_og5fvvd)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Apr 14, 2026, 10:33 UTC

Based on megathread scraping, part 1 alone has a runtime that is very much input-dependent. It looks like if you exclude the examples, all targets are 6 digits long. Mine started with 0 (in fact, making it trickier to make sure I parsed it as a decimal rather than octal offset), which completes an order of magnitude faster than an input starting with 9.  But part 2 appears to have everyone's answer around 20 million, so this one is a CPU/memory burner for everyone.

I did get a speedup by only checking for a match when generating the last digit of the goal, rather than on every digit generated. But it looks like every goal ends in a 1, which happens to be the most common digit (thanks to its appearance in all 2-digit sums), so that speedup is not as pronounced as it would have been for a goal ending in a less frequent digit.

[/u/askalski](https://www.reddit.com/user/askalski/) has a [great writeup](https://www.reddit.com/r/adventofcode/comments/a6wpwa/2018_day_14_breaking_the_1_billion_recipes_per/) on how to solve this faster by focusing on only the output digits that will be reused for recipes. In short, ALL 10 wraparound values quickly coalesce into visiting the same trail through the known recipes after 23 entries, at which point you can store just the visited offsets with sequential reads until nearing another wraparound, and then further speed up that hot loop with SIMD or other code unrolling tricks. Writes are still non-sequential, but an array pre-filled with 1s requires less writing effort.

I don't remember if I came up with that idea myself or if I was influenced by askalski, but I also had a [writeup](https://www.reddit.com/r/adventofcode/comments/myfz96/2018_day_14m4_reduced_memory_solution/) about how storing only the visited recipes reduced my m4 solution from needing 20 million macros to instead needing only 4 million, thereby cutting my runtime from 4 minutes down to 1.  I'd still like to try and optimize this further (it's my only solution in 2018 that takes more than a minute), but I'm not sure what else I can squeeze out.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1sl3t92/2018_day_14_in_review_chocolate_charts/og3utdb/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_og3utdb)</sub>

> **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Apr 21, 2026, 03:13 UTC
>
> I'm stoked - today I got my m4 runtime for day 14 down to 27s (previously was at 70s before this month).  The trick was to use only 430k macros holding 10 digits each, rather than 4.3M macros holding one digit each.  Although [my latest code](https://repo.or.cz/aoc_eblake.git/commitdiff/c29ab245a43f7b033b8c1d184ba83f82666eddc2) is now noticeably harder to read, the denser packing means much less time writing macros and looking them back up, even though I still have to churn through 20 million steps of checking one recipe at a time when deciding what to append to the packed array (ie. m4 doesn't make SIMD speedups easy).
>
> I picked a packing factor of 10 rather than 9 for m4 since I'm storing as strings (in fact, I could probably go as high as a packing factor of 20 before I run out of useful characters to pass to translit for extracting from the strings; there's also a tradeoff factor where I would need 1200 macros rather than 300 for managing all possible elf offsets when doubling array density).  Meanwhile, I am now convinced that a C solution packing 9 recipes every 4 bytes for less than 2 megabytes storage needed for a solution is viable (even though such a solution is necessarily slower due to frequent conversion from binary to decimal to get at the digits packed that tightly, compared to a more efficient solution with 8 recipes every 4 bytes).
>
> And today I found (another) bug in BSD m4 - I got it to segfault when attempting to do substr(2000\_byte\_string, -18000, 10), rather than my expected behavior of gracefully expanding to nothing when the string boundaries are obviously out of bounds.
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1sl3t92/2018_day_14_in_review_chocolate_charts/ohdok25/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ohdok25)</sub>

> **[u/Prolapsecumslut20](https://www.reddit.com/user/Prolapsecumslut20/)** · May 31, 2026, 17:08 UTC
>
> using a fixed size array instead of a string or dynamic list is the only way to keep this from turning into a total slog. once you stop reallocating memory and letting the garbage collector take the wheel it just flies. hitting 20 million operations in perl with string concatenation is brave but that is exactly why your runtime feels like a burner. move to an integer array and you will see part two finish in under a second.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1sl3t92/2018_day_14_in_review_chocolate_charts/ooz33r5/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ooz33r5)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Apr 15, 2026, 07:27 UTC

My Rust solution was quite "by the book", only taking the shortcut of only checking the last digit before doing a full match check. I pre-allocated 10MB for the recipies array to avoid costly reallocations at runtime.

Runtime around 100+ ms on the Surface, so somewhere below 100 on my regular PC, but not quite as fast as what I see in the other comments here.

Most noteworthy: This was probably the first time I ever used a lamba for code that I needed to employ in a couple of places. In the old days that would have been a C #define macro!

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1sl3t92/2018_day_14_in_review_chocolate_charts/ogab1x2/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ogab1x2)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Apr 15, 2026, 13:13 UTC

In my current code I'm special-casing patterns that ends in 1, since those can match two ways, from what I've read here this seems to be true for all of us. I've considered loading the pattern as a u64 and compare that with the running digit list using a 6-byte mask, but it might be faster to employ Boyer-Moore?

When the last digit does not match, we can use the actual digit to skip the next table\[digit\] comparisons. I would combine this with a tight loop which blindly generates the next M digits, before using BM to check for any match inside that part of the output. Since the alphabet consists of just 10 digits, the skip table could also be encoded in a 40-bit constant, so lookup via shift & mask instead of memory access.

This approach also gets rid of the need to special-case patterns ending in 1, or sums that generate two digits.

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1sl3t92/2018_day_14_in_review_chocolate_charts/ogbm0u5/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ogbm0u5)</sub>
