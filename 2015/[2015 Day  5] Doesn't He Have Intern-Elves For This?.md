# \[2015 Day #5\] In Review

`Other`

Today we find that Santa has a compulsion for naughty or nice that pertains even to abstract like random strings.  That's some level of OCPD.

This is one of those puzzles that script programmers with some regex experience are just going to rattle off in under a minute.  For beginners, it's a good opportunity to learn some regex.  All five patterns described require a regular expression short enough that it's actually readable (and cover a good assortment of basic regex things, up to referencing captures).  You can just combine as a pipeline of `grep`s on the command line into `wc`.  Or AND things together in a script.

Of course, if you don't have access to regex (or don't want to use it) that complicates things.  For my `dc` solution to these, that involved building a simple state machine (and I enjoy state machines).  Stream over the input one character at a time, updating state information as you go.  All rules in one pass easily.  Part of the state is clearly the previous character, and an interesting thing to note is that the difference of `current - previous` is 1 for all the naughty pairs, and 0 for any double.

It's also a pain to do branching in `dc`, and you don't have Boolean operators like AND.  So it encourages using arithmetic to solve problems (AND is multiplication, etc).  For things like the vowels of the "naughty" pairs in part 1, bit tables in magic numbers simplify things a lot.  Part 2 was actually not as interesting (regex-wise, it extends on the ideas of part 1).  But for part 1, I found it quite beautiful because of the overlaps... 2 want a bit table, 2 want the difference.  It's not the sort of thing I thought about when doing a quick regex solution first (I had noticed the naughty string characters where 1 apart... but only because that made entering them easier).

This is a good simple puzzle for beginners to learn/practice regex.  When I think about the early puzzles in the year, I'm typically looking at them as for beginners to give them some tools to prepare them for the middle puzzles.  A beginner programmer might not be ready to finish an entire year, but good early puzzles can help them participate longer.

⇧ **4** ⇩ (70% upvoted) · 💬 **5** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1q4crba/2015_day_5_in_review/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1q4crba>

---

**💬 Comments** (6 archived; Reddit counted 5) · Sort by: **Top**

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Jan 6, 2026, 15:58 UTC

I used a dead simple char-by-char traversal of the input for Part1, then another iteration for Part2. The code could probably be 20-30% faster by combining them  into a single run which returns both results?

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1q4crba/2015_day_5_in_review/ny0y647/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ny0y647)</sub>

> **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Jan 7, 2026, 11:31 UTC
>
> I wrote the code to test this, and it turns out that it is significantly faster to have separate algorithms, because this allows early exits as soon as it is clear that a string is naughty!
>
> Using Rust, with a character type lookup table, my code ran in 40.9 us, while the combined function needed over 100 us.
>
> Even without checking the compiler-generated asm, this proves that rustc did not convert the vowel + bad character match lists into a lookup table!
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1q4crba/2015_day_5_in_review/ny6l389/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ny6l389)</sub>

---

**[u/nnmrts](https://www.reddit.com/user/nnmrts/)** · Jan 5, 2026, 17:07 UTC

Am I allowed to share my regex solutions here? Part 1 is a monster but somehow part 2 is a really neat smol regex boi.

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1q4crba/2015_day_5_in_review/nxuib0j/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_nxuib0j)</sub>

> **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Jan 5, 2026, 17:34 UTC
>
> It should be fine.  I don't want these to compete with Megathreads, becoming some sort of second-chance Megathread.  If that's going to be a thing, it should be an official thing.
>
> But I have said that, discussion or algorithms and approaches and linking to code is certainly fine.  But with something like a one-liner regex (even a long one... I'm taking that you did the all-in-one), linking is a bit overkill just to show part off.  So, if you want to discuss and show what you did, go ahead.  I just don't want things to get out of hand and get comments which are  100s of lines of code.  There's other ways to present that.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1q4crba/2015_day_5_in_review/nxuo185/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_nxuo185)</sub>
>
> > **[u/nnmrts](https://www.reddit.com/user/nnmrts/)** · Jan 6, 2026, 07:30 UTC
> >
> > Don't worry, it's both "one liners", I just felt too lazy to improve this (part 1):
> >
> > ```
> > /^(?:a(?!b)|(?<!a)b|c(?!d)|(?<!c)d|[e-or-wz]|p(?!q)|(?<!p)q|x(?!y)|(?<!x)y)*?(?=(?:(?:a(?!b)|(?<!a)b|c(?!d)|(?<!c)d|[e-or-wz]|p(?!q)|(?<!p)q|x(?!y)|(?<!x)y)*?[aeiou](?:a(?!b)|(?<!a)b|c(?!d)|(?<!c)d|[e-or-wz]|p(?!q)|(?<!p)q|x(?!y)|(?<!x)y)*?){3})(?=(?:a(?!b)|(?<!a)b|c(?!d)|(?<!c)d|[e-or-wz]|p(?!q)|(?<!p)q|x(?!y)|(?<!x)y)*?(?<first>[a-z])\k<first>)(?:a(?!b)|(?<!a)b|c(?!d)|(?<!c)d|[e-or-wz]|p(?!q)|(?<!p)q|x(?!y)|(?<!x)y)+$/gmv
> > ```
> >
> > This is only that long because of the one negative condition "does not contain the strings ab, cd, pq, or xy". Without that, the expression would look like this:
> >
> > ```
> > /^.*?(?=(?:.*?[aeiou].*?){3})(?=.*?(?<first>[a-z])\k<first>).+$/gmv
> > ```
> >
> > And then I just lazily replaced every `.` with this unwieldy (unsorted here) `(?:[e-or-wz]|a(?!b)|(?<!a)b|c(?!d)|(?<!c)d|p(?!q)|(?<!p)q|x(?!y)|(?<!x)y)` part, which basically just says "every letter except for a, b, c, d, p, q, x or y (`[e-or-wz]`), OR a not followed by b (`a(?!b)`) OR b not preceded by a (`(?<!a)b`) OR c not followed by d (`c(?!d)`) and so on so forth. I'm a 100% sure there is a smarter way to do this, and I'm happy to see any.
> >
> > ---
> >
> > But I'm proud of my part 2 solution:
> >
> > ```
> > /^.*?(?=.*?(?<first>[a-z])[a-z]\k<first>)(?=.*?(?<pair>[a-z]{2}).*?\k<pair>).+$/gmv
> > ```
> >
> > Some years ago on some random stack overflow post I learned about this "trick" to combine positive and negative lookaheads (and sadly lookbehinds for the part 1) to test for positive and negative conditions across a whole line.
> >
> > Even though it's a bit unintuitive, but since lookaheads only, well, look ahead and don't take "space" away from a match, something like `^.*(?=.*a.*).*(?=.*b.*).*$` matches BOTH "ab" and "ba" AND also any other string that has at least one a and one b in it. It takes away the "struggle of order" one usually encounters - without lookaheads this previous expression, I think, would need to look like this: `^.*a.*b.*|.*b.*a.*$`, introducing an `|` for both orders, which might look simple enough for two different orders but if you have 3+ then just listing all the conditions with lookaheads stays linear vs. listing all the permutations which is exponential (?).
> >
> > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1q4crba/2015_day_5_in_review/nxyxo4u/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_nxyxo4u)</sub>
> >
> > > **[u/AutoModerator](https://www.reddit.com/user/AutoModerator/)** `MOD` · Jan 6, 2026, 07:30 UTC
> > >
> > > AutoModerator has detected [fenced code block](https://www.reddit.com/r/adventofcode/wiki/faqs/code_formatting/fenced_code_blocks) (&#96;&#96;&#96;) syntax which only works on new.reddit.
> > >
> > > Please review our wiki article on [code formatting](https://www.reddit.com/r/adventofcode/wiki/faqs/code_formatting) then edit your post to use the [four-spaces Markdown syntax](https://www.reddit.com/r/adventofcode/wiki/faqs/code_formatting/code_blocks) instead.
> > >
> > > ***
> > >
> > >
> > > *I am a bot, and this action was performed automatically. Please [contact the moderators of this subreddit](/message/compose/?to=/r/adventofcode) if you have any questions or concerns.*
> > >
> > > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1q4crba/2015_day_5_in_review/nxyxo5q/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_nxyxo5q)</sub>
