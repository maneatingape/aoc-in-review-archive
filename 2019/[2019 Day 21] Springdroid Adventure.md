# \[2019 Day 21\] In Review (Springdroid Adventure)

`Other`

Today we're apparently flying in the direction of Santa.  But if you're watching the animation on the AoC 2019 page... you'll see that we're actually  going perpendicular to where Santa is.   Anyways, we run into a Kuiper Belt object and need to inspect the hull using a springdroid, which accepts input in springscript as parsed by our Intcode computer.

And so we get to program in another specialized language today.  And that's how I solved it.  And I 've come back and solved a few times over the years, resulting in different solutions.  All by hand... except for when I reverse engineered it.

In looking at the problem now, I first worked out another solution for each part.  And then I ran the various solutions through my command line Intcode runner to dump stats on them (I found two that were actually the same).  My new solution for part 1 ended up being the shortest length by 1 character (43 characters... it uses two ORs), but runs slightly slower than the best (23759 instructions to 23304).  My new solution to part 2 ended up being the most efficient one I have (at 445599 instructions to the previous best of 457370... one of those takes a whopping 821844 instructions, it is 14 lines which is one short of the max allowed).

My best for part 2 is: 

>  
&#8203;<details><summary>Spoiler</summary>NOT H T </details>  
&#8203;<details><summary>Spoiler</summary>OR C T </details>  
&#8203;<details><summary>Spoiler</summary>AND B T </details>  
&#8203;<details><summary>Spoiler</summary>AND A T </details>  
&#8203;<details><summary>Spoiler</summary>NOT T J </details>  
&#8203;<details><summary>Spoiler</summary>AND D J </details>  
&#8203;<details><summary>Spoiler</summary>RUN</details>

The second best is almost exactly the same, but it only uses the J register (never T).  Apparently, if you want to bum springscript, you should use T over J when possible.

Reverse engineering this one wasn't that hard (and there's sample code now so its now trivial if you use that).  There's a clear data block in the middle that looks like 8-bits mapping out in binary holes for the test cases.  There's a few at the start beginning with 255 and ending with a delimiting 0 which are the tests for part 1.  The 255 test isn't just a solid floor... all the tests involve a hole in the 9th-bit, so it's the test you see drawn in the example of jumping into the first hole.  Part 2 includes part 1 and the remaining values.

The scoring is classic video game scoring... you get points when you're jumping and over a thing (ie a hole is under the player).  The base points for it are based on the bit the 0 is in.  Since we're going left-to-right, they count up from the high bit (bit 9) starting at 10.  The sum of all the zero locations then gets multiplied by the address of the test and test value itself.  Which means that different orders of tests produce different scores.

Something that's important because part 2 appears to test every pattern with gaps of no more than 3 (our jump distance).  Outputting all the values in the table in binary and sorting them makes this clear (it got the binary count look, only skipping numbers with holes too big).  So we have a situation in that all the inputs are needing to do the exact same cases (just in a different order).  And the "solution" really feels like it's the springscript code, but the "proof of work" for that is calculated differently for everybody.  There are problems that come close to this, but never quite this much on the nose about the nature of what's submitted compared to the solving.  It's a philosophical difference, that this problem really make me feel.

Maybe that's just because I've never written code to generate solutions for this.  That could just be writing a systematic search for scripts that handle all situations.  Or you could write a genetic algorithm to refine scripts until one works.  

Maybe it's also the levels of indirection that give that feeling... normally a "solution" is unique code you write, that will produce the same answer as other people's to a given input.  Here the solution is the unique stuff you do (hand or code) to get springscript (still somewhat unique), that your Intcode machine verifies, to produce a proof of work, that the website validates.

⇧ **2** ⇩ (100% upvoted) · 💬 **4** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1tjhepp/2019_day_21_in_review_springdroid_adventure/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1tjhepp>

---

**💬 Comments** (5 archived; Reddit counted 4) · Sort by: **Top**

---

**[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · May 21, 2026, 13:39 UTC

>Or you could write a genetic algorithm to refine scripts until one works.

I did actually [write a GA to solve this one](https://www.reddit.com/r/adventofcode/comments/1kvshdx/comment/mvo0e75/) last year. I keep meaning to write it up, but it really needs a good visualisation to go with it and I've never had the time.

The short version of a write-up is that this puzzle doesn't appear to be well suited to a GA solution. I did get valid solutions generated, but that appeared to be more by luck of the roll than by judgement. The main issue is that if you take all combinations of jump obstacles as your evaluation set and use the number of cases passed as your fitness function, there's not enough granularity in the results to identify the best candidates for the next round.

It's relatively easy for randomly generated robots to start scoring highly in terms of combinations passed, and you tend to get big, fixed jumps in the number of cases passes. I was ending up with entire populations stuck on like \~80% pass rates (I forget the exact numbers) and there's no small improvements that get you to like \~82% or some other increment. You either jump all the way to 95% and then potentially another jump to 100% once you've found a solution, but there's no half-way house.

As a result I would end up with 'junk DNA' spreading through the population; scripts would grow with duplicate instructions that were effectively no-ops, and wouldn't get penalised in terms of results. Adding in penalty scores to prefer shorter scripts did reduce the junk DNA, but then it also stopped valid solutions being reached.

The approach I had most success with was summoning extinction level events. If you don't get an answer within N generations, wipe out the entire population and start again. That more reliably got me an answer within a few minutes, but it was still very, very sensitive to initial conditions. Change population sizes and you'd go from a solution in a few minutes to not finding anything after 30 minutes.

Perhaps someone with more experience actually tuning a GA would have more success, but at least I found it a fun learning exercise and gave me a proper hands-on feel for how sensitive GA's can be to tuning parameters.

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tjhepp/2019_day_21_in_review_springdroid_adventure/on20iqf/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_on20iqf)</sub>

> **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · May 22, 2026, 11:47 UTC
>
> Maybe you'd get better results with an incremental approach, where the tests are done in a set order, and the fitness is how far through that list they got before a failure.  That way the population is just focused on getting the same small improvement.
>
> What the order should be is a question.  One thing that might dynamically build an order (because some tests are similar and likely to get passed together) is to test the best candidate of a generation against all of the tests and move the later successes up before the failure.
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tjhepp/2019_day_21_in_review_springdroid_adventure/on8a9a1/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_on8a9a1)</sub>

> **[u/awkward\_snackv2](https://www.reddit.com/user/awkward_snackv2/)** · Jun 2, 2026, 09:29 UTC
>
> that is the classic trap with these puzzles. you spend ten hours building a complex heuristic solver just to realize the solution space is small enough that a brute force script would have finished in minutes. i respect the hustle though. sometimes the fun is just seeing if the overengineered approach actually catches.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tjhepp/2019_day_21_in_review_springdroid_adventure/opab6v8/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_opab6v8)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · May 21, 2026, 22:19 UTC

This one I was happy just to be able to create working scripts for both parts, they used 7 vs 11 instructions and ran in 10+ milliseconds.

I do recall staring at the output ascii graphics, hitting successive holes as I tinkered with the code, until getting the greater than byte-sized return. :-)

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tjhepp/2019_day_21_in_review_springdroid_adventure/on5473s/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_on5473s)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · May 21, 2026, 11:44 UTC

This is one of the slower black box days. Every line of springdroid saved makes it faster (repeating a 6-line script over 150+ patterns is 50k fewer instructions emulated than a 7-line script). But like you mention, there are also minor speedups by which branch of an if-chain matches first as you play with the variations of possible 6-line scripts. I saw reddit posts that exhaustively tested all possible shortest scripts - several options for part 1 in four lines + WALK, and part 2 in six lines + RUN.

This was the second puzzle where the lengthy runtime annoyed me enough to reverse engineer the scoring system and solve with 0 lines of intcode actually executed (day 25 was my first). But I did enjoy writing the springscript - my script was hand-written. I saw no point in writing code to generate the script, since any working script for one input is automatically working for all other scripts, given that the inputs differ on only the permutation of the hole patterns (plus the usual randomness on add/mul for set and jt/jf for unconditional jumps)

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tjhepp/2019_day_21_in_review_springdroid_adventure/on1fm76/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_on1fm76)</sub>
