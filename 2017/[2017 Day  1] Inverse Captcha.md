# \[2017 Day 1\] In Review (Inverse Captcha)

`Other`

So for 2017, we get digitized (a la Tron), and have 25 milliseconds to fix 50 bugs in order to get the printer working to print The List.  I do like the ASCII art for this one.  It's not much to look at once it's done, but the animation of the electricity running through the PCB and the printer printing things out is what makes this.

For day 1 we need to prove that we're not a digitized human.  The input is a big number, but most people and languages will probably want to treat this as a string of digits to work on... making it more of a simple string or array processing problem.

As for the task, it's simple and there are some choices in approach, depending on what you feel like and what language you use.  For example, `dc` doesn't do strings, but is bignum native, and so this problem is nice and ideal... I can divmod to take off the last digit (`A~`) and compare to the previous (keeping that for the next loop, and keeping a copy of the lowest on the bottom for a check at the very end), and for part 2, break the number in half (`dZ2/Ar^~`) and do the same between the two (multiplying each found digit by 2 to count both ways).  A language using strings or arrays could do similar... break apart the string or do a rotation so that you have two copies that you can compare at the index.

    dc -e'?A~dd[dls+ss]sS4R[A~d4R=Srd0<L]dsLx+=Slsp' <input

    dc -e'?dZ2/Ar^~[0*]s0[A~3RA~d4R!=02*lc+scd0<L]dsLxlcp' <input

Or you could compare things via indices (this is what I did with my Perl solution because it's simple and quick), or do it even with regex (although you need to match overlapping patterns, so it's not basic regex... you want something like `m#(\d)(?=\1)#g`... the `?=` is for lookahead that's required but not counted in the pattern).  For Smalltalk, I did a ring version of what I typically define as a "chain" iterator extension.  Here I see it before I formalized doing that, so it just appears as the base pattern:

    part1 := 0.
    input inject: input last into: [:prev :curr |
        part1 := curr * (curr == prev) + part1.
        curr
    ].

We're using a fold (#inject:into: here to make the ring), but not to actually fold the structure into a result... the result is done with a side effect, the fold just provides an iterator of adjacent pairs in the list (ie instead of passing a result, you pass the current to the next fold).  It's this hackiness that makes me normally want to define this pattern under another name to mark it better.

In fact, looking through 2017 now, I see that I don't actually remember many of these problems.  Most of the days, I only have a Perl solution and it's a basic "get the answer" solution... simple and quick guaranteed approaches (not necessarily efficient ones) but with kruft to verify the input and state with assertions, checks, and special cases that I wouldn't bother with now (that's for work code... for AoC I normally prefer simple, elegant expressions of an algorithm idea now).  This is probably the year most in need of TODOs.

⇧ **4** ⇩ (83% upvoted) · 💬 **4** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1rhpmhg/2017_day_1_in_review_inverse_captcha/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1rhpmhg>

---

**💬 Comments** (4 archived) · Sort by: **Top**

---

**[u/ednl](https://www.reddit.com/user/ednl/)** · Mar 1, 2026, 09:30 UTC

Working in C, using indexes was the most natural thing. For the best efficiency, my main considerations were: shall I use the [getline function](https://en.cppreference.com/w/c/experimental/dynamic/getline.html) which returns the line length but isn't standard C? And shall I leave the characters as they are, converting to numerical value as needed, or do I preprocess them to avoid doing it twice in the two parts?

If I leave out the read-from-disk from my timing, it turned out to be *slightly* faster to preprocess. It also comes with the advantage that you get the string length "for free" whether or not you use getline (so I didn't), and you can easily replace the newline at the end with the character at index 0 to close the loop for part 1.

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1rhpmhg/2017_day_1_in_review_inverse_captcha/o8103eo/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o8103eo)</sub>

> **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Mar 1, 2026, 19:05 UTC
>
> I always find it mildly annoying that there's no good way to get the size of the line that fgets could potentially read.
>
>
> I know there were solid reasons at the time stdio was written and standardised, but I do wonder how many bugs could have been avoided over the years if you could, for example, call fgets with a 0 count and get it to scan ahead and give you a buffer size.
>
> <sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1rhpmhg/2017_day_1_in_review_inverse_captcha/o83mp02/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o83mp02)</sub>
>
> > **[u/ednl](https://www.reddit.com/user/ednl/)** · Mar 1, 2026, 19:29 UTC
> >
> > Yes. It's funny that one of the exercises (or more of an ongoing one throughout the chapter, I think) in the freaking K&R book is to build a getline function that's better than fgets. Or that's how I remember it.
> >
> > The `getline` I linked from the "dynamic memory extensions" is pretty good except that it's non-standard and it's a bit annoying but inevitable I suppose, these are dynamic memory functions after all, that you have to call `free` afterwards. Unless you let the OS clean up, which is fine for run once programs.
> >
> > <sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1rhpmhg/2017_day_1_in_review_inverse_captcha/o83rg1o/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o83rg1o)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Mar 1, 2026, 12:07 UTC

2017 was the year I got introduced to Advent of Code. I solved the year in C, but it wasn't until around day 8 that I decided to start tracking my progress in git (when I realized that some of the later days could reuse code from earlier days), and my first git commit for my aoc solutions even laments that I had already lost my day 1 solution.  But when I first started solving this year in m4 (early 2021), my initial solution to part 1 was one of my earliest experiments with golfing m4; I was quite pleased at the time to get the solution down to one macro definition and 166 bytes, where the bulk of that was the multiple calls to substr() to break the input down into byte-at-a-time processing.

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1rhpmhg/2017_day_1_in_review_inverse_captcha/o81gwtg/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o81gwtg)</sub>
