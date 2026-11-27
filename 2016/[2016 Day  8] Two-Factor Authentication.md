# \[2016 Day 8\] In Review (Two-Factor Authentication)

`Other`

On day 8, we encounter non-two-factor two-factor authentication.  I think the assumption that this happened because of requirements telephone is a bit generous.  I've seen plenty of cases of this out in the wild... and they were much more common 10 years ago.  Things have gotten slightly better.

Anyways, this is the first display problem... there's a 50x6 display that's broken, and we need to figure out what ASCII art text it displays.  I still haven't bothered to work these into my AoC test harness.  If was built initially spur of the moment one year, and and been expanded a bit over time... but I've never settled on how I want to handle these.  Partially because I think that they might not occur again as they do have issues with people being able to read the answer.  I know some people have collected the fonts and built translators, and others have implemented OCR for these.  I suppose that with easy access AIs that should be able to OCR it, what would provide some level accessibility now that this wouldn't have initially had.

To get the display, we've got a series of commands to run though, that involve lighting pixels, and rotating a row or column (continuing that theme of having to do things in both dimensions).

Of interest here is that when it lights a pixel rectangle, all those pixels are always off in the input.  So, with that assumption, part 1 just becomes:

    grep '^rect' <input | tr -cs '0-9\n' ' ' | dc -e'0?[*+?z1<L]dsLxp'

Get the rectangle lines, strip out non-digits, multiply and sum.  Part 2 in dc is a good deal longer (also requires a lot more parsing of the input to number tokens so it can understand the different commands).  It's not the most ideal problem to do in dc... but I like doing these in it.  Possibly because my first use of dc as programming language was to write a Mandelbrot set generator (it's got arbitrary precision... you can zoom really deep).

I do really like these types of problems... it's rather interesting to watch how the letters actually get built up.  My input starts with a lot of 1x1 pixels that get shifted into place, and the big blocks come in later to get chopped up.  Which confirms to me that these input files were probably created in reverse.  Shift stuff into big blocks in the upper right and remove them, repeat, and eventually you have a bunch of singletons to run through.  Because much like Medicine for Rudolph, if you're going to write a program to make inputs for this, it just makes sense to start at the end with high entropy and work back to the single base state.

⇧ **3** ⇩ (80% upvoted) · 💬 **1** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1qz2jjx/2016_day_8_in_review_twofactor_authentication/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1qz2jjx>

---

**💬 Comments** (1 archived) · Sort by: **Top**

---

**[u/ednl](https://www.reddit.com/user/ednl/)** · Feb 8, 2026, 10:20 UTC

It's an interesting challenge to optimise without the help of hardware blitters. Rows are easy enough but columns … I think you just have to move the pixels one by one. I thought about maintaining a transposed copy of the whole screen but the need for syncing obliterates the minimal advantage of horizontal columns. I guess you need an LDIR command (old Z80 owner speaking) with row-sized increments instead of simply +1. I imagine that's what hardware blitters implement for vertical scrolling.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1qz2jjx/2016_day_8_in_review_twofactor_authentication/o48c894/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o48c894)</sub>
