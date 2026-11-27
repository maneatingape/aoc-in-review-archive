# \[2021 Day 10\] In Review (Syntax Scorings)

`Other`

Today we discover the damage is worse than we thought, with syntax errors on every line of the navigation subsystem.  We also find out about secret lives of syntax checkers and autocomplete systems... and how they compete and score their work.

And so we get a parsing problem, which deals with nested parenthesis, brackets, braces, and angle brackets.  The input is 90 lines of these supposed-to-be nested strings, none of which are valid.  They all start fine (with an open), but half of mine end with an open and are clearly wrong.

There are a number of ways that nesting can fail.  First part deals with corruption, where a closing bracket doesn't match an opening one (and we're to ignore strings that get to the end without having this happen).  Nesting is very much a stack thing, and so I naturally went with using a stack to track what's expected (and I did do dc solutions for this one, because, once `tr` the characters into digits, it's just big numbers and stacks, which dc is all about).

As stated, everything begins with an open, but more than that, we always get enough opens... and so stack underflow is not a way this nesting fails.  Which simplifies the checking to push open characters on the stack, and pop and check whenever you get a close.  When that fails, we look up the value on a table.  The values do have a bit of a pattern... 3 * 19 = 57, 57 * 21 = 1197, 1197 * 21 = 25137.  I used that to squeeze some characters in dc:

    tr ')]}>([{<' '12345678' <input | rev | dc -f- -e'3 1:s57d2:s21*d3:s21*4:s[0lt;slp+sp3Q]sS[4-Se0]sO[ltLe!=S]sC[0Se[A~stslltd4<O 0<Clld0<P]dsPxs.z0<M]dsMxlpp'

This is the v1.5.2 version.  It's 18 characters longer because it's using the main stack for the input, and works on a second stack.  It's much nicer when you can clear the entire stack with `c` between loading lines.  Note that the second space is there because I discovered a bug in dc (the v1.4.1 version works fine without it).

With Smalltalk I had some extra fun, because I'd never used throwing exceptions in it before.  And so I learned how to subclass the Error class, and how to throw and catch.

For part 2, we basically switch to handling the incomplete lines.  This is fairly simple to add, because getting to the end, the stuff on the stack is exactly what you're expecting to complete the string, on the stack in the over to do it.  

For the scoring, the description is a slightly obfuscated way to say that we're taking that autocomplete string as a number base-5 (no zero digits).  And so my Smalltalk was just:

    part2 add: ((stack gather: [:c | (')]}>' indexOf: c) asString]) asRadix: 5).

The stack actually just being an OrderedCollection, so I didn't even need to pop it.  Exactly the same with Perl and using a list for a stack (it's in order if you do the stack from the front with shift/unshift, with literal push/pop then you need to reverse it).

For extra fun, and yet another small task... autocomplete tools score with the median value.  So we have a return of that idea.  For dc, I didn't actually bother doing that though, I just produced all the scores (including 0s for the ones from part 1), and used the command line:

    tr ')]}>([{<' '12345678' <input | rev | dc -f- -e'[0dSe3Q]sS[4-Se0]sO[ltLe!=S]sC[0Se[A~stslltd4<O 0<Clld0<P]dsPx[5*Led3R+r0<L]dsLx5/ps.z0<M]dsMx' \
    | grep -v '^0' | sort -n | perl -a00 -pe'$_=$F[@F/2]'

And so, I naturally loved this one.  Parsing and stacks, that's my druthers (for others it might be regex and that's where they went with this).  But this problem is mainly just a bunch of smaller problems in a trench coat... nesting, base conversion, finding the median.  This we've seen before, but together in one problem.

⇧ **4** ⇩ (100% upvoted) · 💬 **9** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1usiolp/2021_day_10_in_review_syntax_scorings/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1usiolp>

---

**💬 Comments** (10 archived; Reddit counted 9) · Sort by: **Top**

---

**[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Jul 10, 2026, 10:28 UTC

Bracket matching is such a classic of CS, I've even set similar questions on competitions for students.

For my solution I was clearly just having fun writing and expanding out my Enumerable utility library:

        vector<string> lines = ReadAllLines(input);
        answer = MakeEnumerator(lines)
            ->Select<char>([](const string& s) { return FirstCorrupt(s); })
            ->Where([](const char& c) { return c != '\0'; })
            ->Select<int>([](const char& c) { return PointsForCorruption[c]; })
            ->Sum();

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1usiolp/2021_day_10_in_review_syntax_scorings/owo67ac/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_owo67ac)</sub>

> **[u/herocoding](https://www.reddit.com/user/herocoding/)** · Jul 10, 2026, 10:44 UTC
>
> Brutally nice :-P
>
> <sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1usiolp/2021_day_10_in_review_syntax_scorings/owo8f58/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_owo8f58)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jul 10, 2026, 10:55 UTC

Unlike earlier days where finding the median by a radix sort is feasible, here the values being compared are 64-bit numbers, so I ended up implementing quickselect to get the result in approximately linear time (certainly faster than trying to fully sort the data). My git history notes that I did claim my part 2 star 24 hours before finishing a self-contained m4 solution, by sorting debug output at the command line.

Parsing mismatched parens in m4 is a bear - but 2015 day 1 has the same issue, so my solutions to both days have followed the same pattern of me experimenting with different approaches such as changecom abuse (exploiting a non-portable GNU m4 implementation detail) before settling on my current code that works even on BSD m4. Parsing requires two coordinating macros - one that calls itself to grab more characters from input until seeing a sentinel (if the sentinel was not seen, there must have been an unpaired ) in the input that instead got consumed to close the macro arguments, so add one back to the collected text), and the other that calls itself to add the sentinel and a string of close ) to balance out any unpaired ( in the input, until disabled by the first reaching a sentinel.

Another issue I faced with making the m4 solution faster is that the easiest way to solve this is one byte at a time, but doing that naively with one substr per byte in m4 is O(n<sup>2</sup>). My runtime dropped from 110ms to 50ms when I switched to a pair of translit calls per line that transform up 55 bytes into 55 macro calls (none of my input lines were longer than 109 bytes), for O(n) parsing.

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1usiolp/2021_day_10_in_review_syntax_scorings/owoa3p3/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_owoa3p3)</sub>

---

**[u/ednl](https://www.reddit.com/user/ednl/)** · Jul 10, 2026, 22:52 UTC

I defined this array to translate closing to opening brackets. Wastes a lot of space because it is 126 long (`}` is ASCII 125) with only 4 non-zero elements.

    static const char match[] = {
        [')'] = '(',
        [']'] = '[',
        ['}'] = '{',
        ['>'] = '<',
    };

But that means I can use it like so without a switch or a complicated hash function, where `*c` is a char in the input:

    const char m = match[*c];
    if (m) {  // closing bracket? otherwise zero
        if (m != stack[--sp]) {  // unmatched?
            part1 += illegal[*c];
            for (; *c != '\n'; ++c);  // skip to EOL
            goto nextline;
        }
    } else
        stack[sp++] = *c;  // opening bracket

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1usiolp/2021_day_10_in_review_syntax_scorings/owskhc8/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_owskhc8)</sub>

---

**[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Jul 10, 2026, 16:06 UTC

Well this is super annoying: after having had some really neat properties of the ASCII table pointed out in this sub\* it looks like the opening and closing characters from this puzzle have ended up highly irregular:

* () : 0x28, 0x29
* <> : 0x3c, 0x3e
* \[\] : 0x5b, 0x5d
* {} : 0x7b, 0x7d

Most of the open & close symbols being 2 apart is ruined by () being adjacent. The nice 0x\*b, 0x\*d pattern on \[\] and {} is broken by <>. Tables it is!

\[\*\] Converting characters to digits by stripping the leading 0x3 nibble and using a single bit to flip between upper and lower case for the Latin alphabet,

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1usiolp/2021_day_10_in_review_syntax_scorings/owq1hro/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_owq1hro)</sub>

> **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Jul 10, 2026, 16:18 UTC
>
> Yeah, I noticed that in thinking about what I was going to translate the input for dc.  Running `ascii` to print the table shows that they don't quite line up, and among these issues, the order is also wrong... <> occurs 2nd not 4th.  It meant that there wasn't going to be a nice arithmetic function to convert ASCII values, so I just enumerated them in a convenient order.
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1usiolp/2021_day_10_in_review_syntax_scorings/owq464u/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_owq464u)</sub>

---

**[u/ednl](https://www.reddit.com/user/ednl/)** · Jul 10, 2026, 18:34 UTC

Minor note: apparently the number of lines isn't fixed because my input has 94 instead of 90. Makes no difference at all to the puzzle, of course. Was this the first day this year when i32 wasn't enough? My answer for part 2 fits in u32 though.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1usiolp/2021_day_10_in_review_syntax_scorings/owr0erx/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_owr0erx)</sub>

> **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jul 11, 2026, 11:01 UTC
>
> No - day 6 also needed 64-bit numbers. But my part 2 was 33 bits, so I did have to whip out my bigint library for m4 since it is still stuck in the 70s with 32-bit math.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1usiolp/2021_day_10_in_review_syntax_scorings/owvgb7p/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_owvgb7p)</sub>
>
> > **[u/ednl](https://www.reddit.com/user/ednl/)** · Jul 11, 2026, 14:43 UTC
> >
> > Since only the median is needed and they are unique enough, at least for my input, you could simply shift everything down a few bits.
> >
> > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1usiolp/2021_day_10_in_review_syntax_scorings/owwhjdz/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_owwhjdz)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Jul 18, 2026, 21:19 UTC

reddit has stopped giving me any notifications for these posts, possibly similar to what happened to another regular a few months ago? I found it with a manual search. :-(

Anyway, 2021 was a full Perl-only year for me: This one ran in 43 ms, with a very perl'ish regexp that removed all matching pairs before enumerating the remainder.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1usiolp/2021_day_10_in_review_syntax_scorings/oyd1e0y/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oyd1e0y)</sub>
