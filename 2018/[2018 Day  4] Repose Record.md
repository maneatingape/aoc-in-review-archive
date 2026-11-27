# \[2018 Day 4\] In Review (Repose Record)

`Other`

Today we need to sneak in to get to the prototype suit to fix on issues with it.  And this being the 1500s, we don't have continually cyloning scanners to go through, but fallible guards that fall asleep at times.  Well, most of them, three of the ones in my input can stay awake (at least until 1am).

This is one of those the problems where it's like a real job.  The input is very much like a typical log file that you might want to write a script to collect and present data from.  And, my initial solution for this was done in a way I'd do at work.  It's a state machine with lots of `die` assertions in it for anything unexpected.  Along the way I collect the data in a hash table, mapping each guard to a structure to store the fields needed.  At the end of reading the input, the answer has been found by the state machine, and I just need to multiply the two values and print.

It's probably not what I'd do now in AoC.  I'd be less focused on reading the input and validating... and more likely to hack to quickly get the data in.  Something like:

    $/ = 'Guard';
    my ($junk, @log) = map {[split /\n/]} <>;

That splits the input like "Guard" is the "newline", the first line will be the bit before the first occurrence of "Guard" so we just junk it.  Here I've chosen to do it with assignment to a junk variable, instead of a shift... I find this a bit more self documenting.  The key is that the `@log` array has broken things up by the daily reports... each one is an array where I can grab the guard ID from the first line, and the sleep-awake intervals from pairs of the rest.

The same sort of brute forcing that worked on day 3, will work even better here.  Instead of a million cells and 2D rectangles, it's just 60 per guard and 1D intervals.  Which really means that the focus of this problem is in parsing the log file...  in day 3, the data needed to be parsed, but it was compact, with everything about a rectangle on a single line (and a "just grab all numbers" template line, slurps everything quickly).  In this problem, the data you need is spread out across lines.  Meaning it might be seen as the input going from 1D to 2D.

⇧ **2** ⇩ (67% upvoted) · 💬 **1** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1sc8uw5/2018_day_4_in_review_repose_record/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1sc8uw5>

---

**💬 Comments** (2 archived; Reddit counted 1) · Sort by: **Top**

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Apr 5, 2026, 07:51 UTC

This was another of my "Learn Rust by solving AoC" days, I used the aoc\_parse crate to split up the input lines into parameters and create a record for each, after first sorting all the lines of course.

Looking back now I see that I used a hash table to convert guard numbers into a packed list, the rest was just updating a bunch of 2D values before both puzzle answers dropped out. Pretty long runtime with all that heavy parsing and slow hash table.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1sc8uw5/2018_day_4_in_review_repose_record/oeebz4y/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oeebz4y)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Apr 9, 2026, 16:28 UTC

My input file (and I assume all others?) had dates ranging from 1518-02-08 to 1518-11-23, with all times either in the 23:XX hour the day before (some Guard lines), or during the 00: hour in question (remaining Guard and all wake/sleep lines).  Since m4 doesn't have a date parser library, I just transliterated '-', ' ', and ':' to commas to grab the separate columns as parameters, then a bit of macro magic at each month's end coupled with a 23:XX  (such as `define(\`n0228', \`0301')` to more easily map guard numbers to the same date as the rest of their activity. A two-phase radix sort over 02-11 upper "digit" and 01-31 "lower digit" was then more efficient than an O(n\^2) sort for stepping over all possible dates.

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1sc8uw5/2018_day_4_in_review_repose_record/of7ru52/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_of7ru52)</sub>
