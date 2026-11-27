# \[2015 Day #8\] In Review

`Other`

Today we find that space on Santa's sleigh is so tight he worries about space taken up by escaping characters in strings.  Apparently memory on sleighs isn't cheap.

For part 1 of this one... Hello, Bobby Tables!  What's the length of the evaluated string?  With Perl, just `eval` it.  For Smalltalk I did the processing.  Not so exciting that I feel missed anything with `eval` in Perl.  It's just figuring out how many characters are skipped when you get to a `\`.

The processing to escape a string (part 2) is actually an easier task.  It's only the string delimiter and the escape character itself that need escaping (there's no need to think of `\x`, so don't).  You just need to get a count those (remembering that the string also needs its own quotes).  I got another use out of Perl's `=()=`.

This problem is good for beginners.  The description provides a little lesson on escaping characters in strings, and the processing is easy (even if they haven't learned the secrets of Bobby Tables yet).  It's a break day for anyone else.

⇧ **0** ⇩ (50% upvoted) · 💬 **5** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1q731xp/2015_day_8_in_review/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1q731xp>

---

**💬 Comments** (8 archived; Reddit counted 5) · Sort by: **Top**

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jan 8, 2026, 15:42 UTC

It is also easy to solve with regex while avoiding `eval` ; I had fun coming up with sed|wc one-liners:

    $ sed -E 's/^[^\]*/./;s/\\(x..|[\"])[^\]*/\1/g' < day8.input | wc -c
    $ sed -E 's/^[^\"]*/./;s/[\"][^\"]*/./g' < day8.input | wc -c

And I agree that part 2 is easier than part 1.  In POSIX m4, there are no string escape characters (so eval is out) or regex, but there is translit.  It is easy to compare lengths of the original string vs. the string with a given character removed to count how many times that character appears (newlines, ", and \\ are the three characters I need to count to do the final computation for part 2); but harder to count character pairs (no longer a one-liner; I have to split the string at every \\ to determine whether the next character is \\, ", or x). In m4, a naive split using repeated index and substr is O(n\^2) (each of the n iterations of the split have to process on average n/2 characters remaining of the original string).  Before this post, my solution was instead an O(n log n) split (rather than using index to find each \\, I can repeatedly split the string in half down to every single byte).  But this post forced me to rethink my assumptions about what is possible in m4, and today I finally came up with a way to force m4 to do an O(n) division of text into macro calls on arbitrary-length substrings between a single-byte terminator thanks to its ability to use changequote to produce multi-byte quote characters that then get injected into $@.  In short, you got me to improve [day8.m4](https://repo.or.cz/aoc_eblake.git/commitdiff/8770e8b3840f02534d8d2d030aa758ffa07f1725) from 75ms down to 17ms!

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1q731xp/2015_day_8_in_review/nyeycy2/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_nyeycy2)</sub>

---

**[u/nnmrts](https://www.reddit.com/user/nnmrts/)** · Jan 8, 2026, 16:49 UTC

I have to admit, my main language (JS) is weird sometimes:

Part 1:

    calculateSum(lines.map((line) => line.length - eval(line).length));

Part 2:

    calculateSum(lines.map((line) => JSON.stringify(line).length - line.length));

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1q731xp/2015_day_8_in_review/nyfdh1t/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_nyfdh1t)</sub>

> **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Jan 9, 2026, 00:58 UTC
>
> Yeah, it's nice when something perfectly fits your language.  
>
> Perl probably has a pile of modules that escape strings.  I'd have to look and see if they're installed.  But it's a simple task for regex so that's really going to be the native Perl way.  Perl's responsible for boosting regex.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1q731xp/2015_day_8_in_review/nyico4l/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_nyico4l)</sub>

---

**[deleted]** · Jan 8, 2026, 16:11 UTC

*[deleted]*

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1q731xp/2015_day_8_in_review/nyf4x25/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_nyf4x25)</sub>

> **[u/nnmrts](https://www.reddit.com/user/nnmrts/)** · Jan 8, 2026, 16:47 UTC
>
> I'm not a beginner but I also can't imagine feeling offended by OP calling this problem easy if I was one, so I think it's fine. I feel like most beginners would call this problem easy, at least in hindsight.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1q731xp/2015_day_8_in_review/nyfd1j6/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_nyfd1j6)</sub>
>
> > **[u/ednl](https://www.reddit.com/user/ednl/)** · Jan 8, 2026, 16:54 UTC
> >
> > It's not a question of offense! And I get that you would call it that from your own experience. It's just a well-known principle of teaching and e.g. technical writing to not let these qualifications seep in. In my own experience from teaching, you lose so many people if you say something is easy.
> >
> > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1q731xp/2015_day_8_in_review/nyfeokp/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_nyfeokp)</sub>
>
> > **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Jan 9, 2026, 01:22 UTC
> >
> > Yeah, when said "good" for beginners, I didn't mean I felt it would be "easy" for all beginners (some will hit on key insights, most will need to discover them with various amounts of suffering... that's learning).  
> >
> > It's "good for beginners" because it's the type of problem that's easy to start attacking.  It's approachable.  They can see that if they can create the target they'd be pretty much done.  And to do that, they can use a for loop over the starting string and start working on some if-then-else statement structure hacking at special cases.  Not pretty, but you feel like you're getting somewhere, and there's always something to try and tweak to fix what's not working.  And maybe they pick up a few things about streaming data along the way.  If I was teaching kids programming, this wouldn't too bad an exercise (maybe with a simpler description to make things clearer).  I wouldn't blame them it they don't get it done, but that's an opportunity to go through their code and show them how to fix and improve things.  
> >
> > It doesn't provide a lot of meat for experienced programmers, but it's an attackable, learnable thing for beginners.  And that's the value I see in it being in AoC.
> >
> > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1q731xp/2015_day_8_in_review/nyih33q/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_nyih33q)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Jan 11, 2026, 13:43 UTC

I also solved this one in Perl originally, then switched to byte-by-byte processing in my Rust version.

When it ran in 9.6 us I decided to skip writing a multi-threaded version, even though the problem is of course trivially parallelizable. I originally had two loops, one for each part, combining them made the solution more complicated and only 10% faster. Maybe a char table lookup could be better?

My input file contains only lowercase letters plus '\\'  (0x5C) and '"' (0x22), so we only need to detect those exceptions, plus wherever we have a '\\xNN' sequence.

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1q731xp/2015_day_8_in_review/nyyxf99/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_nyyxf99)</sub>
