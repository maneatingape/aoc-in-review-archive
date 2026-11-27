# \[2018 Day 20\] In Review (A Regular Map)

`Other`

Today we find ourselves suddenly inside the newly built North Pole complex, which is a maze.

This one was particularly fun.  Instead of abusing regex to get an answer, we're given a big regex and asked to understand its extent.  Which is the description of the maze as relative directions, including branches (and even empty branches like `(NEWS|)`).  The regex in my input does fully visit every room of a 100x100 maze, starting just off the center.

Not that I bothered with walls and doors like in the examples... I just did the rooms and trusted it was a maze.  I did a recursive descent parser on the parenthesized expression.  Tracking the coordinates visited, length, and depth.  Of particular interest are those empty branches... the other part is always some path that doubles back to the same spot (as seen in the example text with `NEWS`, `WNSE` and `SWEN`).  Basically tracing out a dead-end before moving things further along.  It makes sure that everything got covered.

I always like writing a parser, and this one was interesting, with its connection to both regex and grids.

⇧ **3** ⇩ (100% upvoted) · 💬 **13** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1sqm6ye/2018_day_20_in_review_a_regular_map/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1sqm6ye>

---

**💬 Comments** (19 archived; Reddit counted 13) · Sort by: **Top**

---

**[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Apr 20, 2026, 13:42 UTC

I did the facility exploration as a search queue after some preprocessing on the regex. For every '(' I store both the pattern index of the closing ')' and the pattern index for each of the branch choices:

        case '(':
            for (size_t branchTarget : regex.Branches[patternIndex])
            {
                queue.Add({ branchTarget + 1, roomLocation });
            }
            patternIndex = regex.Pattern.size();
            break;
    
        case '|':
        case ')':
            queue.Add({ regex.ScopeEnd[patternIndex] + 1, roomLocation });
            patternIndex = regex.Pattern.size();
            break;

Probably going to have to re-think that for the memory constrained version though, there are just over 100,000 unique states explored which is going to be a minimum of 600kb.

For my input there are just over 1,000 open brackets, so an explicit stack on a recursive descent parser should fit okay. What was your runtime like?

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1sqm6ye/2018_day_20_in_review_a_regular_map/oh9bs67/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oh9bs67)</sub>

> **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Apr 20, 2026, 15:24 UTC
>
> My recursive-descent parser in m4 takes a mere 120ms, with a single pass through the input one byte a time.  Each '(' pushes x, y, and distance, each ')' pops all three, and each '|' calls pop and then push.  \^, $, and newline $ are ignored, and the remaining 4 characters perform motion along a grid of x,y points storing distance - parts 1 and 2 can be computed in tandem by the right conditions each time I detect the first time a room is entered.  It's already fast, but could probably be made slightly faster by storing the grid as a 1D array instead of x and y as independent variables.  This works because the regex doesn't contain any paths that form a loop - any branch appears to merely be to a dead end that retraces steps (things would be a bit messier if loops in the maze were possible).
>
> <sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1sqm6ye/2018_day_20_in_review_a_regular_map/oh9wrma/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oh9wrma)</sub>
>
> > **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Apr 20, 2026, 15:53 UTC
> >
> > I was just thinking about room and door storage a few minutes ago!
> >
> > I *think* the scheme I'm going to go with is just have a single 64kb buffer: we know that the each axis doesn't vary by more than 100 units in any direction, so the byte pair can be used as a direct look-up in the 1D array and we just need 4 of those bits per byte to encode if NSEW are possible. Feels a little wasteful, but 1,000 rooms will only need a \~4kb hash table and \~2kb search queue for the BFS.
> >
> > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1sqm6ye/2018_day_20_in_review_a_regular_map/oha2x26/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oha2x26)</sub>
> >
> > > **[u/ednl](https://www.reddit.com/user/ednl/)** · Apr 20, 2026, 20:19 UTC
> > >
> > > I did exactly what Blake described, so I need 10,000 x 4 bytes (2x 1 for position, 2 for distance). Max stack size was only 225 for my input (same 4 bytes per entry).
> > >
> > > Except the array is VERY naively being kept sorted (binary search, move bytes out of the way with memmove). A hashmap would work 1000x faster but possibly take twice as much space.
> > >
> > > Runs in less than 4 ms on a RPi5. https://github.com/ednl/adventofcode/blob/main/2018/20.c
> > >
> > > <sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1sqm6ye/2018_day_20_in_review_a_regular_map/ohbnpl5/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ohbnpl5)</sub>
> > >
> > > > **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Apr 20, 2026, 21:42 UTC
> > > >
> > > > Nice! I was still stuck thinking in terms of splitting it into two phases: construct the facility and then BFS. But of course you don't really need to have an in-memory representation of the facility at all if you're counting steps as you go through the regex.
> > > >
> > > > For a bit more memory I think 128kb would get you a flat array of uint16\_t distances, initialised to max, indexed directly by the room XY bytes.
> > > >
> > > > <sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1sqm6ye/2018_day_20_in_review_a_regular_map/ohc4a71/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ohc4a71)</sub>
> > > >
> > > > > **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Apr 21, 2026, 00:30 UTC
> > > > >
> > > > > 12.5kbytes to store a bitmap of one bit per location once visited. You don't need to store distances anywhere but the stack - just track those as you recurse. Then a stack depth of 225 adds 450 bytes for distance rewinding, and 450 bytes for x/y location rewinding. The entire solution should be doable in under 16k (although a bitmap is not necessarily as fast as a perfect hash of 100k*2 bytes by using distance as your witness of a position being seen)
> > > > >
> > > > > <sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1sqm6ye/2018_day_20_in_review_a_regular_map/ohcxc4e/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ohcxc4e)</sub>
> > > > >
> > > > > > **[u/ednl](https://www.reddit.com/user/ednl/)** · Apr 21, 2026, 08:15 UTC
> > > > > >
> > > > > > > Unless I'm missing something where a room can be reached by more than one path, so you really would need to store a best distance per room.
> > > > > >
> > > > > > That was precisely the reason I thought I *had* to store the distance for every room. To my mind, the explanation suggested strongly that anything was possible. But I didn't check..
> > > > > >
> > > > > > <sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1sqm6ye/2018_day_20_in_review_a_regular_map/oheph89/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oheph89)</sub>
> > > > > >
> > > > > > > **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Apr 21, 2026, 08:40 UTC
> > > > > > >
> > > > > > > I've added in a quick per-room visit count and I'm seeing the same room being hit multiple times (some of them nearly a couple of hundred times) but that could just be an artefact of the way my traversal is working. They also might be getting hit at exactly the same step count, I don't have that value to hand during traversal without a bit of a rewrite.
> > > > > > >
> > > > > > > I have a hunch that the furthest room for part 1 is likely to have a single unique visit, so it's that border of 1,000 steps for part 2 where it's likely to make a difference.
> > > > > > >
> > > > > > > <sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1sqm6ye/2018_day_20_in_review_a_regular_map/ohes0rt/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ohes0rt)</sub>
> > > > > > >
> > > > > > > > **[u/ednl](https://www.reddit.com/user/ednl/)** · Apr 21, 2026, 08:44 UTC
> > > > > > > >
> > > > > > > > I was still editing so you may have missed it: the way I check, there were also lots of revisits (not sure about multiple revisits of the same room, didn't check that) but each time the distance was greater.
> > > > > > > >
> > > > > > > > <sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1sqm6ye/2018_day_20_in_review_a_regular_map/oheshcy/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oheshcy)</sub>
> > > > > > > >
> > > > > > > > > **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Apr 21, 2026, 09:11 UTC
> > > > > > > > >
> > > > > > > > > I did miss it; I was busy pinching and [\[modifying your traversal\]](https://topaz.github.io/paste/#XQAAAQDdBQAAAAAAAAAEn72QXpWqN5BaUybX4HS6+LvzjFUDeQ+O1ZmmthkDUXFHKLKtPIxh9nx0Hfe/wlc+52mihmyvf9p89PSiuCORZIt5Pf94XILDRgmTi9sT5v9X6xYlcj1NMkLVkLrx/F7P3d8122KkIAmxPkkr+FAxs6xICJq6c7m9IfoloH6fUK3rwOVhRQVuDsisLK4VE9fVqUWNdgpMtkScYMXwU1NCHsrzdU1WdwvtmRworYbS04uodwv/XnOLtlLM3QwmHTiQLfLBkbwaEv1tD3VDc8v5wdLRB+dVnjNg/9vN9knxiXKmKeHe/dHC6lWbz+BdmdTJVbbTAoNtqhJ7bxrfwOqZKaBRz7LJhZzphoedWdKzr7V++Y8JQeWc8a4/VQccUC2s9T8Rwe7+7mQpj4dsVGJ9CUJpRJGNthQd4kLgVAYA8SlHBn6ju8upjuVkg1cshmKhEVOdt3NIx1pA76Go+/NeorQr5sZWPqGKqoMOw6WuMnkt6DoX8bRd03JKxjKxichtZL89xKr3vde0jAQSf0w2lcMMSRZFvKBBaUbWl1XX9Ix0j8mJG39reDnvXMGBOh/s0ozGJqfsATMw+Zg6NYTv3vnD4npc6/7gs50REsG9NP1P2ujBqTbxLJiBTX6LD2KX5EYZbFoqtBK3p9Tl/+JL9Xg=) to tally up visit counts and visit distances :)
> > > > > > > > >
> > > > > > > > > For my input I'm seeing a lot rooms being revisited, and nearly 1,000 rooms being visited at different distances. But for the critical boundary of 1,000 steps it doesn't look like there are any rooms that straddle the boundary.
> > > > > > > > >
> > > > > > > > > The stack traversal doesn't have the same shortest-first guarantee as BFS, so we would be relying on the niceness of the input if we weren't storing distances.
> > > > > > > > >
> > > > > > > > > <sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1sqm6ye/2018_day_20_in_review_a_regular_map/ohev8il/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ohev8il)</sub>
> > > > > > > > >
> > > > > > > > > > **[u/ednl](https://www.reddit.com/user/ednl/)** · Apr 21, 2026, 09:15 UTC
> > > > > > > > > >
> > > > > > > > > > > we would be relying on the niceness of the input if we weren't storing distances.
> > > > > > > > > >
> > > > > > > > > > Yep. So it's a legit choice because it solves the puzzle and you may need it to save storage, but I think I'll leave it as is.
> > > > > > > > > >
> > > > > > > > > > <sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1sqm6ye/2018_day_20_in_review_a_regular_map/ohevo08/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ohevo08)</sub>
> > > > > > > > > >
> > > > > > > > > > > **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Apr 22, 2026, 20:35 UTC
> > > > > > > > > > >
> > > > > > > > > > > [https://www.reddit.com/r/adventofcode/comments/a7w4dj/2018\_day\_20\_why\_does\_this\_work/](https://www.reddit.com/r/adventofcode/comments/a7w4dj/2018_day_20_why_does_this_work/) discusses this as well, and appears to conclude that everyone's input was nice in that a stack approach works (at most one active path, because all branching before the end has an alternative that reverses the dead end visit back to the point of the branch) rather than requiring a more-general multiple heads approach (branching can create two independent positions that both can visit further rooms, a mere stack traversal is not enough to count everything accurately, and the possibility of looping to an already-seen room via a different path than backtracking from a dead end becomes a concern).
> > > > > > > > > > >
> > > > > > > > > > > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1sqm6ye/2018_day_20_in_review_a_regular_map/ohp62fq/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ohp62fq)</sub>
> > > > > > > >
> > > > > > > > > **[u/Ghost-Engineer69](https://www.reddit.com/user/Ghost-Engineer69/)** · Jul 25, 2026, 15:55 UTC
> > > > > > > > >
> > > > > > > > > There 'are' multiple revisits, But again, that are 'due' completely to detour (....|) routs.  by definition, the detour  is at least 1/2 revisit. It is  'out and back'    But it can be 'longer'.   It can be a 'return' and back,  easy example (made up) is SSSSS(NNNSS|)   Here, our main route walks south a ways, then revisits where  we just walked (revisit rooms), turns around and walks back to starting point  of the detour (2nd revisit).  When this happens, the entire detour  can not have any impact in part 1 or part2..  The 'normal' out and back flavor  (such as SSSSSS(WNNSSE|), here we have 3 new rooms and then those 3 rooms get a 'revisit' by the detour, but after the detour, add no persistent steps to our prior route.  But we MUST use those 3 steps while they are 'valid' for answer 1 and answer 2.    But if you look very carefully, each room 'revisit' will be part of one of these detour (...|) groups.  The language does not force this to happen, BUT this is a behavior of THE generator that  created your data ;)  So very easy  to exploit, but NOT a generic way to process this language.  And Code Weasel asked about time.  Mine is \~ 10us, and I spent little time optimizing the parse, other than building an LUT for categorizing the language bytes.  The biggest gains is to walk away from the concepts of rooms or grids (they are not required), and simply track distance as you parse data, and then to be able to 'undo' the invalid parts of the detours.  But if someone HAS contest data that has MORE revisit data that what I list, I would LOVE to get a look at your data, and see if my 'generator constraints' can be adapted to work with your data.
> > > > > > > > >
> > > > > > > > > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1sqm6ye/2018_day_20_in_review_a_regular_map/ozp96fd/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ozp96fd)</sub>
> > > > >
> > > > > > **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Apr 21, 2026, 06:10 UTC
> > > > > >
> > > > > > I was assuming that you could reach the same room by multiple paths, yeah. The wording of the puzzle seems to imply that it might be possible. Do you have leaked inputs for this one to be able to check that?
> > > > > >
> > > > > > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1sqm6ye/2018_day_20_in_review_a_regular_map/ohec288/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ohec288)</sub>
> > > > > >
> > > > > > > **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Apr 21, 2026, 10:41 UTC
> > > > > > >
> > > > > > > The regex was long enough that I'm not finding examples of it pasted directly in the megathread.  And I don't feel it appropriate to try and scrape repositories linked from the megathread just to see if someone accidentally checked in their input file (not to mention scouring one repository at a time doesn't scale as well as reading the megathread). But I did get to test on a second input in 2018 because my daughter tried doing some of the puzzles that year, and let me access her inputs at the time. That was still before the current edict reminding us to be more careful about not sharing inputs.
> > > > > > >
> > > > > > >
> > > > > > > I agree that the wording makes it sound ambiguous on whether the input is non-looping - but I also figure that since my input does not loop, that Eric's generator didn't create loops for anyone's input (otherwise, some people got a much easier puzzle than others)
> > > > > > >
> > > > > > > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1sqm6ye/2018_day_20_in_review_a_regular_map/ohf5aih/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ohf5aih)</sub>
> > > >
> > > > > **[u/ednl](https://www.reddit.com/user/ednl/)** · Apr 23, 2026, 23:15 UTC
> > > > >
> > > > > I opted for the somewhat convoluted insert function because you don't know the dimensions of the grid, so even the static size (with margin) is with hindsight, as is using signed chars for the xy-coordinates. The starting point might not be near the middle, or it might not be a square, or it might be very big where you don't visit every room in a rectangle. Conceptually and for programmer convenience too if your language has it, you should use a set. On the other hand if you go the route of "seen" bits and are also happy to go with the int8_t "gamble", you can use the 2 chars as a uint16 index into a bitfield of 8192 bytes (13 bit size, 3 bit as index into a byte).
> > > > >
> > > > > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1sqm6ye/2018_day_20_in_review_a_regular_map/ohwvsjm/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ohwvsjm)</sub>
>
> > **[deleted]** · Apr 20, 2026, 20:18 UTC
> >
> > *[deleted]*
> >
> > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1sqm6ye/2018_day_20_in_review_a_regular_map/ohbnhgy/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ohbnhgy)</sub>

---

**[u/Ghost-Engineer69](https://www.reddit.com/user/Ghost-Engineer69/)** · Jul 25, 2026, 12:45 UTC

I enjoyed this puzzle. I looked a bit deep into it, early on found (and then wrote code to prove findings) that the regex itself was all that was need.  Even though the language allows it, the generator for the data does NOT revisit rooms, EXCEPT for 'official' and easily detected detours.   So as you are processing the data, each 'room' is a minimum step to get to room (first entry), then once a detour is detected (you have parsed the entire detour to get to the |) to figure this out), the results for the part1/part2 data is simply peeled back for the invalid part of the detour.  The detours ended up being a little bit more tricking than a simple 'new room' type which walk outward on new rooms, which only the walk back is peeled off since it is a re-visit.  There was also a 'full' redundant detour type. This is where you have walked to a dead end, then a detour is inserted that walks backwards on your existing path, then returns again to that dead end.  An easy to see made-up example of this type is a walk like   SSSSSS(NNNSSS|)  In this detour, it is not only the return path (the SSS) that has to be remove, it is also the original NNN half, since it itself is a re-visit to the existing pathway  (i.e. no new room entries AT ALL). This actually is a very easy to spot pattern. The last half of the detour  (the SSS) is exactly the same as the preceding route (again, SSS).  Once these constraints USED by the data generator are understood, then the entire grid evaporates as not required at all, a simple recursive decent parser can be created in \~ 50 lines, passing in the current location and current step count, and the return for each 'group' proceeded is the total bytes consumed, and steps added BY the group.  Then we can track and update a couple of globals, 1 for part 1 (the max) and one for part 2 (the count >= 1000 steps) and a single pass forward walking parser with no spacial grid or later search of this built grid is all that takes.     Total run time for entire process for my design is in the 10us range, so it is pretty quick ;)  I built my RDP with not only data processing, but also with cell revisit flashlight, and detour explanation flashlight (that can be turned on in debug mode), so that it can be shown that in a full straight forward parse, every revisit of a location happens ONLY due to work done in a 'official' flagged detour group.   So my claim is not just that the data appears to behave this way, it is that I have tested and shown that this is how the data is generated.  The language is very promiscuous. Nothing disallows route crossing or loops or any other form of revisits.  The data generator created uses only a subset of the language.  How the generator has been written can easily be exploited for a \~ data free solution. ;)   All that is needed is a minimal amount of state data, and a couple of buckets to hold the  answer.  During the parse, we do not even know or care 'what' room we are in (even the rooms vanish), we only care about keeping track of the distance, and being able to observe the 'just processed' data to see if this is a fully redundant detour, or a 1/2 redundant detour.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1sqm6ye/2018_day_20_in_review_a_regular_map/ozo8eyu/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ozo8eyu)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Apr 22, 2026, 18:43 UTC

My solution here once again did it "by the book", with a Vec&lt;Vec&lt;u16>> (initialized to u16::MAX) to store the 500x500 cell maze, this needs half a megabyte of memory, but would be able to handle multiply-connected paths during the BFS traversal. Runtime 2 ms on Surface.

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1sqm6ye/2018_day_20_in_review_a_regular_map/ohoiqcu/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ohoiqcu)</sub>
