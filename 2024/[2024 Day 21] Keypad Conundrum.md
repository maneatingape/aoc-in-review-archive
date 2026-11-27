# \[2024 Day 21\] In Review (Keypad Conundrum)

`Other`

Today we're searching Santa's Reindeer-class starship.  Unfortunately, a couple of The Historians have teleported into other parts of the ship behind doors that are locked by keypads.  And having experienced Santa's ship before, it's not surprising to find that there are a lot of hazardous areas.  And so we need to use a robot to deal with a numerical keypad in a depressurized area, and then another robot to access the panel to control that one in a radioactive area, and a second robot to access the control panel for that one in an area that's -40 degrees (which isn't so bad).  All while we direct this chain from one safe area that's packed with Historians.  And we can't just tell them what button to hit, we need to tell them how to move on the keypad grids and then to hit `A` to signal that the robot should hit the button.  For part 2 we go after the second missing Historian with a chain of 25 intermediate robots.

The input for this one is very short.  Five lines... each a three digit code to type, followed by `A`.  Because, in addition to the above, we don't know which code we need because the The Historians have forgotten.

This was the slowest part 1 submission in 2024 for me.  But a large part of that was that I spend a lot of time playing with the code to map out paths on the keypads... worrying about everything (building tables and carefully checking them).  After which I started getting weird uninitialized warnings... it turns out that will happen when the keypad has two 6s and no 8.

I know my first solution for this was initially a mess, and was using paths between buttons that avoided hitting the same one twice on the way.  As part of the cleanup I changed that to just the paths that head directly there (ie just getting all the step like patterns... these all naturally have the same length (Manhattan distance), which simplifies things a bit):

    my @steps = (($delta->[0] < 0) ? '^' : 'v', ($delta->[1] < 0) ? '<' : '>');

And then a quick BFS using those moves.

The idea being to turn:

    # Define the pads (with sentinel Xs)
    my @keypad = map {[split //]} ('789X', '456X', '123X', 'X0AX', 'XXXX');
    my @dirpad = map {[split //]} ('X^AX', '<v>X', 'XXXX');

Into a table of routes:

    my %key_route = &route_pad( \%key_loc, \@keypad );
    my %dir_route = &route_pad( \%dir_loc, \@dirpad );

Using BFS between all the starts and ends.

And for handling the chain, I went with recursion.  The main trickiness here being that one of levels is not like the others (one has a number keypad, not a direction one).  But that's easily done with selecting a table with:

    my $routes = ($depth == 0) ? \%key_route : \%dir_route;

The other trickiness being the base case... where the last in the chain just adds the length of sequence (because we get to just type directly... which I suppose means there are two levels not like the others).

The final version ended up as this (and overly fancy I'll admit):

    sub recurse_keypad {
        my ($seq, $depth) = @_;
        state %memo;

        my $routes = ($depth == 0) ? \%key_route : \%dir_route;
        my @seq = ('A', split( //, $seq ));

        $memo{$seq,$depth} //= ($depth == $Max_Depth)
                                ? sum chain { length( $routes->{$_[0],$_[1]}->[0] ) } @seq
                                : sum chain {
                                      reduce {
                                          min($a, &recurse_keypad($b, $depth+1))
                                      } (~0, $routes->{$_[0],$_[1]}->@*)
                                  } @seq;
    }

Making use of my chain iterator that works on adjacent pairs of a list.

And in the end, although part 1 took over two hours, part 2 took about 20 minutes to fix up... a bit of cleaning, upping the depth, and throwing a memo on the function for speed.  The end result is that I got part 2 in just fast enough to be top-1000 (the only time that happened in 2024 or 2023).

⇧ **5** ⇩ (86% upvoted) · 💬 **7** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1xbg2qw/2024_day_21_in_review_keypad_conundrum/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1xbg2qw>

---

**💬 Comments** (7 archived) · Sort by: **Top**

---

**[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Oct 21, 2026, 09:17 UTC

The big final boss of 2024 for me, this was the point I tapped out of solving them on the day.

First attempt I assumed that all the shortest sequences at higher levels would expand out nicely to the same cost at the lower levels, which is completely incorrect. Second attempt I tried preferentially exploring the cheaper directions, but that didn't work out. We were then called away on a family emergency so I was away from a computer until after Xmas day anyway.

The family emergency involved a lot of sitting around in hospital rooms so the one good thing about being stuck on this problem was that I was able to use this as a distraction, working through it in a (non-electronic) notebook. I did actually finally solve part 1 using pen and paper on 23rd, but it took \~1 sheet of A4 per layer of robots to keep the tabulation neat so there was no way I could attempt part 2. My final on-computer solution takes a similar approach, building the shortest costs for each pair of buttons from the bottom up, DP style.

From the file modification times in my archive it looks like I got back home on 28th and completed days 21-24 that evening, followed by day 25 on 29th. As long as I get finished before the end of the year I still consider that a successful year!

<sub>⇧ **4** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xbg2qw/2024_day_21_in_review_keypad_conundrum/19rfedjyqj6xu/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19rfedjyqj6xu)</sub>

> **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Oct 21, 2026, 11:48 UTC
>
> I agree, solving all of 2024 during 2024 is fine.
>
> I solved only a small part of 2019 during the event,  then I started in Cognite and began competing on the company leaderboard. I went back to fill in the missing 2015-2019 parts over 2021-22, as I've noted partly to teach myself Rust.
>
> <sub>⇧ **4** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xbg2qw/2024_day_21_in_review_keypad_conundrum/19rfl49c375r9/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19rfl49c375r9)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Oct 21, 2026, 07:51 UTC · edited Oct 21, 2026, 08:53 UTC

You did \_much\_ better than me [u/musifter](https://www.reddit.com/user/musifter/), this day was the nemesis of my last competitive year!

I retired from Cognite in early 2025, but this year I could still compete with the most talent-heavy company I have ever worked for (or even visited). (The founder started out by hiring more than 20 Math Olympiad gold winners and a similar amount of directly relevant PhDs, plus the 'usual suspects', i.e the people who had previously joined him on one or more of his former startups, like Fast the search company Microsoft bought for a couple of billion NOKs.)

Anyway, for all of 2024 I had just 4 days where part1 was finished after 0700 Oslo time (that is, taking more than an hour, after 0700 the rest of family in the cabin would start to wake up), this day I submitted 13:52!

I got stuck far too long in a dead end when I had persuaded myself that there would be no need to check several equally fast ways to get between two buttons, it wasn't until I simulated multiple levels by hand that I understood that they could differ in the amount of moving around a higher-level robot would have to do!

My working code has an initial search() function which calls searchdir() for all equally fast initial paths, the latter calls itself recursively, also for those equally fast paths, then when I get to the last level it simply returns a pre-cached result. All of these memoize of course.

I have several setup functions which sets up these hashes of optimal paths between buttons, these could be simple tables with an initial button face to index lookup. I also have functions that simulate a suggested path to press a button:

    sub simulate_num
    {
        my ($keys) = @_;
        my $press = '';
        my ($x,$y) = split(/,/,$numpos{'A'});
        foreach (split(//,$keys)) {
            if ($_ eq '<') { $x--; }
            elsif ($_ eq '^') { $y--; }
            elsif ($_ eq '>') {$x++; }
            elsif ($_ eq 'v') {$y++; }
            elsif ($_ eq 'A') {
                my $k = $pos2num{"$x,$y"};
                $press .= $k;
            }
            die($keys) if ($x == 0 && $y == 3);
        }
        return $press;
    }

Anyway, after nearly 8 hours, almost certainly including a long xc ski trip, it worked, and then I like you got to deliver part2 very quickly, gaining 1700 positions.

PS. The Perl code runs in 2.5 ms even on my slow computer, so I didn't really see a need for Rust here, but I guess an oxidized version of the same algorithm, with plain tables instead of hashes wherever possible, would run a couple of orders of magnitude faster? (Checking [u/maneatingape](https://www.reddit.com/user/maneatingape/) : Yes, he has 19 us here!)

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xbg2qw/2024_day_21_in_review_keypad_conundrum/19rfajjzv1xpg/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19rfajjzv1xpg)</sub>

> **[u/maneatingape](https://www.reddit.com/user/maneatingape/)** · Oct 21, 2026, 11:19 UTC · edited Oct 21, 2026, 18:43 UTC
>
> >  an oxidized version of the same algorithm, with plain tables instead of hashes wherever possible, would run a couple of orders of magnitude faster?
>
> Even for part two, the unique search space is small enough that a DFS with hashtable memoization on key `(previous, current, depth)` is plenty fast. My input gives 492 entries in the cache hashtable.
>
> <sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xbg2qw/2024_day_21_in_review_keypad_conundrum/19rfjt43lnbog/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19rfjt43lnbog)</sub>
>
> > **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Oct 21, 2026, 18:29 UTC
> >
> > Yeah, there's clearly a huge amount of redundant work when a tiny memo makes a huge difference.  The memo for my input was only 446 items.
> >
> > <sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xbg2qw/2024_day_21_in_review_keypad_conundrum/19rg2zj9gvk6b/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19rg2zj9gvk6b)</sub>
> >
> > > **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Oct 21, 2026, 19:08 UTC
> > >
> > > For the bottom-up approach there are only 625 costs for `(from, to)` pairs for all direction-pad levels (could be fewer if you have `from==to` implicit) and 121 costs for `(from, to)` pairs for the numeric pad, so even the full set of combinations is fairly small.
> > >
> > > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xbg2qw/2024_day_21_in_review_keypad_conundrum/19rg4py7ezx0g/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19rg4py7ezx0g)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Oct 21, 2026, 13:06 UTC · edited Oct 21, 2026, 15:17 UTC

This one was fun for me; while I didn't solve any of the 2024 puzzles until March 2025 (I had been busy in December), this was one that I solved on the same day I first read it, despite having two failed submission attempts (one too high when I had a copy-paste typo that accidentally visited the gap, and one too low when I ran one round too few). I took a dynamic programming approach similar to lanternfish style puzzles: once I figured out that each successive phase would visit an ever-larger string of keypresses, but that each window of two adjacent buttons produced the same optimal path in the next layer, I wrote a generator that produced the optimal path for all 11x11 numeric and 5x5 directional key combos, then calculated the list of how many times each adjacent pairing is encountered in the next layer. The overall solution runs in 20ms, requiring just 650 calls to my add64() macro and no 64-bit multiplies needed.  My generator itself is rather interesting: I called out all possible button pairings on the same row or column, all possible button pairings that must avoid a gap, and then did a transitive closure that combined any other two buttons that could both reach a common intermediate button without visiting the gap but while still favoring Left before Up or Down, and favoring Down before Right (which thereby makes it more likely to reach the second button as a side-effect of traveling from the first button back to A, for fewer direction changes and thus less expansion in later rounds).

For example, with the 5 example inputs, the first layer visits the pairs "A0" weight 29 path ALA, "02" weight 29 path AUA, "29" weight 29 path AUURA, "9A" weight 29+179+379=587 path ADDDA, and so forth; the second layer visits, among others, pair "UR" weight 29 path ADRA, pair "RR" weight 558 path AA, pair "LA" weight 1644 path ARRUA, and so on.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1xbg2qw/2024_day_21_in_review_keypad_conundrum/19rfolmuxgcf5/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_19rfolmuxgcf5)</sub>
