# \[2015 Day #10\] In Review (Elves Look, Elves Say)

`Other`

Today we see the Elves getting into recreational mathematics with Look-and-Say sequences.  And when it's recreational maths, you can bet John Conway's name will appear (may he rest in peace).  And in this case, we get a link to a short Numberphile interview with him on the topic.

That interview covers the basics, like that these sequences don't have digits bigger than 3, unless the starting number had one (and I doubt anyone's input did, that would make it "special").  It also covers the fact that the sequence ultimately gets made up of parts that don't interact outside themselves (dubbed "elements", and given element names because there's 92 basic ones).  Which proceed to decay in fixed patterns into other elements.  If this puzzle was done now, there would be Lanternfish memes.

The same basic idea applies... the order of the elements doesn't matter (they are self contained), only the size of the "cohort", so each stage you just advance them together to next stage.  You could have stuff outside elements that you need to process, until it generates elements.  My input, though, was just an element to begin with.

However, to initially get the answer I went simple brute force (the video isn't until part 2).  Look at the old, say to the new.   In Perl, I had the classic decision of doing this as a string, or splitting it into an array.  I decided on array (that tends to be my preference).  To get to 40 it's instant (on my old hardware), and only starts slowing down near the end.  I did test the string approach, it started slowing shortly after 40.  So, the values chosen make sense.  And the Easter Egg text on the "50" confirms the aim of keeping the puzzle accessible, which seems to be a key design goal in this year.  I really respect that... I like the option to do better or not.

This is probably my favourite puzzle so far... even if I just did brute force on the day (I tried 50 and it worked so fast, there wasn't time to think or code better).  But this was a puzzle I did rush back to when I had the time.  I was eager to apply my thoughts after watching the video.  It sounded like a fun little thing to do, and it was.

⇧ **1** ⇩ (54% upvoted) · 💬 **4** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1q8vjn0/2015_day_10_in_review_elves_look_elves_say/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1q8vjn0>

---

**💬 Comments** (6 archived; Reddit counted 4) · Sort by: **Top**

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jan 10, 2026, 14:07 UTC

My input was the element Yb. In scouring the megathread, I also saw people with inputs of the elements Bi or Fr, but no mention of any input that was different from just a ten-character element.  Remember, the megathread predated the current insistence on not sharing input - so I don't feel as bad mentioning something that is already out in the open. Also remember that 2015 was the first year, so Eric probably had no idea how many unique puzzles to generate to farm out a pseudorandom input to each player,  so I suspect this particular day had very few distinct inputs.

My original m4 implementation just brute-forced the actual spec - nominally O(n*m) effort, where n is the number of iterations (50) and m is the number of bytes visited (around 7 million for my 50th iteration) - but Conway proved m is approx 1.3<sup>n,</sup> as the origin of Conway's constant. So this is an exponential algorithm O(n * 1.3<sup>n),</sup> and the only reason it completes in 2 minutes in m4 is because n is small.

So at https://www.reddit.com/r/adventofcode/comments/mf0gnx/2015_day_10m4_optimizing_by_matrix_multiplication/ I documented my journey to implement this as just 7 matrix multiplies, cutting runtime to 18 seconds when doing a full 92x92 matrix multiply per iteration. Trading O(n) iterations to O(log n), and O(1.3<sup>n)</sup> work per iteration to O(1) for cases where n doesn't overflow your integer size, is awesome (even though the Big-O notation hides a LOT of work in that constant)!  Of course, if you go bigger to arbitrary size integers your matrix multiply is more likely worse than quadratic but better than cubic rather than constant (https://en.wikipedia.org/wiki/Computational_complexity_of_matrix_multiplication). Year 2017 day 21 can be done similarly with a 102x102 matrix. And of course, lanternfish with a 7x7 matrix. (Eric has reused linear recurrence relationships over the years).

I then further cut my runtime to 80 milliseconds by focusing on sparse vector multiplies - back to O(n) iterations (without the full matrix, I no longer get the O(log n) impact of exponentiation by squaring), but MUCH less work per iteration by focusing only on the non-sparse entries (at most 6 multiplies per row, and many iterations with fewer than the full 92 rows occupied) - better than the 92<sup>3</sup> effort of my naive full-matrix multiply.

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1q8vjn0/2015_day_10_in_review_elves_look_elves_say/nysd8mz/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_nysd8mz)</sub>

> **[u/nnmrts](https://www.reddit.com/user/nnmrts/)** · Jan 10, 2026, 16:59 UTC
>
> I love these super overengineered solutions lol. The only "smart" thing in my solution is perhaps the regex and realizing I had to use `match` instead of `split`:
>
>     const times = 40; // or 50 for part 2
>     
>     const result = Array.from({ length: times })
>     	.reduce(
>     		(previousValue) => {
>     			const runs = [
>     				...previousValue
>     					.match(/(?<number>.)\k<number>*/gv)
>     			];
>     
>     			return runs
>     				.map((run) => `${run.length}${run[0]}`)
>     				.join("");
>     		},
>     		sequence
>     	);
>
> <sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1q8vjn0/2015_day_10_in_review_elves_look_elves_say/nytaurk/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_nytaurk)</sub>

---

**[u/ednl](https://www.reddit.com/user/ednl/)** · Jan 10, 2026, 22:19 UTC

You can use the table at https://en.wikipedia.org/wiki/Look-and-say_sequence#Cosmological_decay to construct a transformation graph which would avoid doing the actual look-and-say work, but I struggle to think of an easy way to memoize the sequence generation. The problem is there are loops and repetitions everywhere, so I think you just have to generate all the elements and add them up. Perhaps a dual keyed cache of element + steps, and limit the number of steps to 10 or so to keep it manageable.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1q8vjn0/2015_day_10_in_review_elves_look_elves_say/nyv4u89/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_nyv4u89)</sub>

> **[u/ednl](https://www.reddit.com/user/ednl/)** · Jan 11, 2026, 02:14 UTC
>
> To bring that back on-topic as a puzzle review: it seemed like a "do-this, do-that" assignment. Not much creativity required to get a solution, only for the implementation. Which can often be enough, but this felt like it deserved more. However, I don't think there was any room; it gets complicated very quickly. So in part 1: apply the look-and-say algorithm which is spelled out for you. Part 2: maybe use that decay table which is also more or less handed to you.
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1q8vjn0/2015_day_10_in_review_elves_look_elves_say/nywde7o/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_nywde7o)</sub>

> **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Mar 4, 2026, 22:12 UTC
>
> Thank you for highlighting this approach; it's come in super useful for me today!
>
> I've set myself a challenge to get a year running on a Raspberry Pi Pico and there's no way I'd have got under the memory requirements generating \~7Mb strings.
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1q8vjn0/2015_day_10_in_review_elves_look_elves_say/o8oarjj/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o8oarjj)</sub>
>
> > **[u/ednl](https://www.reddit.com/user/ednl/)** · Mar 5, 2026, 02:42 UTC
> >
> > Full story: https://www.reddit.com/r/adventofcode/comments/1qaha10/2015_day_10pythonc_look_and_say_from_blowing_up/
> >
> > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1q8vjn0/2015_day_10_in_review_elves_look_elves_say/o8pnf23/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o8pnf23)</sub>
