# \[2021 Day 21\] In Review (Dirac Dice)

`Other`

And since we have little to do while we descend, the computer challenges us to a game.  This one a roll-and-move (so maybe is should be a "game") on a circular board with special dice.  Input is just the starting squares for the two players (in a sentence format).

Part 1 just involves a deterministic die that cycles around from 1 to 100, we roll 3d100 and score the square we land on.  First to 1000 wins.  And that's a pretty easy thing to simulate.  I suppose the most interesting part is the fact the die maintains a state, which meant that in Smalltalk I used a Generator to do that which gives a stream interface to the rolls:

    Object subclass: Die100 [
        | rolls |
        Die100 class >> new  [ ^super new init ]
        init                 [ rolls := 0.  ^self ]

        stream  [ ^Generator on: [:gen | [gen yield: (rolls := rolls + 1) %% 100] repeat] ]
        rolls   [ ^rolls ]
    ]

And since this part is really simple, and the input is really just two numbers, I did do a dc solution:

    sed -e's/.*://' input | dc -f- -e'1:p0:p[lrd1+d1+d1+dsr++li;p+1-A%1+dli:pli;s+dli:sli1r-siA00>L]dSLxli;slr*p'

And since I wasn't in the position of making a fancy class where I felt I was obligated to mod return the actual rolls, I just summed the full roll counts and only modded to [1,10] for scoring.

Part 2 is where this one really gets interesting.  We get our hands on the actual quantum Dirac die.  It's only a d3, and the game is shortened to 21.  And so we start spawning Universes like that Community episode... only at massive scale.

If you do a good solution for this problem, the 3d3 roll case completes really fast.  It should easily be able to handle bigger and more dice, but that also requires using bignums to represent the answer (for the really big problems I tried, I replaced using `%` with a table, which improved speed by 10%).  The example in the problem is already 49-bits.

When looking at my times yesterday, I noticed that this one was the largest time between part 1 and 2.  I don't remember exactly what the issues where, but apparently I was working on this for a couple hours.  Which is believable.  One notable thing about this problem is that the given example involves 2.3x more games that my actual input.  There is no short and and simple example.  I'm pretty sure I was creating and testing small examples of my own by hand... but they have been lost.

For the solution, I immediately jumped to dynamic programming with tabulation.  This could have been the influence from earlier Lanternfish problems.  Because the idea with tabulation is that I take the count of games in the current state of a player (pos, score) and spread that across the multiverse by adding multiples for each of the possible rolls.

I used a table for the distribution, which I got by running a script I wrote long ago to produce histograms of dice:

      3    3.704    3.704         1  ######
      4   11.111   14.815         3  #################
      5   22.222   37.037         6  ##################################
      6   25.926   62.963         7  ########################################
      7   22.222   85.185         6  ##################################
      8   11.111   96.296         3  #################
      9    3.704  100.000         1  ######

And so the core of the spreading is:

    foreach my $ways (@roll3d3) {
        if ($score + $i >= 21) {
            $Wins[$p] += $Play[$p][$pos][$score] * $ways * $Active[!$p];
        } else {
            $next[$i][$score + $i] += $Play[$p][$pos][$score] * $ways;
            $act += $Play[$p][$pos][$score] * $ways;
        }

        $i = $i % 10 + 1;
    }

So, in the end, the code is very simple.  But I can see how it might have taken a while to get things right.  There's important details (like properly accounting for the other player's active Universes) and little off-by-one potentials.  And no simple example to check against.  We just get what's essentially a second input with an answer... some simpler examples would have been nice.  But in the end, it didn't scar me, I still have fond memories of this one.

⇧ **2** ⇩ (75% upvoted) · 💬 **10** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1v2fkm5/2021_day_21_in_review_dirac_dice/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1v2fkm5>

---

**💬 Comments** (10 archived) · Sort by: **Top**

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jul 21, 2026, 11:51 UTC

There are only 100 possible starting layouts. One of those is presented as the example (so it won't be an input), although I don't know if Eric used all the remaining ones as inputs, or if his pool of viable inputs is smaller. At any rate, with only 44k needed to compute every possible outcome for part 2, this is small enough that you _could_ design a compile-time computation of every possible answer, for an O(1) runtime that looks up the result from a precompiled table. I'm tempted to try that in Rust just to see how long the compile phase runs.

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1v2fkm5/2021_day_21_in_review_dirac_dice/oyut4r9/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oyut4r9)</sub>

> **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jul 22, 2026, 12:39 UTC
>
> >I'm tempted to try that in Rust just to see how long the compile phase runs.
>
> [https://github.com/maneatingape/advent-of-code-rust/pull/102](https://github.com/maneatingape/advent-of-code-rust/pull/102)
>
> It's crazy to see runtime plummet from 800us to 2ns, although compile time of over 10 seconds means that maneatingape probably will not apply the patch.
>
> <sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1v2fkm5/2021_day_21_in_review_dirac_dice/oz2dkt9/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oz2dkt9)</sub>
>
> > **[u/maneatingape](https://www.reddit.com/user/maneatingape/)** · Jul 22, 2026, 20:12 UTC
> >
> > It's fun pushing compile constant evaluation to the limit :)
> >
> > If you really want to stress test the compiler then [2015 Day 10](https://adventofcode.com/2015/day/10) and [2024 Day 21](https://adventofcode.com/2024/day/21) are also amenable to this pre-compiled LUT approach.
> >
> > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1v2fkm5/2021_day_21_in_review_dirac_dice/oz5bezv/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oz5bezv)</sub>

> **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Jul 21, 2026, 12:49 UTC
>
> [u/e\_blake](https://www.reddit.com/user/e_blake/) As you can see above, I didn't even consider a non-symmetrical cache, I used the quad tuple as my cache index. I also ran with a little bit of instrumentation, enough so that I can report that for my input a total of 17707 cache entries were used, with a total of 59459 lookup hits, so each entry was reused (on average) 3-4 times.
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1v2fkm5/2021_day_21_in_review_dirac_dice/oyv3ics/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oyv3ics)</sub>
>
> > **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Jul 21, 2026, 12:59 UTC
> >
> > PS. Instead of starting on a score of 0 and counting up, I started both players at 21 and counted down since this makes the exit condition fractionally faster, as well as making it easy to try the game with higher round counts. (This does require ''use bigint;'!)
> >
> > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1v2fkm5/2021_day_21_in_review_dirac_dice/oyv5hyq/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oyv5hyq)</sub>
>
> > **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Jul 21, 2026, 13:52 UTC
> >
> > Yeah, I tried a little memoized top-down version today, and my memo is also around 17-18k.  That's almost certainly why it's slower than my tabulation... which just uses a small 2x10x21 array.  It's not keeping track of everything at every point in the game.  It iterates over turns, but they're not part of the state, past turn information is discarded.
> >
> > The memoized version works okay on 3d6... in floating point.  But switch to bignums for the full answer, and all that hashing and tracking and adding kills it.  It's an order of magnitude behind tabulation in that case.
> >
> > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1v2fkm5/2021_day_21_in_review_dirac_dice/oyvgezz/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oyvgezz)</sub>

> **[u/TheZigerionScammer](https://www.reddit.com/user/TheZigerionScammer/)** · Jul 21, 2026, 13:07 UTC
>
> I actually did that on my second attempt at this problem. The result is it takes a couple seconds to find the first answer and then gets the next 99 answers almost instantly. All the hard work was already done.
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1v2fkm5/2021_day_21_in_review_dirac_dice/oyv6yts/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oyv6yts)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jul 21, 2026, 14:41 UTC

I golfed part 1 to just 159 bytes of m4, for an input file I:

    eval(define(_,`ifelse($3,,`eval($2$1),$2',$1,,`_($3,0,0,0,$5)',len($4),4,$3*3*
    $2,`_($5,$4,($3+1),_(+$2,($1+9*$3+5)%10+1))')')_(translit(include(I),:P,`,,')))

Runtime is abyssmal at 3.0s due to the position strings getting longer with each iteration (although I did have a longer solution at 195 bytes that completed in 5ms because it eval'd more often).

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1v2fkm5/2021_day_21_in_review_dirac_dice/oyvraff/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oyvraff)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Jul 21, 2026, 11:37 UTC

I used a similar approach (for part2), with a memoizing recursive step1() search function:

    my %cache = ();
    my $hits = 0;
    
    sub step1
    {
        my ($lvl, $pos1, $rest1, $pos2, $rest2) = @_;
        my $key = join(",",$pos1, $rest1, $pos2, $rest2);
        if (defined($cache{$key})) { $hits++; return split(/,/,$cache{$key}); }
    
        my ($wsum, $lsum) = (0,0);
        for (my $s = 3; $s <= 9; $s++) {
            my $sc = $steps[$s];
            my $npos = ($pos1+$s-1) % 10 + 1;
            my $r1 = $rest1-$npos;
            if ($r1 <= 0) {
                $wsum += $sc;
            }
            else {
                my ($l,$w) = step1($lvl+1,$pos2,$rest2,$npos,$r1);
                $wsum += $w*$sc;
                $lsum += $l*$sc;
            }
        }
        $cache{$key} = "$wsum,$lsum";
        return ($wsum,$lsum);
    }
    my ($w,$l) = step1(1, $op[0],21,$op[1],21);
    my $part2 = $w > $l ? $w : $l;

I see from my personal times that this one was an extreme outlier for me: I solved part1 in half an hour (after waking up at 0600, so not at my best), but then something (probably a family xc ski trip!) intervened and I only returned part2 15+ hours later! For a significant majority of the days this year my part2 rank was better than part1, but on the 21st I dropped from 3222 to 11345 (31 min to 16:10 hours).  

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1v2fkm5/2021_day_21_in_review_dirac_dice/oyuqqlr/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oyuqqlr)</sub>

---

**[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Jul 21, 2026, 20:14 UTC

I was clearly doing this one late at night while tired for [my recursive, memoised solution](https://github.com/codewhippet/AdventOfCodeWhippet-Public/blob/main/AoC2021/Puzzle21.cpp). I took the super-cautious "writing it so dumb that there's obviously no bugs" approach, so I've got a bit of code cut'n'pasted 7 times with different constants rather than faffing with a table:

        // 1 universe in which we roll 3
        ...
    
        // 3 universes in which we roll 4
        {
            GameState next = UpdateGame(current, 4);
            if (next.Scores[current.CurrentPlayer] >= 21)
            {
                numberOfWins += current.CurrentPlayer == 0 ? 3 : 0;
            }
            else
            {
                numberOfWins += 3 * Player1WinOutcomes(next);
            }
        }
    
        // 6 universes in which we roll 5
        ...
    
        // 7 universes in which we roll 6
        ...
    
        // 6 universes in which we roll 7
        ...
    
        // 3 universes in which we roll 8
        ...
    
        // 1 universe in which we roll 9
        ...

I think the only thing I did I'm pleased with is spotting that the number of player 2 wins is the same as the number of player 1 wins after swapping the players, so I didn't need to write a function that could work with either player winning; it's hard-coded for spotting player 1 wins.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1v2fkm5/2021_day_21_in_review_dirac_dice/oyxx4uz/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oyxx4uz)</sub>
