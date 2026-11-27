# \[2015 Day 21 & 22\] In Review (RPG and Wizard Simulator 20XX)

`Other`

And again we're helping another kid (Little Henry Case... I predict big things for him in about 20 years) with their Christmas present, an RPG (but not that type of RPG).  First day we do the warrior class, second day we get to do the mage.

This is a sort of problem where I look at it and say, "I'll just do the job".  I've worked on stuff like this before, I know what's important and what to focus on, so I'll just code the spec.  And then make it do the question.

The important thing with turn based RPGs is to represent the items and spells in good structures (or classes if going OO), where the basic turn order can be implemented cleanly without special cases all over the place.  It should be so clean it looks almost like pseudocode, which you definitely should make as you read the spec (do a flow chart if you want to), in order to more clearly see the order.  Because understanding the basic turn order (when things occur during a turn) is the most important thing.  When do effects go up, when do they activate, when do things go down, when are things resolved.  If there's a precedence to things to decide what choice gets made, you need to know what that is and when it applies.  Take you pseudocode/flow chart, and run through the test example to make sure you are doing the same thing and understand the how, when, and why of everything.

Fortunately, for day 21, there isn't a lot to it.  It's melee combat.  As the example shows (but doesn't explicitly state), the damage the player and boss deal doesn't change from strike to strike.  The calculation is always the same `damage - opponent's AC (minimum 1)`.  And so to determine the winner, we just need to know how many swings each needs to defeat their opponent and then compare them.  And with ties, we need to check attack precedence: attacks (which are turns in this case) are alternating, not simultaneous, and player goes first (so `==` goes to the player).  For searching the space, I just iterated over all the combinations with nested loops.

For day 22, things get more complicated because of magic.  Now we have effects with durations.  And so with Perl, I provide, as part of the definition of a spell, a subroutine to run to do the spell, and another for cleanup after if needed (it only gets used for removing the shield).  With Smalltalk I've got classes and methods doing these things to keep it out of the main turn code and make spells look the same to it.  If I was doing it in C, I probably wouldn't bother with function pointers in a struct for this.  I'd probably just create a function to execute the spell with a switch block over the types.  Still isolating the code away from the turn processing and putting in one place... the loop would just call a function like `activate_spell` making it look like pseudocode.

For finding the answer, I used recursion in Perl.  It's a ugly recursion looking at it now.  I decided to group the boss and player's turns into one big turn (where stuff, like effects, need to be duplicated because it's actually two turns).  It does an okay job, and you do get pruning once you find an answer.

For Smalltalk, I tried better because it's not as efficient a language.  And so I used a priority queue and did A* (using the bosses HP for calculating a heuristic).  Oddly enough, part 1 this was was faster than part 2, but with the Perl solution it was the other way around.  It kind of makes sense when I think about it... the extra damage probably pushes Perl's DFS type approach to possible solutions faster, and those provide pruning.  An A* is really just BFS, with some hybrid DFS behaviour to direct it.  And so the extra damage might be leading it into trouble (by surprise) and getting it so retract and fan out more.  You can push an A* with an aggressive heuristic to a solution faster for pruning, but that will lose the guarantee that the first is the best, and then you need to run out the queue to make sure.

I do like puzzles like these.  It's a light day for me, because coding to spec is something I've done a lot of.  In one sense, it's just like work, but it's just nice to be in my comfort zone.  I can relax and bang out a prototype like I would normally do.  For people that haven't worked with this sort of thing, there are going to be catches... you need to be precise about rules.  And if you don't know how to implement things cleanly or how and what to test, things can get out of hand for a beginner.  And so the lesson for them is to be extra meticulous.   But it is still coding a game-like thing.  Kid me would have been happy spending hours working on this, even if I never got search for the magic solution right.  I'd be happy just to have an interactive version and try to get the answer.

⇧ **2** ⇩ (67% upvoted) · 💬 **4** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1qiq2kt/2015_day_21_22_in_review_rpg_and_wizard_simulator/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1qiq2kt>

---

**💬 Comments** (5 archived; Reddit counted 4) · Sort by: **Top**

---

**[u/Boojum](https://www.reddit.com/user/Boojum/)** · Jan 21, 2026, 07:59 UTC

For Day 22, I did what's come to be my usual approach of just defining a big state vector and then code up the mutations that can evolve it according to the rules.

In this case, my state vector was just a tuple of:

    (spent_mana_points,
     boss_hit_points,
     player_hit_points,
     player_mana_points,
     shield_timer,
     poison_timer,
     recharge_timer,
     side_to_play)

And in this case, I used a BFS keyed on that tuple for the min-heap.  This way, it would always be exploring the options for whatever state had the lowest spent mana points so far (since we want to know how few we can spend.)  Pop a node off, apply spell effects and decrement times, then either check what moves we have available and push each one onto the heap if it's our turn, or apply the bosses damage if it's the bosses turn and push the result of that onto the heap.

It's a pretty blunt approach, but it's a framework that's served me well in other puzzles like [Not Enough Minerals](https://adventofcode.com/2022/day/19).

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1qiq2kt/2015_day_21_22_in_review_rpg_and_wizard_simulator/o0tj7ib/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o0tj7ib)</sub>

---

**[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Jan 21, 2026, 10:12 UTC

"Big complicated RPG" is one of the puzzle types I missed the most this year, but I expect they're the puzzle type that takes the most amount of time to create and validate.

I enjoy doing these ones as a straight-forward, as plain as you can make it implementation of the rules. No systems, minimal abstractions; just a tidy version of the sort of code you'd write as a teenager messing around after school.

My [solution for day 22](https://github.com/codewhippet/AdventOfCodeWhippet-Public/blob/main/AoC2015/Puzzle22.cpp) has a section that's literally 1:1 with the instructions in the puzzle text:

        ....
        // Shield costs 113 mana. It starts an effect that lasts for 6 turns. While it is active, your armor is increased by 7.
        if ((fighters[0].Mana >= 113) && (fighters[0].EffectTimers[EffectType::Shield] == 0))
        {
            vector<Fighter> newFighters = fighters;
            newFighters[0].Mana -= 113;
            newFighters[0].EffectTimers[EffectType::Shield] = 6;
            int64_t candidateCost = MinimumManaForWin(newFighters, 1, difficulty, currentManaSpend + 113, globalManaMinimum);
            minimumMana = min(minimumMana, candidateCost);
        }
        ...

It's the sort of simplicity that feels like the programming equivalent of running outside in the rain after a heatwave.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1qiq2kt/2015_day_21_22_in_review_rpg_and_wizard_simulator/o0tx5jo/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o0tx5jo)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jan 21, 2026, 23:14 UTC

Since we're reviewing these, I loaded up my git history.  It took me a while to figure out what my code was even doing (poorly commented, and using a coding style different from what I favor today - for example, a rather lame implementation of n-choose-k, and declaring temporary macros as named variables rather than just passing nameless values through as parameters).  Rather than try any pruning on day 21, I just simulated all 5\*6\*(1+6+15)=660 games, but with a score function that was able to compute the result in just one computation per game; then collected global min-max for parts 1/2 simultaneously; my m4 version runs in 60ms, so I really don't see a reason to try and further tweak it.  One possible tip for a new coder: instead of creating an array of 5 armor types and then special-casing whether armor is used, just make the array 6 elements long and add in a "none" armor with defense 0 and cost 0; similarly, if you create a placeholder ring with 0 stats, you can pass that through the rest of your code (twice for the 6-choose-0 path, once for the 6-choose-1 cases, and then not use it in the 6-choose-2 cases)

Day 22 was obviously more involved; at 1.05s runtime, I could probably go back and optimize it.  I do remember that it was worth getting my code to match the example battles before then trying to figure out how automate a search across all possible battles.  Reading my code, I see I did a breadth first search: during each game generation, I added every other possible next move to a workqueue which saved everything needed to resume the game from that point, then I ran all 1-turn games before trying any 2-turn games, and so on.  All my paths were pruned by game 13 (part 1) or 15 (part 2); tracing shows 71,339 attempts to queue up a next move, but only 32,870 distinct battles actually worth running (I did some memoization to avoid repeating a known battle configuration; packing 9 pieces of information into the hash was interesting); of those, only 28 battles across both parts produced a win (by the last game generation that I ran, I had already pruned all other potential future win scenarios as costing too much).  I'm not sure if a priority queue to visit workqueue items in a different order would help me prune more judiciously.

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1qiq2kt/2015_day_21_22_in_review_rpg_and_wizard_simulator/o0y527s/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o0y527s)</sub>

> **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jan 22, 2026, 02:39 UTC
>
> Huh. The puzzle mentions "As before, if armor (from a spell, in this case) would reduce damage below `1`, it becomes `1` instead - that is, the boss' attacks always deal at least `1` damage." But scraping the megathread, I saw mentions of 8, 9, and 10, but no mention of anyone with a boss of 7 or less (that doesn't mean one existed, but it starts to be in the realm of Eric providing a puzzle that is unintentionally easier for some players than others).  So it is only now that I noticed that my code for handling an active shield would not work correctly on a (hypothetical?) low-strength boss.
>
> At any rate, I decided to play with a priority queue for the puzzle.  To my surprise, merely adding a priority queue (all my earlier instances of queuing work by puzzle generation now queue by minimum spend), a la Dijkstra, resulted in fewer battles and still a correct answer, but longer execution time of 1.1s instead of .95s.  In other words, the overhead of my priority queue was more of a penalty than the few states that it helped me prune.  But not to fear - A\* is (often) better than Dijkstra, if you can come up with a good heuristic.  And here, I found an easy one: given the boss's current hit points, I know that the boss cannot get to zero any faster than if I were able to do maximum damage on minimum mana from here on out - if the boss has 6 or less hp, then an active poison can take him out without further spending, but more than that, I can do up to 10 damage/cast with my cheapest cast of magic missile.  So with a heuristic of spent+(bosshp+3)/10\*53, I finally logged a faster time of 750ms, now with only 41473 potential battles, only 19702 insertions to my priority queue after deduplication, and only 15074 battles processed from my workqueue before finding the minimum winning configurations.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1qiq2kt/2015_day_21_22_in_review_rpg_and_wizard_simulator/o0z64w4/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o0z64w4)</sub>

> **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jan 22, 2026, 19:48 UTC
>
> Scraping the megathread, I saw some coders complain that bosses with lower hit points and damage were actually harder than bosses with higher stats when doing a DFS search. Indeed, when I tried [implementing a dynamic programming DFS](https://repo.or.cz/aoc_eblake.git/commitdiff/cddf98a62427c6d9b2a5d502c73cb763a530013a) approach (drill all the way to leaf nodes as soon as possible, and then perform min() of each branching path and memoization to avoid repeats on the way back up), I ended up with a solution that took over 7s to complete on my low-powered boss input (compared to my A\* taking under 0.7s), but on the 71/10 boss it completed in 0.6s while my A\* solution took around 1.0s.  Eric [even mentioned](https://www.reddit.com/r/adventofcode/comments/3xspyl/comment/cy8jwau/?utm_source=share&utm_medium=web3x&utm_name=web3xcss&utm_term=1&utm_content=share_button) that he did not realize the the input files had that much disparity in runtime for that type of solution.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1qiq2kt/2015_day_21_22_in_review_rpg_and_wizard_simulator/o13th75/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o13th75)</sub>
