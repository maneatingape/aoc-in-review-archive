# \[2018 Day 25\] In Review (Four-Dimensional Adventure)

`Other`

And it turns out that the reindeer medicine we need is the hot chocolate we were working on 1000 years in the future.  We just need to open a portal to get it, using constellations of 4D fixed points.

And so we get a problem that's very much like Day 12 of 2017, where we were the number of disconnected subgraphs.  Only this time, the input isn't a list of edges.  But it's easy to make the graph from the points, so that's what I did.  Then I just found the subgraphs on it (with recursion).  I suppose I could have done a number of fancier things, like building and counting the constellations in one pass.  But reduction to a simpler problem is a standard problem solving technique.  It serves me well with twisty puzzles.

And so we come the end of another year.  Personally I really liked this year and don't think of it as particularly hard... but I know some people do.  But that's probably because a lot of problems were more up my alley, with lots of simulations.  Simulations can have a lot of chaos making them hard to debug if you don't get things exactly right.  Which I can certainly understand causing a lot of people to spend a lot of time on this year.

Since this was the first year I did live, I took a look at my personal leaderboard times (something I've rarely done).  I see a lot of the days (especially early on) I was starting midday.  Later on, I seem to have gone to starting at drop, and I got a bunch under 1000.  I don't do these things for speed at all (none of the times are great... I don't rush, I take my time)... so that's mostly due to a lack of people doing AoC at the time.  Still, in later years, there was typically a problem where I managed to get in the top 1000, not by being fast, but by knowing what to do and just doing it.  I think that's probably why the best part 2 ranking I had was day 23 (breaking into the top 300).  The scale of the puzzle is a bit overwhelming at first... but I immediately thought "quadtrees in 3D" and worked from there.  I might not know all the competitive tricks (I tried one competition in University and decided it was not my thing), but sometimes I have relevant experience for a problem.

⇧ **4** ⇩ (100% upvoted) · 💬 **8** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1sv97ta/2018_day_25_in_review_fourdimensional_adventure/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1sv97ta>

---

**💬 Comments** (8 archived) · Sort by: **Top**

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Apr 25, 2026, 11:31 UTC

This day has a nice speedup by switching from the naive O(n<sup>2</sup>) pairwise distance comparison of every point to instead an O(n) nearest neighbors check when you realize that the number of possible points fits in a 23<sup>4</sup> region and there are only 128 possible neigbors per point.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1sv97ta/2018_day_25_in_review_fourdimensional_adventure/oi6jikq/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oi6jikq)</sub>

> **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Apr 25, 2026, 20:00 UTC
>
> Base 23? In my input I only see single-digit numbers, so -9..9 would fit in 21 slots. Since the problem text doesn't specify any limits on (x,y,z,t) I parsed them all as i32. When I tried i8 instead the runtime was still the same, almost exactly 1 ms.
>
> My clique logic was to handle them in input order, each 4D point has an added 'parent' index (usize) which initially starts as usize::MAX.
>
>     fn discrete_sets(inp:&str) -> usize
>     {
>      let p = parser!(lines(x:i8 "," y:i8 "," z:i8 "," t:i8 =>   P4{x,y,z,t,set_number:usize::MAX}));
>      let mut points = p.parse(&inp).unwrap();
>      let mut sets = 0;
>      for i in 0..points.len() {
>       let mut parent = i;
>       sets
>     +=
>      1;
>       if points[i].set_number != usize::MAX {
>        parent = flatten(&mut points,i);
>        sets
>     -=
>      1;
>       }
>       points[i].set_number = parent;
>     
>       for j in i+1..points.len() {
>        if points[i].manhattan_dist4(&points[j]) <= 3 {
>         if points[j].set_number == usize::MAX {
>          points[j].set_number = parent;
>         }
>         else { // Merge two sets if they are disjunct
>          let jparent = flatten(&mut points, j);
>          if jparent != parent { // Pick the lowest/oldest set #!
>           if jparent < parent {
>            parent = flatten_to(&mut points, i, jparent);
>           }
>           else { //if jparent > parent {
>            parent = flatten_to(&mut points, j, parent);
>           }
>           sets
>     -=
>      1;
>          }
>         }
>        }
>       }
>      }
>      sets
>     }
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1sv97ta/2018_day_25_in_review_fourdimensional_adventure/oi98ypi/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oi98ypi)</sub>
>
> > **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Apr 25, 2026, 21:58 UTC
> >
> > The inputs are [-8, 8] - but existence checks probe [-3, 3]. So base-23 lets me create a perfect hash for all points [-11, 11] without needing to do boundary checks along the way.
> >
> > <sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1sv97ta/2018_day_25_in_review_fourdimensional_adventure/oi9vh2d/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oi9vh2d)</sub>
> >
> > > **[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Apr 26, 2026, 02:44 UTC
> > >
> > > Thanks!
> > > There are just enough points that storing them in a 4D lookup tree makes sense,  simply sorting by x would on average reduce the work by a factor of about 3, right?
> > > I want to apply some form of bitmap processing...
> > >
> > > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1sv97ta/2018_day_25_in_review_fourdimensional_adventure/oib6oo8/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oib6oo8)</sub>
> > >
> > > > **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Apr 26, 2026, 12:33 UTC
> > > >
> > > > With only 17 buckets per dimension, a radix sort with O(n) effort will beat a generic O(n log n) sort per dimension, but I'm less certain how complex a 4D lookup structure would be to make lookups of actual neighbors without any wasted lookups feasible, rather than just blindly probing all 128 possible neighbor addresses where many of the probes find nothing of interest. I also wonder if a scan line along one or two dimensions can reduce work needed along the remaining dimensions.
> > > >
> > > > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1sv97ta/2018_day_25_in_review_fourdimensional_adventure/oid7mcm/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oid7mcm)</sub>
> > > >
> > > > > **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Apr 26, 2026, 16:19 UTC
> > > > >
> > > > > I did think about that this morning but running a quick back of envelope calculation you need to bucket by at least 3 dimensions to beat 128, so I think the hash will end up quicker.
> > > > >
> > > > >
> > > > > Are you doing a DSU merge per bucket and updating the parent pointers as you go? I think it'll be pretty hard to beat converting the position to an index, as you are doing, and a couple of pointer ops.
> > > > >
> > > > > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1sv97ta/2018_day_25_in_review_fourdimensional_adventure/oieegyh/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oieegyh)</sub>
> > > > >
> > > > > > **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Apr 26, 2026, 16:47 UTC
> > > > > >
> > > > > > A DSU merge is important if the set is dynamically changing or you need a representative element of a set when given any member of the set. But for just counting the number of disjoint sets, you can go even simpler, by just using a todo queue of points transitively reachable from any arbitrary starting point that has not yet been seen in another point's set, and counting how many times you had to drain the todo queue.
> > > > > >
> > > > > > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1sv97ta/2018_day_25_in_review_fourdimensional_adventure/oiek68j/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oiek68j)</sub>

---

**[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Apr 25, 2026, 15:13 UTC

Looking back at some of the puzzles I feel like 2018 was the year that Eric really started to hit his stride with AoC puzzle making, and I get the feeling he really had some fun with them this year.

A regex that's actually a maze? Brilliant stuff.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1sv97ta/2018_day_25_in_review_fourdimensional_adventure/oi7mabq/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oi7mabq)</sub>
