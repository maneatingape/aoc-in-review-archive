# \[2016 Day 9\] In Review (Explosives in Cyberspace)

`Other`

Today we find a file with a version of run-length compression that we want to decompress.  For part 1 we're told to treat run-lengths in run-lengths as normal data.  Which pretty much confirms what two is going to be... recursive run-length encoding.

The Easter Egg claims "It's the bomb!" about the version 2 format.  And it is.  About 20 years ago, I decided to create a version of John Cage's 4'33".  In order for it to be authentic, I decided that just creating the 0s with a wav RIFF header wasn't good enough, and that just recording with a microphone also seemed wrong.  So I decided to rip a copy from CD... by randomly selecting a song out of my local cddb directory with a correct number of frames.  Ripping that from the command line and having the samples clobbered to remove the "intentional" sound, created a 46M wav file.  Which compressed to 151 bytes with bzip2.  Which I did refer to as a "bomb", warning people that this bzip2 file was essentially a program to create a much larger file than you'd normally expect.  The input file here is more than twice as powerful... for my input, it'd take about 14k to 10.5G (as advertised in the problem).  If I had bothered to let it.

Naturally, I just went with calculating the length with recursion and not creating the file at all (even the problem says to do that).  The recursion for this one is slightly more interesting than most so far.  The collecting up is where the fun is.  Some sections aren't repeated and you need to sum up those lengths, and the sections that are need to be multiplied by their repeat count.  Looking at my input now, I notice that the catch for pre-run text in a string only catches a single instance... like it's a token check to make sure you did that.  I did not notice until now, I assumed it'd be more common, like the left over bits at the end... that might caught a bunch of people (one of the examples has it though).

It does occur to me that you could easily turn this into a generator and get a stream on the actual file without needing the storage for it (that's what generators are good for).

Overall, a very fun recursion problem.

⇧ **1** ⇩ (60% upvoted) · 💬 **7** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1qzyv45/2016_day_9_in_review_explosives_in_cyberspace/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1qzyv45>

---

**💬 Comments** (7 archived) · Sort by: **Top**

---

**[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Feb 9, 2026, 09:52 UTC

Looking back at this one reminds me that prior to AoC I'd always underrated scanf as a parsing tool, but it's actually got some pretty neat and powerful features. Pulling out "(MxN)" and getting the length of the parsed text is a single scanf call, which is in some ways more compact than the more 'modern' regex approach.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1qzyv45/2016_day_9_in_review_explosives_in_cyberspace/o4eq6fs/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o4eq6fs)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Feb 9, 2026, 12:36 UTC

From the problem statement:

>the computer you brought probably doesn't have enough memory to actually decompress the file

And checking my laptop:

    $ head -n1 /proc/meminfo
    MemTotal:       32603732 kB

Okay, so my computer DOES have enough memory to brute-force decompress to get an answer of only 10 or 11 G.  That still doesn't make it the smartest approach ;)

This was the first day of 2016 that required larger than 32-bit math.  At least there was fair warning about it!

And the blurb about ignoring whitespace - it turns out that the only whitespace to ignore is the trailing newline if you use the file as-is.  Depending on how your daily framework is set up, I've seen some people that prefer to blindly strip the trailing newline before passing input data to the solver, in which case there is nothing left to strip in your solution code.  Whereas I've always treated the trailing newline as part of the input stream - even on the days like day 5 where you don't have to download the file because the text portion of the input is repeated in the puzzle description itself without a direct link, the URL for a file download link is obvious enough from the other days and still works, and provides a trailing newline.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1qzyv45/2016_day_9_in_review_explosives_in_cyberspace/o4f8zam/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o4f8zam)</sub>

---

**[u/ednl](https://www.reddit.com/user/ednl/)** · Feb 9, 2026, 19:07 UTC

> Some sections aren't repeated

I don't understand what you mean by this paragraph. You mean there were repeated pieces of text? That could have been RLE'ed but weren't? But detecting that takes more effort than just plodding along and doing the same thing twice, I think. Unless there were many or they had lots of recursion.

So I don't know about summing vs. "need to be multiplied"? I did this, which was pretty straightforward I think:

    size_t decompress(const char *beg, const char *const end, const bool recurse)
    {
        size_t size = 0;
        unsigned int len, rep;
        while (beg < end) {
            while (beg < end && *beg++ != '(')
                ++size;
            if (beg < end && sscanf(beg, "%ux%u", &len, &rep) == 2) {
                while (*beg++ != ')');  // skip over the marker
                size += rep * (recurse ? decompress(beg, beg + len, true) : len);
                beg += len;
            }
        }
        return size;
    }

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1qzyv45/2016_day_9_in_review_explosives_in_cyberspace/o4hcuav/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o4hcuav)</sub>

> **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Feb 9, 2026, 20:27 UTC
>
> It means that you multiply the sections that are in runs, but you also need to detect and add in the lengths of the sections that aren't.  The point being that the collect up here isn't just a simple thing like leaf counting... it's got different sections that need different handling.  The examples make it clear that there can be bits before and after runs... it's not just runs nested in runs.  If it was, the collection would be simpler.  Not that it's overly hard to visualize, if you're used to recursion.
>
> Mine's essentially the same as yours:
>
>     sub proc_repeat {
>         my $str = shift;
>         my $len = 0;
>
>         while ($str =~ s#(\w*)\((\d+)x(\d+)\)##) {
>             my ($pre, $runlen, $times) = @{^CAPTURE};
>             $len += length( $pre ) + $times * &proc_repeat( substr($str, 0, $runlen, '') );
>         }
>         $len += length( $str );
>
>         return ($len);
>     }
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1qzyv45/2016_day_9_in_review_explosives_in_cyberspace/o4ht3sz/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o4ht3sz)</sub>
>
> > **[u/ednl](https://www.reddit.com/user/ednl/)** · Feb 9, 2026, 20:59 UTC
> >
> > Ah right, the bit I missed for my understanding was s/t like: some sequences of the input should not be repeated, or: aren't covered by repeat instructions. But yeah, that was evident both from the description, I think, and from multiple examples, so I didn't think twice about it: yes you have to count characters outside the repeat sequences too.
> >
> > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1qzyv45/2016_day_9_in_review_explosives_in_cyberspace/o4hzn6m/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o4hzn6m)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Feb 10, 2026, 15:08 UTC

I ended up solving this via a state machine that processes every input character exactly once; all iterative rather than recursive.  Rather than re-scan input characters, my state machine tracks a stack of {part2, reps, goal}, each `(` toggles whether part2 is incremented as position increases, and each `)` encountered pushes part2=0, reps=b, goal=a+pos; and then each time pos == goal, I pop that stack and fold in the updated part2.  Part 1 is only updated when the stack is empty, solving both parts in a single pass of the file.

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1qzyv45/2016_day_9_in_review_explosives_in_cyberspace/o4mj1si/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o4mj1si)</sub>

> **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Feb 10, 2026, 16:18 UTC
>
> Yep, that's the same as the recursive solution.  Recursion can always be turned into iteration... by handling the stack yourself, instead of using the process stack.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1qzyv45/2016_day_9_in_review_explosives_in_cyberspace/o4mxpci/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o4mxpci)</sub>
