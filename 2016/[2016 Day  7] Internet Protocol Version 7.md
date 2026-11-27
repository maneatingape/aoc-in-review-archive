# \[2016 Day 7\] In Review (Internet Protocol Version 7)

`Tutorial`

Today we get introduced to IPv7, where they've given up numbers for long strings of letters... at least that shouldn't run out anytime soon.  And we get a wonderful redefinition of the TLS and SSL TLAs to refer to protocols for breaking security instead of enforcing it.

As for the problem, it's pattern matching... simple ABBA and ABA/BAB stuff.  Complicated by the fact that the strings come in sections of two types and the A and B in the patterns have to be different letters.

Can this be done with big complicated regex?  Sure.  But rather that wander into that, I went for hacking together simple regex to manipulate the string and do the job.  I find this simpler, more guaranteed to work faster, and easier to read these many years later.  Trying to do too much with a single regex is how you create more problems for yourself.

First up, I separated the hypernet and supernet parts of the line (in Perl here, using # to delimit sections, because / would be a mess of "matchsticks"):

    $hyper =~ s#\[\w*\]#:#g;
    $super =~ s#\w*(\[\w+\])\w*#$1#g;

For the hyper, we're replacing the super sequences with a `:` (so that hyper blocks don't merge and have patterns match between them), and for super, I just left the brackets in for the same.

Next, we need to make sure that we don't accidentally  match AAAA or AAA.  So, to do that, just get rid of all the long runs.  Only the beginning and the end of those can ever be involved in a match.  So, we'll just replace the middle of any runs with a `:` (again, to block patterns from matching over).

    $hyper =~ s#(\w)\1{2,}#$1:$1#g;
    $super =~ s#(\w)\1{2,}#$1:$1#g;

Now, we pull out back references to do part 1 (ABBA):

    $tls++ if ($super !~ m#(\w)(\w)\2\1# and $hyper =~ m#(\w)(\w)\2\1#);

For part 2, we need ABA in one part and BAB in the other.  So we combine the parts back up with another delimiter (`=`) and match across that:

    my $joined = "$hyper=$super";
    $ssl++ if ($joined =~ m#(\w)(\w)\1.*=.*\2\1\2#);

And that's how I made a solution out of easy-ish to read regex.  Although, some more intermediate level stuff was involved, namely captures and back references, those are two very powerful tools that this demonstrates the value in knowing.  We didn't need to get into any of the really intense regex stuff (I've done that a couple times for AoC).  I really liked this problem... thinking about how to mangle the string so I could just use the simple matches I wanted.  Although, designing a state machine for this would also be good fun.

⇧ **2** ⇩ (75% upvoted) · 💬 **4** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1qy467k/2016_day_7_in_review_internet_protocol_version_7/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1qy467k>

---

**💬 Comments** (6 archived; Reddit counted 4) · Sort by: **Top**

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Feb 7, 2026, 12:51 UTC

My observations - lines range between 1 and 3 hyper regions, but every line is divided into an odd number of sections alternating between super and hyper, with no double-nesting, and always starting on super.   What's more, each section is shorter than 20 bytes.  So I got the most speed when I did a heinous abuse of translit to just open-code a transformation of each section of input into a string that I can then interpret, resulting in 20 calls to the right helper function for inspecting each window of 3 or 4 bytes; no regex required, and not quite a state machine either (perldoc even mentions that tr/// is faster than s///).

For a shorter demo, say I want to munge the input string "abcddc". I start with a template string of "do(A,B,C)do(B,C,D)do(C,D,E)do(D,E,F)do(E,F,G)" (adjust that template to match the syntax of your language, such as if you need to provide quotations to pass in character literals rather than bare letters, or trim the length of the template based on the length of the input to avoid it expanding into a call of do() with an empty argument).  Then I transliterate the template to turn ABCDEFG into the letters of my input string, which leaves all non-uppercase bytes of the template unchanged but nicely scatters the bytes of my input into multiple positions, resulting in an output string "do(a,b,c)do(b,c,d)do(c,d,d)do(d,d,c)do(d,c,)" that I can then just execute.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1qy467k/2016_day_7_in_review_internet_protocol_version_7/o42lx9a/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o42lx9a)</sub>

> **[u/ednl](https://www.reddit.com/user/ednl/)** · Feb 7, 2026, 13:29 UTC
>
> Another property of the (my) input that you might use to skip around faster: every section between brackets, both super and hyper, is always between 15 and 19 (incl) chars long.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1qy467k/2016_day_7_in_review_internet_protocol_version_7/o42ro2n/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o42ro2n)</sub>

> **[u/ednl](https://www.reddit.com/user/ednl/)** · Feb 7, 2026, 18:24 UTC
>
> Neat idea with the pos/neg line numbers or two arrays with line numbers to avoid resetting arrays between lines, but it didn't work for me with one array: supernet entries can be reset hypernet entries before the opposite patter occurs! E.g. this was one line in my input file:
>
>     ceizefidmvymvyzy[hfhhsjrogfpnpmo]rttainjzgmdphfhfh
>
> It should detect super `fhf` and hyper `hfh` but hyper `hfh` gets overwritten by super `hfh` before super `fhf` occurs. And you have to record it because hyper `fhf` can still come and super `fhf` might not.
>
> It does work with two arrays, of course. Shame, it's less elegant.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1qy467k/2016_day_7_in_review_internet_protocol_version_7/o44cpie/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o44cpie)</sub>
>
> > **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Feb 7, 2026, 19:27 UTC
> >
> > Thanks for showing a case where two arrays matter (or at a minimum, 2 bits plus a line number packed in bitfields)
> >
> > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1qy467k/2016_day_7_in_review_internet_protocol_version_7/o44pb2k/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o44pb2k)</sub>

---

**[u/Boojum](https://www.reddit.com/user/Boojum/)** · Feb 8, 2026, 05:22 UTC

Regexp seem like overkill for this.  I didn't use any at all in my solution.

For my solution, I just did a linear scan over the string while updating three flags: are we inside brackets, have we seen an ABBA while outside the brackets, and have we seen an ABBA while inside the brackets.  At each index, I'd set the first flag depending on whether I see a `[` or `]`.  Otherwise, I check if the current character and the on three characters back match, if the characters one and two back match, and if the current character and the one behind it are different.  If so, I set one of the we've seen an ABBA flags depending on if we're inside or outside.  So, I guess it would sort of be a state machine like you'd mentioned.

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1qy467k/2016_day_7_in_review_internet_protocol_version_7/o47fi6y/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o47fi6y)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Feb 11, 2026, 22:11 UTC

I also solved it in Perl, but with code similar to [u/Boojum](https://www.reddit.com/user/Boojum/) , i.e just iterating over the input while noticing any possible 3 or 4 letter matches.

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1qy467k/2016_day_7_in_review_internet_protocol_version_7/o4vnink/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o4vnink)</sub>
