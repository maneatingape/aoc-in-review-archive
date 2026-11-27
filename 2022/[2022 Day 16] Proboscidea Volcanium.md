# \[2022 Day 16\] In Review (Proboscidea Volcanium)

`Other`

Arriving at the distress signal we find a herd of elephants, one of which has figured out how to turn on the distress signal.  Because they are in distress (as are we now)... this cave is a volcano that's about to erupt.  And our task is to take advantage of the conveniently installed pressure release system to get time to escape.

And so we have a network of pipes and valves, most of which aren't functional (and thus essentially empty corridors between interesting rooms).  My input has 61 valves, and only 15 are functional.  The input is in sentence format, so I did my usual of grabbing a line and turning it into a regex to parse:

    my ($room, $flow, $lead) = m#^Valve (\w\w) has flow rate=(\d+);.*valves? (.*)#;

First step was the usual... turn the map into a weighted graph between the interesting things.  I just threw BFS at it, as there's not that many interesting nodes (and it's also easy to code correctly from scratch).  You could through something like Floyd-Warshall if you want.

Then I did a simple recursive search of it... track which interesting spots you've been, and wander to new ones.  Collect the maximum total pressure release on the returns.  The trick is that when you enter a room (and open the valve), you add all the pressure that will be released for the remaining time.  
                                                         
    $total += $valve{$room}{flow} * (31 - $time);  # Add pressure released

No need to simulate with ticks and process the valves again and again.  Turning a valve off would clearly be a mistake, any valves that you open you want to remain open.

And looking at my personal scoreboard times, I was still not in good shape.  It took a while to get part 1 done, and then I clearly went to bed.  The next afternoon I picked it up, and I remember having slept on things I had some ideas how to add the second actor (an elephant) to the search.

Basically, what I went for was doing the full recursive search as before (on the shorter time), but building a table along the way of the best total seen for every open valve combination (we do it at every level because we have no idea what the elephant is doing yet).  This gives a table of the best possible results from opening any set of valves that can be opened in the allotted time.            
With that, I can just double loop to cover all pairs of those... finding maximum of the pairs that don't overlap on any open valve.  And initially I just used lists to track what was open, and it's plenty fast.  There is one little optimization I did to this O(n<sup>2</sup> ) search, which was to sort the sets (paths) from most to least pressure.  This way I can end things early when no remaining pairs can possible beat the best we've seen already.

But I did follow up with one using bit operations.  Which really didn't improve the speed (because it was already very fast)... it just felt a bit cleaner.  Tracking the interesting rooms with bits, so that my recursion just becomes:

    $ret = max($ret, &recurse_path($tun, $time + $turns, ($left ^ $bit), ($open | $bit), $total));

XOR removes the move (bit) from the remaining options (left), OR adds it to the set of open values, and AND comes in to check for the intersection in the final bit:

    next if ($paths[$i] & $paths[$j]);

This was a rather interesting little search problem.  We've done these before, even with multiple actors.  But the valves and getting to the right spots as soon as possible to get the most of the them is an interesting angle... more so that just the usual of minimizing steps.

⇧ **3** ⇩ (81% upvoted) · 💬 **6** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1vpovl7/2022_day_16_in_review_proboscidea_volcanium/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1vpovl7>

---

**💬 Comments** (6 archived) · Sort by: **Top**

---

**[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Aug 16, 2026, 07:48 UTC

One of the small handful of times in my all-solutions repo that I pinched someone else's approach.

I really wasn't happy with my original C# solution (that was from my first year trying AoC so there were a lot of techniques I didn't know) so I followed the approach in this post (https://www.reddit.com/r/adventofcode/comments/zo21au/comment/j0nz8df/). I always get a solution myself before looking at anyone else's solution, but I will on occasion re-do a solution if I can justify it as learning a new algorithm like Floyd-Warshall in this case (https://en.wikipedia.org/wiki/Floyd%E2%80%93Warshall_algorithm).

My Pico repo on the other hand, I've definitely had a good amount of help from the forum regulars!

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1vpovl7/2022_day_16_in_review_proboscidea_volcanium/p3zlg3t/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p3zlg3t)</sub>

---

**[u/TheZigerionScammer](https://www.reddit.com/user/TheZigerionScammer/)** · Aug 16, 2026, 08:17 UTC

This was definitely a problem that most people (myself included) made it a lot harder and more complicated than it needed to be, and was one of the few post-2021 puzzles I had to look up a solution for (the only other one I needed that for I'm sure you'll get to soon enough.) Most people that day realized how to compress the graph into the 14 or 15 relevant nodes like you did (different people reported having different number of non-zero valves) but that still meant the prospect of having to possibly search all 15! pathways through the volcano so most people including myself tried to prune that down massively by using recursive functions and dynamic programming that massively ballooned runtimes and memory usage. It wasn't until months later I came acorss a post that said that all of that suffering was unnessecary since you could basically do what you did here, just do a simple BFS across all possible pathways and because of the time limit you won't hit 15! paths, it will only be able 20000 or so, which is manageable to store and sort through. I decided [to code another solution based on that](https://topaz.github.io/paste/#XQAAAQBaEAAAAAAAAAAzHIoib6pXbueH4X9F244lVRDcOZab5q1+VXY/ex42qR7D+RTlgfiJiSLmG+j2d8fc9x9VE6AgGuDbx5ozsjLON5/jY1Lp8fNtHjaewmqVgrgmwqjYUFjXcMyG0h4/yugizPu7FgQ7kE3Ri/IDzceg5anmFYfLoMGtYBqa0eKJxQxjHCQXC9WD02oIiZFXynLriOYy29T+7gE4BfnZEXCzvl+E/D2pwpPTQ5IsDalCKschAzDxnWmRmF7PmciEebjFXXEEFiTVo+8sFWgeC4CyP5oUm1ansplenhBa3scJLpJrcN0Y7U7Thhs40WMf8TGUi51XYCoZIA8RA2GF5dEofUAze0hYGGkvpt4IdYmAB6i2F8hPVqstsWZn/5FEUHxmw+plxcSfPRSZiGfAjy8PaBWx9dZJLwM0uDoNDKd4oI4GFCmHSwiwsyJwT4iFemTc9yn3tB1ixC5c9aUuigET17Q83Bb38DCkpHhkY0xihNoydeGLiY0bpTDL6QbTBFKexBpG0QpQDfF9kV2sbzvUxVRL+1f7H9mJfbH3f/7qBjnenOclcHWRnVdiBOOw0ief+MffZl48jrqpc6wu8LttWpGdjTyRUspPnLvwyOaa0inSYFkB2k9d3/aqG0KZPgYuBLQZqr6j6VsMiOTkzV21zteU97tClqZEAWtDm8AZMqi+bO/2DtzuYqlg6uA9N/8E5/1xOiJEC+MC/ANskf+3cI2cYO27XaYDw5/igbE7sS3tvUzGD4F6RLC5lu0/6SCkI+LNNRxmgJDlIilExUKZJh5Yl8hM8lI3bQx+vx01DOTs48rICx1xgul5r/AekQZxuLhSTOKmVt38nsxZq4v7uOUNY1XC3wkRSaf0zFsabY5JQ+6ulY+GcSm69ww/qkIo1BRLIjL2Ve34k/kCyKQ6OOQEcN37GL3+SCy4hZf+KngnJoiykjOAUjSnHxRjBacZXDG31vlH0Bh3PEo8myugrQkcQv34rC4lnUszdGcW03JOKDS7+Tk1gsDBSS/wK8l3M1vCGo/3ZRsNgHj355TOrHXrw/h0QFlhrre8SGQN8pc8fM1Pthpcw8+gKhDLiWvJZk8iJySObLtPQIA/d/VkisEo9Vpv93sMqWWLGKWQj9xLD+g8kMEFYeBBK67JU/nlOXASd9MsUf3raHynhJpysjdqC/crV0GpziVVXuD5e9hCmJMZGynI8++XK4nrGSV5Xg/1QwSYkCkax8qknOEtKxgteQ3A6j1SaOe+KRj6d1SnjbBt8HMqx3A8ghheF+mSgcdcO/ZGwkZ/8zDR4ciBcQrhvpW/XIGQtU5apYaALpjByDAymnDpF8PmocgQwPM16hRQHwdY8pnxgYNOcwUwsBmCsoAqOnnXiNYG7wn6y7R+eFdPBpRi1+15y9c9XyFPTrT2/9rtq325aJXg+4Rh+UZ+BYhMlAp6FaQJHD8F8/++HRRPqf+Pi/losau9ZInGEAR36yEezSb+iDqPx8mqtfD8JfnLn6elccU8UzaSMWnGEDLRfG6CMa4tWqR2K8KDm473dENYcneQo1fzn8EeMkFqGv8B9q2NR5Ac4m30kIkx3XSYbDFoi20ssst1YpS2eiYYz3cYYrf2XsFjByDGilSANWukVXt0dJoyJ1AFz0z/cL1zpDhlBGKAsaaeIh1cIq3lHC//5T96Rw==) which works in about a second and with none of that headache from before.

After reading your writeup I realized something though, my new solution would not work on the example since it only adds a path to the list once the time limit has run out since it assumes that we won't have enough time to open all the valves, which is true in the input but not the example. I considered that I could fix this by changing it to store each path even if a player has not finished their path yet but that would have ballooned the number of entries in the final path list, defeating the point. But you brought up something I didn't consider, which is only storing the best path that opened a certain set of valves ignoring the order they were opened in, which my program doesn't do. Changing it to do so (or changing the search to a Dijkstra to get ahead of that problem entirely as well) would change that, since there would only be 2<sup>15</sup> or about 30000 maximum entries in that list.

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1vpovl7/2022_day_16_in_review_proboscidea_volcanium/p3zos8a/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p3zos8a)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Aug 16, 2026, 14:44 UTC

Looking at my code, it is mostly brute force, particularly for part2:

I started by sorting all valves into reverse flow rate order, so that the best ones would be near the top of the list, then for part2 I always picked the one with the most time remaining, trying valves in that sorted order.

I had no real caching/memoization, just a hash that remembered which valves had already been picked, while the search itself was recursive. Du to the sorted order I could relatively quickly remove tail end permutations when they no longer could beat the current best.

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1vpovl7/2022_day_16_in_review_proboscidea_volcanium/p41aeox/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p41aeox)</sub>

> **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Aug 17, 2026, 15:25 UTC
>
> I did have one performance tweak, looking for and removing symmetric paths: Whenever both actors are on the same node, they can split the remaining nodes between them instead of redoing everything twice.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1vpovl7/2022_day_16_in_review_proboscidea_volcanium/p48h8wi/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p48h8wi)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Aug 16, 2026, 17:12 UTC

This one was tough for me. I did not get my stars until January, and my initial solution took several minutes of runtime. My current incarnation (inspired by ideas on the megathread) finishes in four seconds with a dynamic programming approach; quoting my git commit "
each set of valves that can't be

visited in time can be treated the same as the maximum of any sets one smaller, using memoization to build from the bottom up." I basically assigned best times to all 2<sup>15</sup> bitsets for one actor, and then paired off complementary sets to find the maximum for two actors

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1vpovl7/2022_day_16_in_review_proboscidea_volcanium/p426u0x/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p426u0x)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Aug 17, 2026, 11:23 UTC

The storyline of this one made me laugh. I'm supposed to believe that I can teach an elephant in 4 minutes and thereby spend my next 26 minutes chasing through tunnels - when it took me well over 30 minutes to even code up a program that could even tackle the puzzle. If only my programming time were as instantaneous as this problem's timeline makes it out to be!

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1vpovl7/2022_day_16_in_review_proboscidea_volcanium/p475wbs/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p475wbs)</sub>
