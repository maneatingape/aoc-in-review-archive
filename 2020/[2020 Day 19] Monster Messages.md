# \[2020 Day 19\] In Review (Monster Messages)

`Other`

Having landed on the forest continent, the Elves of the MIB contact us again about their satellite... this time they think they have an image of a sea monster.  But that will have to wait until tomorrow.  Today we need deal with data corruption in the messages.

And so we get a grammar and some strings to validate against it.  Grammar rules take a non-terminal (represented by a number, starting with 0) to either a terminal ("a" or "b") or a rule or two (separated by |).  It's pretty close to [Chomsky Normal Form](https://en.wikipedia.org/wiki/Chomsky_normal_form), in that most of the rules are 2 non-terminals... but one only has rules going to 1 non-terminal (#67 in mine).  By substituting the possibilities for that rule wherever it occurs in the others (thus removing it), we can have proper  CNF when needed.  But that's only needed if you want to do an algorithm that requires it... like [CYK (Cocke–Younger–Kasami)](https://en.wikipedia.org/wiki/Cyk_algorithm) (which I did do a a version with later).

As for how I did it first.  Dynamically created regex using recursion:

    $Patt[$num] //= do {
        my @tokens = split( ' ', $Rule[$num] );
    
        my $regex = '(';
        foreach my $t (@tokens) {
            $regex .= ($t eq '|') ? '|' : &recurse_rules( $t );
        }
        $regex .= ')';
    }

A little trick I used with this is using memoization on the recursive function... not because I thought I felt I needed it for speed, but because it removed the special case of the terminal rules (I preinitialize those two rules when reading the input).  Once we have the regex for rule 0, we can just grep the matches:

    print "Part 1: ", (scalar grep { m#^@{[$Patt[0]]}$# } @sig), "\n";

Then part 2 comes along and changes two of the rules (specifically the ones only used for rule #0).  But not just a simple change... recursive rule definitions.  And I know that Perl regex can do that, but I did have to look it up that day because I typically like to keep my regex simpler.  So I just created new versions of 8 and 11, and grepped with those:

    my $patt8  = "$Patt[42]+";
    my $patt11 = "(?<ELEVEN>$Patt[42]$Patt[31]|$Patt[42](?&ELEVEN)$Patt[31])";
    
    print "Part 2: ", (scalar grep { m#^$patt8$patt11$# } @sig), "\n";

Now for Smalltalk, I did try the regex approach (Smalltalk gets to suffer because of its base-1 indexing... so I used a dictionary).  But GNU Smalltalk won't handle regex longer than 1k.

The lengths of my longest patterns are:

    0   2223
    11  1486
    31  751
    8   735
    42  733

Note that all of these are mentioned in the problem description for part 2... so these 5 are the top of the grammar tree for everyone.  The next one is only 375 characters.

So I needed to hack things to get that to work... reducing the base rules to `0: 42 42 31` for part 1 and `0: 42{n} 31{1,n-1}` for part 2.  So I generate those repeating versions of rules #42 and #31 and start testing (start matches 42 then rest matches 31) from n=2 until things are not matching (could just loop until suitable large to make extra sure).  Probable not robust, but it salvaged the work and did the job.  For reference, this is the number of matches my input gets for each n:

    [2] 160
    [3] 91
    [4] 60
    [5] 36
    [6] 10
    [7] 0

So I followed it up with an actual parser in Smalltalk using [Earley](https://en.wikipedia.org/wiki/Earley_algorithm).  And then did that for Perl as well... it's like 30x slower than regex (10x for the Smalltalk version).  As expected... a parser in an interpreter isn't going to compete with one that hands off everything to optimized compiled code.

Two days in a row of CS compiler course basic parsing.  Joy!

⇧ **2** ⇩ (100% upvoted) · 💬 **5** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1u9thgg/2020_day_19_in_review_monster_messages/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1u9thgg>

---

**💬 Comments** (7 archived; Reddit counted 5) · Sort by: **Top**

---

**[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Jun 19, 2026, 11:13 UTC

One of the puzzles on my [Wall of Nemeses](https://github.com/codewhippet/AdventOfCodeWhippet-Public#wall-of-nemeses). I absolutely brute-forced this one in the least elegant way possible: for part 1 I generate all possible strings in the grammar up front, and then check if each message appears in the set.

For part 2 I at least spotted the rule of N+1 blocks of 42 followed by N blocks of 31, but I still generated the full set of all strings from 42 and from 31 to do that check.

Since we're evaluating Claude at work (I know, I know...) I thought I'd ask it to analyse the grammar for structures that could be exploited for easier parsing. One thing it spotted, and I've since confirmed, is that for my input all non-terminals have a fixed output length. e.g. 0 will always produce strings of length 24, 11 will always produce strings of length 16, etc... I know (or at least rely on) the top level terminals 42 and 31 produce strings that are all the same lengths, so perhaps everyone's grammar has this property all the way down as well.

That does mean you can recursively ask "does terminal X appear at offset Y" and cache the results for a match check. Running on my input I'm seeing \~90-120 cached answers per message. Please excuse the extremely awful quality of this [rough and ready proof of concept](https://topaz.github.io/paste/#XQAAAQCYDQAAAAAAAAAQaJmMpkkLHqvA9aNDLBzKTiHpzcRdsEdQsf1DgotIOz6a06OtqT+rUy1p3qRukBNoBpb6gYCPdA0NLyHt1mH2LX50NasLsEVRgdRz6Ir0sKRo4L1jSu7eJGuignUH9WEy2lVqukHIajupUnlH4iqDtctPFuCJfjVyv9YlFUOaAAEpthNwCNFOHfFjNwRtpwhxro3eatGtLpRbPg0bBV8IHBsmlpY6d1064UC5fyosYWICabnYo4uCrYb2jak3ZfrBjPPuIVbhNELZtKvBA7nGcfs6gVp1OFIID59CfJEqr+qBeAtruoCmobXqcjWnQrO1/zNC84r6MIVl6tqerzcNtIc2Ql4k9mybnm0pqX0MOGftADRoakmSbpJOChPEU+rHdXWels2Udkp3LiqxRip/d5V6xTvmmSD1wXu1rpjiPR4r7ki1s+OlUU+5jRW4o6IWJJMz5B76cdPGMRYJ4g+Y3U5l7hnRoitQcFMfpk/i8YL3WyQwus6OVmF1z7B4o9L0pBX2FfVxcqmCwVQXDf3wS+4tPKIMa23uE+ac07MuTNTpJUSPPuIXITQiJl6Az7v2iOfpuPzbz62/MKZO4MrpIkx4gwaiLJ4smvLxIMqm/fDVpkzneSFEADrEw/uXL/ao5V/ADGQ/g77Fenyu8ppEkmVDjwMhg7jCN4+NQIvvECl59WxTdjgCmjNeYyM+9Px4BIuceeXZul9CnN/NClgujZtZcdocJNeFUOBMzL9A9T0khMw9jsiPDmXEtsEYgCtcGSv+2MUdmXhkQRfVeXwJMZBvKh1CfvNwTbFwR+B0OUPu0pdHhmFkBwUndM8NQgIeJl5RNb2eqUDIwiE1M0WIB6ydXODYg/slZLZw5tRXD2OaocqE2l+TSV4zNUIEW/jtNd/fx49fDwP3j3ZS1TxmXxJKZsBq/GSp48CiIw0Oi+Zajv6+2GZBSaKIYpj6dFcksWCkpXWjmxgm80XpDOPkzk0ViIAeLnw4MNGtXkbvetZRX7X6xg6WMMwEgkVxIS7CHhlp4dIAlX2LaknxCUWMZ5aSadeRhZx+01//nlU47A==), I wrote it in a hurry to just to validate the grammar findings and the approach.

I don't know how this approach compares to a decent regex engine though.

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1u9thgg/2020_day_19_in_review_monster_messages/osk0vb9/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_osk0vb9)</sub>

> **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Jun 19, 2026, 16:45 UTC
>
> Okay, I don't want to count my chickens before they've hatched, but with a quick stab at a performant version of this approach I'm seeing runtimes as low as \~260us, which compares favourably to [u/maneatingape](https://www.reddit.com/user/maneatingape/) 's benchmark time of 462us. Timing includes parsing but does not include loading the file, both parts calculated simultaneously (although splitting them wouldn't add too much on the runtime here).
>
> Usual caveats: I'm running on much newer hardware, AMD Ryzen 9 7845HX, and there's a very good chance I've got a bug that means it's only working on my input by accident.
>
> The biggest surprise is that caching the recursive call for matching a non-terminal at a given position was substantially slower than not caching at all. Part 1 was \~400us caching in a hash table, \~150us caching in a 2D array, and \~60us without caching at all.
>
> The [code](https://topaz.github.io/paste/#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) is embarrassingly messy, and I don't know enough Rust to even attempt a PR, but I figure someone might be able to thrash this one into shape if the performance is genuine.
>
> <sub>⇧ **4** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1u9thgg/2020_day_19_in_review_monster_messages/oslu2d3/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oslu2d3)</sub>
>
> > **[u/maneatingape](https://www.reddit.com/user/maneatingape/)** · Jun 19, 2026, 17:10 UTC
> >
> > Also using Claude to quickly convert your code to Rust, then benchmarking on my laptop gives 376µs, which is 80% of the time of my solution. The answer was also correct for my input.
> >
> > <sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1u9thgg/2020_day_19_in_review_monster_messages/oslzfz0/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oslzfz0)</sub>

> **[u/ednl](https://www.reddit.com/user/ednl/)** · Jun 19, 2026, 12:09 UTC
>
> I only did this one in Python, so posting runtimes doesn't mean much. I noticed a pattern for part 2 which made it run slightly faster than part 1. Four partial times and of the whole program without imports (only `re`):
>
>     Import     :   3.6 ms
>     Read+parse :   0.6 ms
>     Part 1     :   2.6 ms
>     Part 2     :   2.3 ms
>     No import  :   5.5 ms
>
> These are timings from just one run. Notes I added to explain my solution:
>
>     # My rule  0  = 8 11
>     # New rule 8  = 42 | 42 8        = 42 | 42 42 | 42 42 42 | ...
>     # New rule 11 = 42 31 | 42 11 31 = 42 31 | 42 42 31 31 | 42 42 42 31 31 31 | ...
>     # This means that my rule 0 = 42{n} 31{m}, where n>m and m>0
>     # Problem: the number of repeated group matches is not returned by Python's re.match
>     # but looking at the rule set: every match for a single rule 42 or 31 must have the same length
>     # so, "n>m" can be translated as len(42+)/len(42) > len(31+)/len(31)
>
> So I use lengths of matching subgroups from rule zero to check which messages are a match. [Source](https://github.com/ednl/adventofcode/blob/main/2020/19.py)
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1u9thgg/2020_day_19_in_review_monster_messages/osk9hx5/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_osk9hx5)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jun 19, 2026, 10:36 UTC

For my m4 code, I solved using regex in 350ms on the 19th, but it wasn't until the 24th that I got a solution that worked with just POSIX constructs (no regex), and that solution took over 7 seconds. I'd love to be able to speed that up somehow.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1u9thgg/2020_day_19_in_review_monster_messages/osjvoef/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_osjvoef)</sub>

> **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jun 21, 2026, 02:12 UTC
>
> With the hints given here, I managed to beat my regex solution. My m4 code now exploits that both r42 and r31 are fixed-length strings (5 in the part 2 example, 8 in all input files) and memoizes match results to solve the puzzle in under 90ms, no regex needed.
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1u9thgg/2020_day_19_in_review_monster_messages/osvdngb/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_osvdngb)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Jun 19, 2026, 20:13 UTC

I very clearly remember this one, particularly the hacks needed to handle part2 (I did NOT use regex), but my actual code for all 2020 puzzles after day17 is gone. I will have to check if anything survives inside an image backup I made before I retired...

Each year from 2020 to 2025 we had a private leaderboard, which we followed by a Tech Talk in January or February: The top-10 finishers on the leaderboard got to pick their favorite day and then we shared the stage taking turns to present each of those puzzles. 😄

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1u9thgg/2020_day_19_in_review_monster_messages/osn35l7/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_osn35l7)</sub>
