# \[2017 Day 8\] In Review (I Heard You Like Registers)

`Other`

Today our work with jump instructions has been rewarded by making us work with register instructions.

And it's a Bobby Tables day!  And to think, today just heard that they caught one of these vulnerabilities in Notepad (of all things). 

Input looks almost like code, so let's fix that up and run it.  It doesn't take much string manipulation for Perl to turn the test case:

    b inc 5 if a > 1
    a inc 1 if b < 5
    c dec -10 if a >= 1
    c inc -20 if c == 10

into:

    $reg{b} += 5 if $reg{a} > 1
    $reg{a} += 1 if $reg{b} < 5
    $reg{c} -= -10 if $reg{a} >= 1
    $reg{c} += -20 if $reg{c} == 10

If you don't have hash tables and eval you're going to have a rougher time.  You'll basically be building a small interpreter with a variable table (it's an opportunity to do something cool like a trie).  There's no real flow control in the language, it's just conditional statements.

One interesting thing happened while making my code output that processed block... run on my original input, this line got output (in dark green) a few statements from the end:

    $reg{hwk} -= -244 if $reg{d} == 5752 (part 1)

The `(part 1)` on the end is a result of my test harness recognizing that the number at the end there is the answer to part 1.  It does that because the script was written after I'd already done many years, and in order to make it valuable for the old stuff (without having to change all the old stuff), it has this fallback (normally it would look for "Part 1: 5752" and print that in bright green... or red if it was wrong).  

In fact, it's useful for the actual reading the answers here for me (as it has been on most days this month)... part 1 is the largest register, but the script just outputs the registers sorted with `d = 5752` at the top (the script catches that, makes it dark green and adds the label).  It's not that the output is barebones... it's thematic, it fully describes what things are, it just requires cross-matching with the question to figure out which are answers (and the script does that... but sometimes triggers on other stuff).  Because that's not thematic... that's meta.

So I looked a little more at the final statements, and the third largest register is also tested for equaling its exact value shortly after.  And in between, the second highest gets reduced by over 900... from the answer of part 2.  Just interesting things that I probably wouldn't have noticed otherwise.  A little peak behind the curtain without getting fully into reverse engineering the input generation.

⇧ **1** ⇩ (67% upvoted) · 💬 **6** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1rny60z/2017_day_8_in_review_i_heard_you_like_registers/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1rny60z>

---

**💬 Comments** (6 archived) · Sort by: **Top**

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Mar 8, 2026, 11:23 UTC

All variables in the input are 3 or fewer lowercase letters, so a base-27 conversion to an array index forms a perfect hash in under 20k of memory, which is faster than a trie. Or, since the problem is small enough, you can do what my 2017 C solution did - an O(n<sup>2</sup>) linked list lookup among all unsorted names seen so far - and still complete in under a second. One thing I did find clever in my C solution - instead of 6 sequential `strcmp` for determining which operator to apply, I did `switch (op[0]+op[1]) { case '='+'=':`... as a perfect hash of the six operators.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1rny60z/2017_day_8_in_review_i_heard_you_like_registers/o9atlo6/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o9atlo6)</sub>

> **[u/ednl](https://www.reddit.com/user/ednl/)** · Mar 8, 2026, 11:30 UTC
>
> A tiny bit faster if you're already at the limit, but loses some generality by assuming little-endian, and needs `-Wno-multichar`:
>
>     // Multi-byte constants reversed: assumes little-endian system
>     switch (*(const int16_t *)op) {
>         case ' <': ok = val <  ref; break;
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1rny60z/2017_day_8_in_review_i_heard_you_like_registers/o9aueed/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o9aueed)</sub>

---

**[u/ednl](https://www.reddit.com/user/ednl/)** · Mar 8, 2026, 11:37 UTC

For my input, the answer to part 1 (3089) was there but only as a negative number:

    icg dec 229 if wm == -3089

so I'm not sure how that would work as a general starting point for reverse engineering.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1rny60z/2017_day_8_in_review_i_heard_you_like_registers/o9av5n4/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o9av5n4)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Mar 8, 2026, 11:57 UTC

Thankfully, the input does not appear to be evil enough to name any of the encountered registers "inc" or "dec" - and for languages exploiting an eval, I suspect other register names like "len" or "abs" or "do" or "if" could also be problematic. In later years, Eric intentionally avoids vowels in some of his inputs with otherwise random names, to reduce the likelihood of unintended collisions with language keywords or accidental profanity

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1rny60z/2017_day_8_in_review_i_heard_you_like_registers/o9axgwo/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o9axgwo)</sub>

> **[u/ednl](https://www.reddit.com/user/ednl/)** · Mar 8, 2026, 12:21 UTC
>
> No vowels also conveniently avoids "a"/"aa" ambiguity when doing `h = h * 26 + ch - 'a'`, so no need for `h = h * 27 + ch - 'a' + 1`
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1rny60z/2017_day_8_in_review_i_heard_you_like_registers/o9b0eol/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o9b0eol)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Mar 8, 2026, 21:35 UTC

I did consider regexp + eval for Perl, but decided that since a plain %regs always defaults to zero for uninitialized keys, just converting the inputs was fine. BTW, I originally converted 'inc' vs 'dec' to a multiplication by 1 or -1, but never found a really efficient way to handle all the comparison operators without eval. :-(

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1rny60z/2017_day_8_in_review_i_heard_you_like_registers/o9dtwfr/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o9dtwfr)</sub>
