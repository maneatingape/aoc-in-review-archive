# \[2015 Day #16\] In Review (Aunt Sue)

`Other`

Ah, Aunt Sue (one of 500).  I do remember this puzzle, and that I noticed that the "seemingly random set of dogs" had 3 spitz breeds and a 4th I didn't know ("spitz" was one of the words I discovered was not in the original Wordle dictionary... it is now).  So I looked it up... and the image told me immediately it wasn't (it looked very much like a hound).  And so the dog breeds remained sufficiently random to me (without needing to test the dog residue).  And this was very odd, because, I'm actually a cat person.

The task is validating.  You've got stats and you need to find the Sue that conforms to the rules.  And in Smalltalk, I literally used the `#conform:` method... which is the same as a short circuiting AND fold (among other ways this can be done).

There's a later puzzle that's a better version with more variety in the checks (and also occurs on day 4).  Here, with Perl I hardcoded the part 2 exceptions, because there was just two.  But for Smalltalk I did do what I would do with that later problem... I did a dispatch table, a dictionary from the label to a block of code that tests the condition.  It's a nice way to organize and present a collection of rules.

And then I could just do this:

    (mfcsam at: (sue at: idx)) value: (sue at: idx + 1) asNumber

For part one, instead of the `value:` it was just `==`... `value` is how you get a block to execute its code in Smalltalk (here with the following number as the parameter).  And I already had the values hardcoded in the the script because they're given in the problem description not the input file (easy to manipulate into code with the editor).

Details in the description like this was more common early on (now its mostly a different size for the test and input).  And input now for this problem (especially on day 16), would probably have that information in the input file.  It requires a little more parsing, but feels better than having magic numbers in the script and having to remember where they're from.

This would be an attackable problem for a beginner I think.  Parsing is a little bit complicated... but the Sue's are in order so you can actually ignore the first bit (just counting the line number) and make your job a bit easier.  And all lines include exactly three rules to test.  So the input is made to be extra nice.  This is one of the few problems without any example cases.

⇧ **0** ⇩ (40% upvoted) · 💬 **2** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1qe6mry/2015_day_16_in_review_aunt_sue/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1qe6mry>

---

**💬 Comments** (2 archived) · Sort by: **Top**

---

**[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Jan 16, 2026, 10:36 UTC

Looking back at this one, it feels like a perfect exercise for playing around with a bit of SSE. There are only 10 values, and each value fits in the range of a signed byte so the set of values being compared fit comfortably into a 128-bit epi8 packed register.

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1qe6mry/2015_day_16_in_review_aunt_sue/nzwc44x/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_nzwc44x)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jan 16, 2026, 12:29 UTC

If you are bored and want to do a no-code solution, this one is tractable. Just 500 rows; fewer than 1500 comparisons, since you can end early when you find the answer.

And that translates to a very fast solution in code. In fact, I had fun writing an m4 solution with no recursion or conditionals - just a single-pass rewriting of input lines into two assignment expressions that resolve to the answer.

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1qe6mry/2015_day_16_in_review_aunt_sue/nzwqlli/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_nzwqlli)</sub>
