# \[2017 Day 24\] In Review (Electromagnetic Moat)

`Other`

Today we need to cross a bottomless pit to get to the CPU and need to build a bridge.  And the components we're given are basically dominos... each has two ends and we need to chain them by pairing.

Trying the original solution, it took a couple seconds, so I decided to take a closer look.  And discovered, that it was a reasonable recursive search... I just clearly had gotten the answer and never bothered memoizing it.  Which makes it much faster.

Other than that, I did read in the dominos as a hash table of end value to a list of valid ends (adding each twice).  This allows getting all possible next ends for the current one very easy.  For tracking which had been used, I also used a hash table... I add (push) then end before recursing and delete (pop) it when returning.  Leaning into the fact that recursive algorithms are just stack algorithms in disguise.  It's nothing amazing... it's typical of the standard pre-allocation/avoid-copying techniques used when coding alpha-beta game tree searches.

The most notable thing about it, is that for a lot of similar problems so far, I hadn't bothered... I'd been find just doing the simple code and accepting the copy.  And changing this one to test... I see that it adds about 1 second for copying.  But, of course, that wouldn't be the case in the original without the memo, where doing copies adds 10 seconds.  So I can definitely see why I did that then.  Although, I still don't see why I didn't memoize it as well.

⇧ **2** ⇩ (67% upvoted) · 💬 **2** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1s2b0q4/2017_day_24_in_review_electromagnetic_moat/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1s2b0q4>

---

**💬 Comments** (2 archived) · Sort by: **Top**

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Mar 24, 2026, 12:17 UTC

This one has a nice pruning trick. There are several instances of a part with the same count on both ends. Using such parts always improves your score - so it pays to use them as soon as possible. Put another way, if you have an input line 5/5 and four other lines with an endpoint of 5, it is less work on encountering the first 5 as an outgoing endpoint to blindly add in the 5/5 part and then chase 3 branches of recursion to the remaining 3 parts than it is to chase 4 branches of recursion on all four parts where the 5/5 is not treated any differently from the other 3.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1s2b0q4/2017_day_24_in_review_electromagnetic_moat/oc6vo8i/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oc6vo8i)</sub>

---

**[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Mar 24, 2026, 14:36 UTC

Looking back at my recursive solution to this one I didn't bother with memoization, and for my part 2 I just generated all valid bridges, sorted them and picked the longest. Clearly performance wasn't a particular problem with this one!

Because the port numbers were so low, and because there were a relatively small number of pieces, I stored everything as an array of arrays with the outer array index being the first port number for the piece; duplicating pieces as needed to store the reverse. Each piece gets assigned a bit index in a 64-bit integer so a simple bitmask stops pieces being re-used.

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1s2b0q4/2017_day_24_in_review_electromagnetic_moat/oc7m3rw/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oc7m3rw)</sub>
