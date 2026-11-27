# \[2015 Day #11\] In Review (Corporate Policy)

`Other`

Here we're helping Santa get a password.  A very insecure password in many ways.  Someone should show him Correct Horse Battery Staple.

I'd totally forgotten about this one.  We've got simple rules for validity tests, and we want the next two valid ones in lexical order.  A string language like Perl even automatically does this.  And with regex engine powers, simple brute force with it will fly pretty good (mine did like 1.6s on old hardware).  Without regex as a beginner, the rules are simple to write individually.  As for the answers, the 1st was about 250k in, and the second 950k from there (but this could certainly reduced a chunk just by writing your own lexical counter that skips the characters).  So, if they put together code that's only good for 1000/s, it'd be about 20 minutes.  I've submitted solutions from brute forcing scripts that ran longer than that (while working on a better approach).  It's my MO... a bad solution that's simple to write and guaranteed correct is a useful tool for creating tests while you work on better solutions later.  Or if you get bored of the problem, you can hang your hat and walk away.  You got your proof-of-work.

But, with this one, you run the code... and then you see the answer.  If I had to do this in my head and thought about it for a moment... these would be my guesses.  It's a "kick yourself" puzzle.  A reminder that maybe I should think more often.

Because there's a simple pattern to get the pair and run rules handled in 5 characters: `aabcc` (for three consecutive letters).  So if the first 3 characters aren't set up for a pair/run already... you just need to consider what version that pattern occurs next in the last 5, while avoiding i, o, and l.  And when you start thinking that way, you start thinking that there's probably a generator that can jump directly between solutions.  But I already had a solution that ran quick enough, and so wandered and forgot all this one, so I never explored it.

⇧ **0** ⇩ (50% upvoted) · 💬 **7** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1q9qmmy/2015_day_11_in_review_corporate_policy/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1q9qmmy>

---

**💬 Comments** (13 archived; Reddit counted 7) · Sort by: **Top**

---

**[u/The\_Real\_Slim\_Lemon](https://www.reddit.com/user/The_Real_Slim_Lemon/)** · Jan 11, 2026, 05:42 UTC

I couldn’t help myself and no-coded my way through that one, then went back and did it properly with regex - was a fun lil logic puzzle

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1q9qmmy/2015_day_11_in_review_corporate_policy/nyxcit0/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_nyxcit0)</sub>

> **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Jan 11, 2026, 05:45 UTC
>
> Yep, this is definitely one that can be easily done by hand.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1q9qmmy/2015_day_11_in_review_corporate_policy/nyxcw35/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_nyxcw35)</sub>

---

**[u/andrewsredditstuff](https://www.reddit.com/user/andrewsredditstuff/)** · Jan 11, 2026, 05:49 UTC

Can't believe I never saw this at the time (or I did and I forgot).
Looking at my inputs and outputs, it's so obvious - you can even do it mentally without having to involve a computer at all.

And (in my case at least), the live data's actually way easier than the test stuff because it doesn't have any i, o or l in it.

(For what it's worth, I did a pure brute force on a byte array - 500ms for both parts).

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1q9qmmy/2015_day_11_in_review_corporate_policy/nyxdcz4/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_nyxdcz4)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jan 11, 2026, 13:04 UTC

Reading my git history on that one, I see that when I solved it in 2017 in bash, I coded up brute force, but had a copy-paste typo where I mis-handled just z, and ended up with the part 2 answer after 700+k iterations, yet documented what the correct part 1 answer should have been. I don't remember if I actually submitted the wrong answer, but it shows the no-code solution is not too hard to come up with.

Extrapolating further, if Eric tries to keep the level of effort approximately equal for all of his various input files, it is likely that everyone was assigned an input where the first three letters are not a run, the third letter is less than z, the four letter is x, and the fifth letter is less than x. Anything else could make part 1 harder or part 2 easier for some people, when doing brute force incrementing.  At any rate, I didn't see any evidence of counterexamples to my assumption in the megathread, so my m4 solution in 2021 was O(1) code that asserted my assumptions then generated the two strings that match those constraints with no iterations.

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1q9qmmy/2015_day_11_in_review_corporate_policy/nyyrdw5/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_nyyrdw5)</sub>

---

**[u/nnmrts](https://www.reddit.com/user/nnmrts/)** · Jan 11, 2026, 13:47 UTC

I saw this problem and immediately knew I want to solve it in base26, brute forcing. But in hindsight, it's probably even faster to just brute force WITHOUT converting between bases all the time. :D

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1q9qmmy/2015_day_11_in_review_corporate_policy/nyyy16a/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_nyyy16a)</sub>

> **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Jan 12, 2026, 08:00 UTC
>
> Using base26? Isn't that what we all had to do?
>
> Or did you convert the input from base26 to binary/decimal, increment and then convert back???
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1q9qmmy/2015_day_11_in_review_corporate_policy/nz4m673/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_nz4m673)</sub>
>
> > **[u/nnmrts](https://www.reddit.com/user/nnmrts/)** · Jan 15, 2026, 18:37 UTC
> >
> > Yeah, I convert it to decimal to increment; couldn't or was too lazy to come up with a way to increment the base26 string directly (JS).
> >
> > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1q9qmmy/2015_day_11_in_review_corporate_policy/nzrwp5h/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_nzrwp5h)</sub>
> >
> > > **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Jan 15, 2026, 19:52 UTC
> > >
> > > Wow!
> > > Converting to/from base26 is way harder than simply incrementing the last letter, then if it was a z, convert to a and repeat with the letter before...
> > >
> > > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1q9qmmy/2015_day_11_in_review_corporate_policy/nzsddd2/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_nzsddd2)</sub>
> > >
> > > > **[u/nnmrts](https://www.reddit.com/user/nnmrts/)** · Jan 16, 2026, 10:49 UTC
> > > >
> > > > I just felt like "incrementing the last letter" means I have to do another conversion and then a decimal addition anyways:
> > > >
> > > >     const incrementedLetter = String.fromCodePoint(lastLetter.codePointAt(0) + 1))
> > > >
> > > > And the above doesn't even handle overflows (if it was "z" (or actually "{")).
> > > >
> > > > But yeah, still probably less low-level (machine-level? assembly?) operations in total.
> > > >
> > > > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1q9qmmy/2015_day_11_in_review_corporate_policy/nzwdlnj/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_nzwdlnj)</sub>
> > > >
> > > > > **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Jan 16, 2026, 22:11 UTC
> > > > >
> > > > > There's no need to convert the letter to a number, is there? In a language like C(++) or Rust, it is perfectly fine to increment a char or u8. The same goes for Perl which is my "get it running as quickly as possible" standard tool.
> > > > >
> > > > > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1q9qmmy/2015_day_11_in_review_corporate_policy/o004zr7/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o004zr7)</sub>
> > > > >
> > > > > > **[u/nnmrts](https://www.reddit.com/user/nnmrts/)** · Jan 25, 2026, 00:55 UTC
> > > > > >
> > > > > > Welp, I'm writing this half drunk, but from all I know, JS only has string + number = `${string}${number}´. So, statements like "it is perfectly fine to increment a char or u8" probably don't apply to JS, but at least only to the languages you listed.
> > > > > >
> > > > > > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1q9qmmy/2015_day_11_in_review_corporate_policy/o1j69ux/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o1j69ux)</sub>
> > > > > >
> > > > > > > **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Jan 25, 2026, 09:33 UTC
> > > > > > >
> > > > > > > Thanks! You know much more about JS than I do while sober!
> > > > > > >
> > > > > > > In Perl which has a similar confusion about string vs number, I can use substr() on both the left and right side of an assignment:
> > > > > > >
> > > > > > > substr($longstring, $pos,1)++;
> > > > > > >
> > > > > > > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1q9qmmy/2015_day_11_in_review_corporate_policy/o1lb30o/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o1lb30o)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Jan 11, 2026, 22:53 UTC

I did notice the 5-letter pattern, but didn't trust that I could not have any solution which starts even earlier. I tried to use the location of the last modified letter as an indication of where I needed to search, but failed to make that work. In the end I just brute forced it, skipping forward if any of the 3 illegal characters turned up.

Runtime was one of my worst, at almost 3 ms.

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1q9qmmy/2015_day_11_in_review_corporate_policy/nz24bbz/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_nz24bbz)</sub>
