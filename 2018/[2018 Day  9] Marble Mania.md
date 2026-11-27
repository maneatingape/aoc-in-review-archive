# \[2018 Day 9\] In Review (Marble Mania)

`Other`

While we wait for the system to initialize, we get introduced to an Elven marble game.  And so we get 2018's "Josephus" type problem.

And this is the first one where I actually used a doubly linked ring... there really wasn't a point to it in the earlier ones, with simple ways to calculate the sequences, and the fact that you're always going forwards (so backwards is unneeded).  So if I was going to do a ring, I could just do a simple array of ints, where the values are the next index (and the index is the data value).  Rather than using formal structs and references/pointers.  And a big statically declared array is sometimes better than a lot of dynamic memory allocations... it's certainly simpler.

But in this one, we have found reverse, I didn't really see anything obvious about the sequence, and it was the first year I was doing AoC... a lot of my Perl code here was deliberately written to be like C-code, but taking advantage of Perl for things like I/O, regex, and hashes.  I often will use Perl to prototype things for other languages (the "more than one way to do it", means that you can write code in the style of many languages).  And so I did do this in Perl first (`my $marb = [$i, $curr, $curr->[NEXT]];` to alloc a marble, then I just link the ring to it), and also transcoded that to C because it was practically the same (only references became pointers, and the struct was an array).  And C has no problem doing it quickly, even if Perl takes about 8 seconds on old hardware.

It was nice to do one of these as a proper ring structure for a change.

⇧ **2** ⇩ (67% upvoted) · 💬 **4** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1sgie4x/2018_day_9_in_review_marble_mania/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1sgie4x>

---

**💬 Comments** (5 archived; Reddit counted 4) · Sort by: **Top**

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Apr 9, 2026, 10:24 UTC

This one is a memory burner no matter how you solve it. But maneatingape made some interesting observations - you can store this in a vector that only grows in one direction by tracking two pointers after a hard-coded seed of the first round of 23 moves. For every 23 new marbles, the tail pointer advances 16 (23-7) while the head advances by 37 (18 moves that alternate between pulling from the tail and inserting a new value, and only one marble added among moves 19-23). With this compression, you only have to compute about 44% (16/37) of the marbles using a fully-unrolled advance-by-23 primitive - and an array rather than linked list becomes the most memory-efficient and localized structure. You DO have to store a number of marbles proportional to you end count, though, since there is no obvious closed form solution for how the contents at the tail change.

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1sgie4x/2018_day_9_in_review_marble_mania/of5u1kh/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_of5u1kh)</sub>

> **[u/ednl](https://www.reddit.com/user/ednl/)** · Apr 9, 2026, 11:54 UTC
>
> I made this in C. I must have seen it from the Ape because I don't recall coming up with this myself and you'd think one would. Went from 24 ms with a naive linked list (an actual linked list, no arrays) to 3.2 ms, or 2.8 ms with input values as defines instead of variables, a version I removed to not reveal my input file.
>
> https://github.com/ednl/adventofcode/blob/main/2018/09alt.c
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1sgie4x/2018_day_9_in_review_marble_mania/of674pr/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_of674pr)</sub>

> **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Jul 3, 2026, 22:21 UTC
>
> I have finally got on to this one with the porting effort, and I'm please to report that it's just (and only just!) possible on a microcontroller. I had to break out the [Pimoroni Pico Plus 2](https://shop.pimoroni.com/products/pimoroni-pico-plus-2) in order to use the 8Mb PSRAM to do it, but it's correctly solving my input.
>
> I used [u/maneatingape](https://www.reddit.com/user/maneatingape/)'s approach of growing an array in-place, with the head moving two slots and the tail moving one slot per regular update, but with two key changes:
>
> * I wrap the head round to the beginning at the \~8Mb mark and start using the space left over by the moving tail. You can continue with this until you catch up with the tail after \~3M marbles, and then drain from the tail to the head to pick up the rest.
> * I pack the marble values into 3 bytes.
>
> This approach tops out at 7,082,041 marbles, so I suspect there are some inputs that can't be solved using the PSRAM alone (although you could dig into some of the 500+kb RAM by adding a layer of indirection on the array addressing), but my input scrapes in a few thousand under the upper limit. It was a close call whether I needed to go silly and do a 23-bit packing for the marble values!
>
> Takes \~2.3s when overclocked to 300MHz, compared to \~3.5s at regular 150MHz, so I think the bulk of that time is the 133MHz PSRAM access speed.
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1sgie4x/2018_day_9_in_review_marble_mania/ovehqqx/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ovehqqx)</sub>

---

**[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Apr 9, 2026, 07:39 UTC

I'm going to be in trouble fitting this one onto a microcontroller if I can't cobble together a sequence of some sort. I can just about fit part 1 onto a RP2350 if I pack the next and prev into 3 bytes each, but not a chance for part 2.

Time to get my thinking cap on!

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1sgie4x/2018_day_9_in_review_marble_mania/of5bdqg/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_of5bdqg)</sub>

> **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Apr 9, 2026, 09:01 UTC
>
> Thinking out loud: it seems like the number of players can be ignored. What matters is the sequence of marble values being removed from the set; if you can generate that then doing a round-robin distribution to N players should be easy.
>
> Plotting the values of the first few hundred marbles removed as a graph it looks like there's *some* sort of structure, but the lower bound is a bit loose in a way that looks semi-random. OEIS can't find a match for the sequence, so that doesn't bode well.
>
> Looking at the non-maths route I could always store the marbles as an array of ranges, which would help compact things a bit. My input for part 1 is of the order of \~70k, which means a maximum of \~3k ranges to store. Still way too big to get x100 onto a RP2040 though - not unless we end up with a lot of empty ranges.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1sgie4x/2018_day_9_in_review_marble_mania/of5kex8/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_of5kex8)</sub>
