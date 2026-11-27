# \[2015 Day 19\] In Review (Medicine for Rudolph)

`Other`

Today, Rudolph is sick.  And Red-Nosed Reindeer don't have regular chemistry so we're tasked with needing to manufacture custom medicine (can't we get the Blue-Nosed Reindeer to do this?).  And apparently the North Pole has a nuclear fusion/fission plant to construct molecules.  Which is odd when you think about it... but for getting noses to glow?  Why not.

And so we get given a grammar... a set of rules for turning tokens into a strings of others.  Defining what is called a "language" in Computer Science... a set of accepted strings.

Now for part 1, you take a given molecule and you want to know how many distinct molecules get produced by doing single replacements.  A small task to just apply and filter for uniqueness (ie throw in a hash set).

If that was it, this puzzle wouldn't be remembered much.  But it's one of those where people have stories.  Here is mine.

Part 2 wants you to turn an electron into a big target molecule.  I'd pretty much forgotten that it was asked that way.  Because that seems insane... wander from `e` out into an infinite language hoping to head towards a target in an ever expanding tree.  That seems overwhelming and like trouble.  First step, reverse the rules.  We'll go backwards.

Next up, I felt like being a bit of wise guy (Dragon Book is there on the shelf for later)... so I thought, "Hey, let's see what happens if we join all the rule keys into a big regex to test them all in parallel".  Basically, this:

    my $key_patt = join( '|', keys %rules );

So I could quickly:

    while (1) {
        print "$targ\n";
        if ($targ =~ s#($key_patt)#$rules{$1}#) {
            $count++;
            last if ($targ eq 'e');
        }
    }

We break when we get to 'e' or get stuck in a loop forever.  What happened:  We got stuck in a loop forever.  Not necessarily the same dead end every time, because keys in a hash come out in an arbitrary order (and with the regex greedy nature we expect one of the longest matches to get applied).  But stuck every time.

So that got me thinking, "Maybe I can still get the answer simply and quickly if I play with the order of the keys".  So I turned that `if` into a loop over a sorted list of the keys.  I decided to start with the longest keys first anyways, just to try and see what was happening.  Let's see what it does...

It worked.  And when submitted was correct.  But that's not the end of the story.  Because after that, I ran it a second time... and smacked into a dead end.  Because, you'll note there's still an arbitrary ordering.  Running it a few more times... it seemed to work maybe 1/4 of the time.

So, faced with that revelation, and being lazy, I figured, "Odds seem good... lets just take that loop and stick it a function so we can keep trying until it works!".  Of course using the same sorted list of keys for every try would result in every test being the same.  So I tossed that out (that was only there to play with the ordering).  Instead, I just grepped to get all valid rules:

    my @moves = grep { $str =~ m#$_# } keys %rules;

And then picked one at random:

    my $move = $moves[rand @moves];

Ah, Monte Carlo!

How does it fare?  Takes 1 about half of the time.  Sometimes 2-4.  Rarely 5-7.  That feels familiar, like my favourite probability distribution, the Negative Binomial.  And sure enough, a quick test of 1000 reveals:

    495 1
    259 2
    106 3
     68 4
     41 5
     18 6
      6 7
      3 8
      3 9
      1 10

About what you'd expect from "number of throws until first tails" (which is Negative Binomial).  So the largest number in N runs is going to be about lg(N), or put another way, a result of N tries is a 1 in 2<sup>N</sup> event.  So, it's never really going to take a long time.

Not the greatest solution... but a story to tell.

I did kick myself later when I saw other people's revelations.  Like, if you reverse all the strings in the input (making regex work backwards) it works.  Did that to my initial parallel approach, and, yes, it works every time.  That hints to the fact that the grammar has some important asymmetry.

And that got found by some other people, who in examining the grammar discovered a nice closed form function for the answer.  Here's the commonly linked post on that:

https://www.reddit.com/r/adventofcode/comments/3xflz8/comment/cy4etju/

I'll try to present it briefly.  There are two types of rules... those that go from 1 to 2 atoms, and those that go from 1 to more.  And the latter type, all have a similar structure.  They're got a function call like structure (which gives the directionality): F(A,B,C)... the `(`, `)` and `,` are done with the same atoms in every rule, and have no rules of their own (they are terminal tokens in the grammar).  And because of that, you can just work out the number of steps that are saved by reducing them and come up with a simple calculation (much like with escaping on day 8).

⇧ **3** ⇩ (80% upvoted) · 💬 **6** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1qgvinc/2015_day_19_in_review_medicine_for_rudolph/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1qgvinc>

---

**💬 Comments** (6 archived) · Sort by: **Top**

---

**[u/ednl](https://www.reddit.com/user/ednl/)** · Jan 19, 2026, 09:06 UTC

I don't think we ever got Eric's [promised](https://www.reddit.com/r/adventofcode/comments/3xflz8/day_19_solutions/cz72tz0/) explanation of the chemistry if this is his blog: http://hexatlas.com

1.

> Actually, there's even more of a pattern, but if you've already gotten this far, I'll wait to explain the rest in case someone wants to try to figure it out on their own. Hint: it's based in chemistry, but not the atoms you're seeing.

2.

> It is not related to a previous day.

3.

>> RNA?
>
> No, but related to organic.

4.

>> https://en.wikipedia.org/wiki/IUPAC_nomenclature_of_organic_chemistry
>
> I've never seen that before, but it's actually on the right track.

5.

> I'll reveal it during a blog series on the puzzles.

<sub>⇧ **4** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1qgvinc/2015_day_19_in_review_medicine_for_rudolph/o0g4qbj/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o0g4qbj)</sub>

> **[u/topaz2078](https://www.reddit.com/user/topaz2078/)** `(AoC creator)` · Jan 19, 2026, 20:23 UTC
>
> This is a puzzle I designed over 10 years ago, but reading the code...
>
> I believe the thing I was hinting at was that there's a further underlying structure than just the parens and commas people have already discovered. The actual production rules (before being hidden by atomic symbols) map tokens which represent the number of free connections to the left or the right of that token.
>
> The lone `e` is internally `00`, which means "zero connections to the left, zero connections to the right". The production rules all convert that into some other structure which has the same number of connections to the left and right but more going on internally:
>
> * `00 => 01-10` ("zero left / zero right" can become "zero left / one right" connected to "one left / zero right") which is meant to be a simple bond; the whole unit still has zero left and zero right connections
> * `02 => 04^(10,10)` ("zero left / two right" can become "zero left / four right" with a subtree of "one left / zero right" and "one left / zero right") which is meant to be a branching molecule; the `04` still has zero leftward connections, and it has four rightward connections minus one each from the two connected `01`s in its subtree, leaving two rightward connections
>
> I think I did this partly to make it sort of mimic chemistry and partly to give me some confidence that the resulting production rules would be sane (back when I had very little experience designing AoC puzzles).
>
> The actual atomic symbols I chose were based on the number of connections I needed and the number of free electrons the atom typically has/needs, roughly. So `01` becomes `H`, `10` becomes `F`, `02` becomes `O`, `22` becomes `Ti`, etc.
>
> I haven't tried, but I suspect it would be interesting to write a program that renders a molecule tree visually.
>
> <sub>⇧ **7** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1qgvinc/2015_day_19_in_review_medicine_for_rudolph/o0jgphy/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o0jgphy)</sub>

> **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Jan 19, 2026, 10:26 UTC
>
> I looked for that as well last year and couldn't find any trace of Eric giving the proper answer. I did wonder if it was something like [SMILES](https://en.wikipedia.org/wiki/Simplified_Molecular_Input_Line_Entry_System), which is a CFG.
>
> This puzzle was the first one to make my [Wall of Nemeses](https://github.com/codewhippet/AdventOfCodeWhippet-Public?tab=readme-ov-file#wall-of-nemeses); it took me a good two or three days to work through and get [a solution](https://github.com/codewhippet/AdventOfCodeWhippet-Public/blob/main/AoC2015/Puzzle19.cpp) which ran in a reasonable amount of time. Bit of a hacky approach that exploits the structure of the grammar to find potential join points where one token ends and another begins (although looking at the code now, I'd have to go in and debug it to remember exactly how it works!)
>
> I like the Monte Carlo approach though, there's a compact elegance about it.
>
> <sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1qgvinc/2015_day_19_in_review_medicine_for_rudolph/o0gd5ys/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o0gd5ys)</sub>

---

**[u/Boojum](https://www.reddit.com/user/Boojum/)** · Jan 19, 2026, 11:26 UTC

Looking back at my code, I solved this as a BFS, starting from the target molecule and working backwards to find a path to `e`, by applying the replacements in reverse.

For the BFS ordering, my minheap was keyed first on the length of the string, then on the number of steps to get there as the tiebreaker.  So it would try to find ways to reduce the already smallest string as much as possible.  (`hyperfine "python day19b.py < day19.txt"` tells me that it runs in ~18.6ms on my current machine, so it seems that this heuristic works efficiently enough.)

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1qgvinc/2015_day_19_in_review_medicine_for_rudolph/o0gjsvs/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o0gjsvs)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jan 19, 2026, 13:02 UTC

My tip: none of my two-letter elements had a lower-case `e`, so by first pre-processing the file to capitalize all instances of `e`, I had an easier time breaking the entire input file into element-wise chunks (both one- and two-letter elements).  My original solution in bash worked by starting with the target, and for each generation, find which grammar rules would contract that target to something shorter, considering only the rule(s) that tied for the most elements pruned off of the string in that generation (ie. a greedy algorithm), and it ran in 9 seconds.  But when I later did an m4 implementation, the allure of the closed form solution from the megathread was too great, and I was able to cut my runtime down to 35ms by merely counting capitals rather than actually doing substitutions.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1qgvinc/2015_day_19_in_review_medicine_for_rudolph/o0gwhwa/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o0gwhwa)</sub>

---

**[u/seven\_seacat](https://www.reddit.com/user/seven_seacat/)** · Jan 19, 2026, 13:34 UTC

This one gave me the shits for like six years, then I solved it one day and still don't understand how. I think I fluked it.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1qgvinc/2015_day_19_in_review_medicine_for_rudolph/o0h1mii/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o0h1mii)</sub>
