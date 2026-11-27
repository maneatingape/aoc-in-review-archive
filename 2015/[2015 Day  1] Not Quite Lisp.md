# \[2015 Day 1\] In Review

`Other`

My idea for this year is to take the 11 months before next December, and go through the 11 years of puzzles.  In order to review what they were and talk about them.  But not to provide tutorials or code... there are tutorial posts, megathreads, and repos for that.  I did [open up this for discussion a few days ago](https://www.reddit.com/r/adventofcode/comments/1pys4ja/an_idea_for_2026_review_all_the_previous_problems/), and I've decided to see where it goes.  This first post is long to get introduction out of the way... I figure most posts are going to be fairly short (although I am far from the best writer and will have plenty of typos, dropped/wrong words, and rambling).  Leaving things more and more to other people telling their experience.

What I'm thinking about discussing is these sorts of things:

* What did I like about this puzzle? Did it serve to teach something? Was it just cool in some way?
* Stories about personal experience on the day it was solved. What you tried, any interesting things found or learned. To this end, some discussion about algorithms and languages would be fine. But, again, this wouldn't be the place for full solutions. Those should be linked. That way if anyone gets inspired by a comment to try something in a new way, they aren't overly spoiled by seeing code unless they want to see it.
* Lore. Typically when we're doing the problems in December, the actual story gets largely ignored.  I intend to pay some more attention to it.

The goal here is to keep things positive, and not to be critical.  Part of your experience of a puzzle might be a misreading, a misconception, or you finding something ambiguous.  Other people probably missed things in a different way.  Language is inexact, writing specs is hard, and puzzles are harder yet.  Because with a puzzle you need to balance not being too explicit, because that might spoil things.  So if you're going to mention that you had an issue, try to be extra polite... remember that the job of creating a good puzzle is very difficult.  It's impossible to get it perfect.

As for my background, I will not pretend to be an expert at solving problems (I got talked into trying out for the programming contest team once in University and discovered that it is very much not the way I like to code... I may be a hack, but I'm a methodical one).  It's been a long time since I was in University... my copy of Modern Operating Systems is 1st edition, and when I chanced to read some of that 25 years ago, it was pretty hilarious (there are recent editions that update things).  But it did remind me that back then I was much more focused on efficiency because CPU and memory was extra precious.  By 2001, that was much less the case (I remember the first time I realized that I could easily take a random name generator and simply dump all 4 billion names to a file and play with them).  And so I tend to do these puzzles not with an idea to be the most efficient or the best, or the most "correct" (whatever that means).  I go for simple and elegant when possible.  Sometimes doing something because it feels cool.  Since I've been doing things in multiple languages each year, that often means that I typically do a quick Perl solution first... but save some better ideas for the other languages later.  Often I accept "good enough" unless forced.  Sometimes I leave TODOs for those that rarely get done... and I figure a systematic review of those (and the code) that comes with this process will help sort some of those out.

Okay, with all that out of the way.  The ASCII art for the first year is a nice Christmas tree, and the lore is pretty simple.  We need 50 stars to power Santa's weather machine and make snow.  We'll be doing simple chores and tasks to get them.  Not a lot of story this year.

Onto the first puzzle.  Many first puzzle's of the year give you input as a list of numbers that's simple to parse.  This one is just a big string.  That's easy for high level languages that can slurp it up directly without worrying about buffers.  But fortunately in this case, the actual problem at hand can be easily done by streaming the input one character at a time... so low level languages can just stream it one character at a time without worrying about a buffer (if they choose to).  This means that it's always very simple to parse, and that's always good in the first puzzle in any year.

The puzzle itself involves parenthesis (and the title alludes to the fact that Lisp is famous for being filled with parens... so much so that some flavours have a "super-paren", where you can use \`\]\` to close all opens).  Normally when working with nested structures and data, you might have an open be a push on a stack and a close is a pop (or using recursion, which is the same thing but using the process stack).  But there's no work to do, and so we're just tracking the size of the stack, and in part 2 finding where it underflows.  So no actual stack needed, and the puzzle text is saying exactly how to do that framed as going up and down an elevator.  So no one needs to think about that at all (just stream the input and follow the instructions and it will work fine).  But I still do, because I like stacks (and have a fondness for concatenative stack languages... this puzzle is very simple and short to do in `dc`after converting the input into numbers).

But another way to look at it, is that the first part is just calculating the difference of `open - close`parens.  And since close is just `length - open` (having been careful to make sure there's no newline)... that resolves to `2 * open - length`.  For finding the number of opens in Perl, I used the "secret" pseudo-operator `=()=` (politely called "Saturn", but it does have a more colourful meme name).  This is the scalar/list context operator... it takes the right size and puts it through a void array context, then to a scalar context to get the size.  This is useful here because directly referencing a regex match in a scalar context just treats it like a boolean (but in an array context you get a list of matches).

For part 2, we can look at it as just matching nested parens, and that can be done with regex pattern matching.  In computer science terms, regular expressions aren't supposed to do that.  But, the "regular expressions" in modern programming languages (like Perl, who started a lot of this) support things like recursion (making them a lot more powerful than just regex).  I'm not a regex master by any stretch, so I had to look up the syntax for it... and this job is an easy one to do.  Making me feel like one of those regex abusers for a moment.

So overall, this is what I consider a good puzzle, especially early on.  You can simply just follow the instructions, or you can explore other things like regex.  Very approachable for beginners and offers a tiny bit more for experienced programmers.

⇧ **4** ⇩ (75% upvoted) · 💬 **2** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1q0w6nn/2015_day_1_in_review/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1q0w6nn>

---

**💬 Comments** (4 archived; Reddit counted 2) · Sort by: **Top**

---

**[u/ednl](https://www.reddit.com/user/ednl/)** · Jan 1, 2026, 13:07 UTC

Good excuse to revisit! My solution was really short and simple: go through the file one character at a time, count "(" as +1, ")" as -1, check if the sum goes below zero & remember that index. No fuss. It ran in 77 µs for the whole program from start to finish. Respectable but not lightning fast because reading from disk byte-by-byte is slow.

So I changed two things. First a bit of a cheat: read the whole input file as one block into memory and only start the timer after that.... It makes sense if you consider the timer to be a measure of the algorithm and less of the computer or its peripherals. Especially reading from disk can dominate the timing even when it's about the least interesting part. Time went down to 6 µs.

And the second thing: I split the main loop into two parts. In the first part, only check if the basement has been reached. In the second part, only check if the end has been reached. Relatively speaking, this was another big change: time down to 1.6 µs.

https://github.com/ednl/adventofcode/blob/main/2015/01.c

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1q0w6nn/2015_day_1_in_review/nx2os70/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_nx2os70)</sub>

> **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Jan 2, 2026, 02:35 UTC
>
> Yeah, file I/O is typically the bottleneck (some libraries will buffer more for sequential calls than others, so the impact will vary).  The benefits of a stream approach is in not having to deal with the issues of buffers (size, overflow, memory).  That last bit (memory) is actually an advantage they have over things like a Perl solution that slurps whole file.  If you don't have the memory, the program dies.  A streaming approach has a very small O(1) space footprint.
>
> Of course, there's then the "puzzle context" which provides a set of assumptions and rules you can apply.  In this case, the rule is that you can "assume your input isn't special".  Other people's input will be different but have similar size, scale, distribution, and structure.  So you can use that to build a solution with assumptions that you can still feel can handle any AoC input file.  Here, you just make sure that the buffer is more than big enough for your file.
>
> But a solution that only works on your input is all that's required.  You can even do that by hand.  You just need to provide the necessary "proof of work".  Sometimes you can do that without actually calculating what the elves want.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1q0w6nn/2015_day_1_in_review/nx6pre4/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_nx6pre4)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jan 6, 2026, 16:54 UTC

My memories of this day: I didn't start Advent of Code until 2017 (which I did mostly in C); but I enjoyed it so much that I quickly did 2015 and 2016 as well (I challenged myself to learn bash better by doing all of 2015 in bash, starting with [day 1](https://repo.or.cz/aoc_eblake.git/blob/d1e0444f26ff80c348efed8f6ef646677bc1c743:/2015/advent1.sh)).  But later after working on 2019 IntCode in C, I wondered if I could implement that in m4, at which point I proceeded to solve all of 2019 in m4, and then tried to add m4 solutions to all other years, starting with 2015.  And here, in the very first puzzle of the year, was a problem that took me literally DAYS to figure out in m4, even though it had been trivial in bash: how to parse the input!  m4 is rather unforgiving of unbalanced parenthesis, and yet unbalanced parens are the crux of this puzzle.  I finally came up with a horrendous hack of using changecom long enough to slurp in the file as a comment, then translit to munge it to something I could actually operate on, for [day1.m4](https://repo.or.cz/aoc_eblake.git/blob/ce4a75663f6e564bda740d11999c9c086c8de6c5:/2015/day1.m4).  On the bright side, I have ended up reusing that (or a similar) hack on a couple other days across the 11 years to parse in other similarly evil input.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1q0w6nn/2015_day_1_in_review/ny1ag9o/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ny1ag9o)</sub>

> **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Jan 7, 2026, 01:08 UTC
>
> I used to do some stuff with m4.  I was responsible for a build system using `make` at the time.  
>
> It is fun using old tools that are specialized and not ideal for the job.  Forces you into interesting corners at times... optimal approaches might not be feasible, but you still want things to run fast enough.  
>
> This is the reason I do dc solutions.  I don't feel compelled to do every puzzle in it (sometimes the preprocessing to get dc to understand the input wouldn't leave much).  But I have decided to do all day 1s... the first day of 2023 was really fun.
>
> For this one, my processing was `tr '()' '31'`.  Yeah, I cheated a bit there by picking special values (subtract 2 from these you get 1 and -1).  Often I try to just give values and live with them.  Other languages sometimes need to deal with imperfect inputs too.  Notice that, here we are, first day ever and I'm working with a 7000 digit number.  Bignums become a handy way to handle streams.  dc also has the `~` operator which does divmod (it pushes a/b and a%b) with the mod on top, so you can rip a bignum apart chunk by chunk.  This goes backwards, so you need to reverse things for part 2.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1q0w6nn/2015_day_1_in_review/ny46x5i/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ny46x5i)</sub>
