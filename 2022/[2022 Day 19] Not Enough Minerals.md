# \[2022 Day 19\] In Review (Not Enough Minerals)

`Other`

Having discovered that obsidian is forming, we decide to use it to crack some geodes by building geode-cracking robots.  To get the obsidian we need obsidian-collecting robots, which need clay-collecting robots, which need ore-collecting robots.  Fortunately, we start with an ore bot, so we have initial production, but the rest requires building additional robots which cost varying amounts of materials, and can only be built one per turn.

And so we get to this problem.  This one I managed part 1 in under two hours, but part 2 took 3 more hours and is still not very good.  Part of that might have been still not feeling to great.  And cleaning it up now has made it faster (just over a minute for part 1, and half that for part 2), but I haven't had time to really work on it this month.

My initial solution was a job queue one.  With the mining at Saturn, I remembered making a mess with a recursive approach, and scrapping it for a queue.  So I decided to start there this time.  One thing I did do as part of clean up was to do a recursive version... it's not any faster, but I wanted it anyways in case I got any ideas that could use that.

In trying to get a solution, I applied heuristics.  Basically using a couple decades of German board game experience with building economic engines.  First up was realizing that you don't need to build robots past the the maximum cost for that material... because you can only build one thing a turn.  If you're producing enough ore to cover any ore cost and recoup it every turn, you don't need more... it will stack up and be worthless.  Although it's not necessary the best to max things out, in part 2, blueprint #3 in my input only wants 3 ore miners to be able to build geode crackers every turn (every other robot costs 4 ore... so this is an impact on the engine building for efficiency on the end game).

Another heuristic was a little less safe... I did some estimating on how long it would take to set up an engine to start producing geodes, and came to the conclusion that the game is probably too short to really catch up if you fall 2 geode crackers behind.  Because it could be better to be behind for a little bit to build a stronger engine... but that engine needs to be strong enough to get ahead with enough time left to make up and exceed the amount you fell back.  And going from -2 to +1 crackers with still enough time to make up all the geodes (all while the "opponent" is also building more crackers, so it's probably not just 3 you need) really doesn't seem likely.  It is a bit like  flexible version of the greedy algorithm... of always just build a cracker when you can (which IIRC some people used).  And adding that to mine, I get a tiny improvement with having both.

The one other thing I did was that if you don't build a robot in a turn, any that you could have built are removed as options on the next turn.  That sounds like greedy, but that's standard board game strategy.  If you're saving up for something you can't buy yet, that's okay (and you should buy it as soon as possible), but completely passing a turn and then turning around to build something you could have built a turn earlier... that's a mistake.

So, this one is one where I can do any of the searches reasonably fast with my solution, it's just that it asks for doing so many of them.  Which adds up.  And although my recursion has memoization (although I'm not sure how much benefit it really gives)... when the blueprints change, it needs to be reset.

⇧ **2** ⇩ (75% upvoted) · 💬 **9** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1vsex4q/2022_day_19_in_review_not_enough_minerals/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1vsex4q>

---

**💬 Comments** (9 archived) · Sort by: **Top**

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Aug 19, 2026, 11:30 UTC

This was another hard one for me where I didn't solve until January. My initial solution took minutes to run. I definitely relied on the megathread to speed it up to four seconds as I revisited it for speed. Some of those speedups come from:

Track a countdown timer and compute score as the number to focus on - every time you choose a geode cracker, you can compute its final addition to the score by which minute it enters service. Furthermore, I have at most four branches per minute, all in terms of "if I choose to build this bot type, my next branch point will be the minute after I finally had enough resources to complete that choice".

For example, if I choose the geode path at 7 minutes left, but know that my resources won't be enough to build it until 4 minutes left, I then add 3 to the score and my next decision point is at minute 3 (for this branch in the recursion, minutes 4-6 do not add any fanout).

I focused on depth first with the geode path first - this gets me to an initial (but usually not optimal) solution as soon as possible, at which all future branch points can then compare to see if they are even worth pursuing. Basically, I have a heuristic that estimates what would happen if from here on out I had infinite ore and could build another clay bot in parallel with an obsidian or geode bot for any minute remaining. This is faster to calculate than a full search and it overestimates, but lets me prune: if the estimate cannot beat my current best completion score, then this branch choice is a dead end.

There are some bots not with constructing in late stages of the game: since score only goes up for geode crackers, and there is a minimum 2-minute lag between building a bot and having its resource available, then for example a clay robot with 4 minutes left is worthless as it will not increase the resource count in time to get another geode bot.

For non-geode bots, I clamp their maximum production so that my state cache can see more duplicate states. For example, building a fifth ore bot is pointless if none of the other bots requires more than four ore, and ending minute 10 with 42 ore (because I ended up stalling for a different resource to build up high enough) can be simplified to ending with 40 (since that's the most ore I can consume from here on out).

This one is complex enough that I will probably never attempt a golfed solution.

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1vsex4q/2022_day_19_in_review_not_enough_minerals/p4llogh/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p4llogh)</sub>

---

**[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Aug 19, 2026, 08:49 UTC

Oh man, this one... My first real nemesis. [My current C++ solution](https://github.com/codewhippet/AdventOfCodeWhippet-Public/blob/main/AoC2022/Puzzle19.cpp) takes a bit over 5 minutes to run and peaks at \~1.5Gb, and since 2022 was my first year of doing AoC I really struggled to get an answer in any sort of reasonable time with my first C# solution. In the end I remember shoving the whole of part 2 in Parallel.ForEach loop and going downstairs to watch a film while it spent an hour or more working through the list.

The one good idea I had when I revisited the solution is to discard all minerals above the maximum at the end of each turn. That ends up making better use of the solution cache because it collapses many sub-states together.

I'm going to have to study Ape's heuristics when I come to this one on the Pico; I can't afford a large solution cache, so I'll have to make sure I'm exploring the solution space as efficiently as possible.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1vsex4q/2022_day_19_in_review_not_enough_minerals/p4l08b6/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p4l08b6)</sub>

> **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Aug 19, 2026, 10:12 UTC
>
> I can get a solution in \~177ms with very few states cached if I add in two extra greedy rules: always build a geode robot when you can, and if you can't then always build an obsidian robot when you can. That works for all blueprints in part 1, and for the first 3 blueprints in my list for part 2, but there 4 blueprints in my list that don't find the maximum for part 2 given that rule.
>
> I tried those out because I saw someone in the megathread had those as rules, so I'm wondering if everyone's input is nice in this regard, or if it's just fluke.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1vsex4q/2022_day_19_in_review_not_enough_minerals/p4lae30/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p4lae30)</sub>
>
> > **[u/Mmlh1](https://www.reddit.com/user/Mmlh1/)** · Aug 19, 2026, 10:49 UTC
> >
> > I suspect neither rule is necessarily correct. One of the best ways to prune iirc is to think of the maximum number of geodes you can still get in a state. You can only build one bot per turn, and each bot gives a geode every turn.
> >
> > So with one turn left, you cannot do anything by making a bot since it only makes a geode on the next turn. Two turns, you can make one bot that makes a geode for one turn. Three turns, there's at best one bot that makes a geode for two turns, and one that makes a geode for three turns. In other words, for n turns left, you can get at most 1 + 2 + ... + n - 1 geodes (plus ofc any guaranteed by bots you've already made). That's equal to n * (n - 1)/2. If you cannot beat the best found so far with that, you can prune it. Note that you don't need multiple routes getting the same score, so you can prune if this best case estimate is less than or equal to your highscore.
> >
> > And this is where your rules do come in. They're not guaranteed, but they can be heuristics! So try the routes first where you build geode bots when available, to get a decent high score first. Then you can prune much more quickly with the above rule.
> >
> > Also, another thing is that, if you wait on a turn when you could build a certain type of bot, then it's never efficient to build that bot before building any other type. You are waiting turns for no reason. Similarly, if you can buy all types of bots on a turn, there's no reason to wait.
> >
> > A more elegant way to do this, is to check which types of bots you are currently generating resources for, and instead of moving time one step forward and trying stuff, skipping time forward until you can buy each of the bots. This completely eliminates the option 'waiting' which just means a lot less storage necessary.
> >
> > Also you don't need to store your geode bot count, you can just immediately add the number of geodes they'll produce until the end of time to your total. Saves a little time and storage.
> >
> > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1vsex4q/2022_day_19_in_review_not_enough_minerals/p4lffsv/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p4lffsv)</sub>
> >
> > > **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Aug 19, 2026, 11:11 UTC
> > >
> > > Thanks, that at least justifies my scepticism about those rules!
> > >
> > > I do use triangular numbers as a heuristic for the maximum potential harvest, but it doesn't cut down the search space as much as I'll need it to. I've given [u/maneatingape](https://www.reddit.com/user/maneatingape/)'s heuristic a quick whirl and that really is the magic sauce. \~500ms without caching, and \~100ms with caching.
> > >
> > > That's with incrementing one minute at a time as well, so as you say there's plenty of performance left on the table by only searching the times when you build a robot.
> > >
> > > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1vsex4q/2022_day_19_in_review_not_enough_minerals/p4liln7/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p4liln7)</sub>
> > >
> > > > **[u/Mmlh1](https://www.reddit.com/user/Mmlh1/)** · Aug 19, 2026, 11:24 UTC
> > > >
> > > > Iirc I got a performance of like a second in Python with just triangular number heuristic, skipping ahead to build times, not storing geode bots, not building more bots of a resource than you can spend in a turn, and trying stuff in order of importance (so first explore paths where you greedily build geode bots etc).
> > > >
> > > > Important is that you use DFS or similar, BFS will get you a decent final result much too late so you cannot really prune.
> > > >
> > > > But it's been a long time so I might be a little rusty. I definitely didn't implement all of this the day of, that took me some time to implement and hear from other people.
> > > >
> > > > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1vsex4q/2022_day_19_in_review_not_enough_minerals/p4lkqi5/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p4lkqi5)</sub>
> > > >
> > > > > **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Aug 19, 2026, 17:02 UTC
> > > > >
> > > > > Okay, it looks like there are *two* magic sauces.
> > > > >
> > > > > * Skipping non-building times, triangular number heuristic: **\~94ms**
> > > > > * Skipping non-building times, Ape's heuristic: **\~3ms**
> > > > >
> > > > > No caching used.
> > > > >
> > > > > <sub>⇧ **4** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1vsex4q/2022_day_19_in_review_not_enough_minerals/p4nkkiw/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p4nkkiw)</sub>
> > > >
> > > > > **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Aug 19, 2026, 11:54 UTC
> > > > >
> > > > > That's good to know, thank you!
> > > > >
> > > > > I believe I'm doing pretty much all of those things with the exception of time jumping (the extra int for geode bots is trivial in C++ compared to Python), so it's nice to know that I should be able to get good performance with only the one structural change.
> > > > >
> > > > > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1vsex4q/2022_day_19_in_review_not_enough_minerals/p4lpm6g/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p4lpm6g)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Aug 19, 2026, 14:30 UTC

My first attempt was very slow, what I ended up with (in Perl) was a homegrown approximation to Dijkstra and/or A\*, the main idea was to use a priority queue which I weighted by this function that encodes a new entry with a combination of the various resources we need:

    sub enq
    {
        my ($pq, $t, $rore, $rclay, $robs, $rgeo, $ore, $clay, $obs, $geo, ) = ;
        my $dt = $TLIMIT-$t;
        my $pri;
        $pri = 1e12+$t*1e11-($rgeo*$dt+$geo)*1e9-($robs*$dt+$obs)*1e6-$rclay*1e5-$clay*1e4-$rore;
        $pq->insert(join(',',$t, $rore, $rclay, $robs, $rgeo, $ore, $clay, $obs, $geo, u/manu), $pri);
    }

Part1 in 1.2s, part2 significantly faster at 0.2s, so the 33% longer runtime (24 vs 32) doesn't make a huge difference for my algorithm.

As you can see above each robot is weighted by the number of ticks remaining, so how many it can produce, along with how many it/they have already produced, weighing geodes highest, then obsidian, clay and ore robots.

When evaluating each of the tasks/recipes I don't try to find any heuristics based on the relative cost of each robot type, I just run the same code.  

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1vsex4q/2022_day_19_in_review_not_enough_minerals/p4ml2b3/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p4ml2b3)</sub>
