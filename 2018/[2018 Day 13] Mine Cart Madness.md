# \[2018 Day 13\] In Review (Mine Cart Madness)

`Other`

Today we help out with mine cart logistics of the Elven cocoa grow-op.

And so we get another problem of following ASCII art lines.  Unlike the pipes, this is a little more dense, and so we need to pay more attention to the actual characters (just go until you run into a space then look for the non-space at 90 degrees isn't going to work here).  We also have multiple mine carts that start in different locations, and are actual MObs (mobile objects) that can interact and crash into each other.

So the first thing needed to be dealt with is the fact that the mine cart locations aren't directly given... what we get is a flattened map, where the carts obscure the track underneath.  Fortunately we're told that there isn't any funny business... carts only start on straight pieces.  It's nice to not need to assume that.

In modelling the objects on the tracks there are multiple ways to go... I went with a somewhat kludgy approach for this... I just used the flat ASCII map, with the carts as moving arrows, but keeping track of the tile underneath to replace it when we move off.  I do keep track of the cart information in list of structs (position, direction, number of turns, track tile).  This gives a benefit that instead of scanning to get the carts in order, I can just sort them by position at the top of the tick loop.  There aren't a lot of carts, or a lot of ticks (for either part) so simple simulation is quick.  No need to work out cycles for a crash trillions of ticks down the road.  Tick-by-tick is fine... my final crash is a little over 10k ticks (though it is 7k ticks past the penultimate crash).

As for moving the carts, I went for my standard little approach of tracking the direction as an index into a list of directions, and ordering that list so that turns are easily done with +1 (right) and -1 (left) mod 4.

For the corners, the relationship between the angle of the "reflector" and the direction coming in follows XOR for if you want to turn left of right (this is something that comes up multiple times over the years):

    my $turn = (($track eq '/') ^ ($cart->{dir} % 2)) ? 1 : -1;
    $cart->{dir} = ($cart->{dir} + $turn) % 4;

And for the turning at junctions, since I'm using an ordered list of directions where -1 is left, and +1 is right (and +0 is straight), it's just simple modular arithmetic where we need to move the residue down from [0,2] to [-1,1]:

    $cart->{dir}   = ($cart->{dir} + $cart->{turns} - 1) % 4;
    $cart->{turns} = ($cart->{turns} + 1) % 3;

Part 2 adds the complication that we need to actually know what cart we ran into and remove them.  But, that's not hard... as there's only a handful of carts (and fewer as you go) so brute force search of the list is fine.  Changing the model so that tiles know what's on them or there's a separate cart layer would be more work than its worth just for this.

I do like these simulation puzzles, and the cases have little things to think about and implement.  You just need to understand the rules and come up with a good way to model them.

⇧ **4** ⇩ (83% upvoted) · 💬 **5** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1sk319h/2018_day_13_in_review_mine_cart_madness/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1sk319h>

---

**💬 Comments** (5 archived) · Sort by: **Top**

---

**[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Apr 13, 2026, 08:20 UTC

Oh man, this one [tripped me up](https://www.reddit.com/r/adventofcode/comments/1iwf5tk/2018_day_13_part_2_preconceptions_tripped_me_up/) so badly! Still a little salty that the simulation, when correctly implemented according to the puzzle spec, has what I consider to be a bug in it :)

It seems that puzzles from more recent years do go out of their way to specify when all movement should be simultaneous, which I very much appreciate.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1sk319h/2018_day_13_in_review_mine_cart_madness/ofwhekf/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ofwhekf)</sub>

> **[u/musifter](https://www.reddit.com/user/musifter/)** `OP` · Apr 13, 2026, 09:29 UTC
>
> Yeah, there's no way when writing a description to make sure everyone catches every detail.  You can only say that for every detail, there will exist someone that missed it.
>
> Personally, I found this one went to excruciating detail to say it wasn't simultaneous.  It even gives an example of turns (but follows it up with an example that's on ticks without really explaining that this example isn't the same timewise, and it's there for a different purpose).  Simultaneous movement would open up special cases where carts could go through each other... or do they crash?  And if so, where?  It's important because part 1 wants to know.  So I even double checked.  It was too crucial to assume anything.
>
> Movement order is a critical thing... I've worked on turn/tile based games and played enough of them to understand how important it is.  And certainly played enough DROD, that I'm used to seeing different behaviours from different directions... go one way and the roaches stay together, go the other, and they slowly get pulled apart because of movement order.  There are puzzles based on this.  DROD prepared me so much for these simulations... I know exactly what questions to ask, what details to check, and what to test.
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1sk319h/2018_day_13_in_review_mine_cart_madness/ofwow05/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ofwow05)</sub>
>
> > **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Apr 13, 2026, 09:59 UTC
> >
> > True, I hadn't even considered the annoying edge case that would crop up with simultaneous movement:
> >
> >     -><-
> >
> > This makes me slightly less salty about it :)
> >
> > <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1sk319h/2018_day_13_in_review_mine_cart_madness/ofwsah3/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ofwsah3)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Apr 13, 2026, 10:19 UTC

I cut my runtime on part 2 in half when I switched each tick from sorting all carts (including the removed ones) starting from their original order to instead sorting only the remaining carts starting from their order in the previous tick. Some sort algorithms are faster on nearly-sorted inputs, and all sort algorithms are faster with fewer items to sort.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1sk319h/2018_day_13_in_review_mine_cart_madness/ofwum10/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ofwum10)</sub>

> **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Apr 13, 2026, 11:11 UTC
>
> When I re-do this one later in the year I'm considering maintaining a sorted list of active carts per line to see if it accelerates the collision checks.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1sk319h/2018_day_13_in_review_mine_cart_madness/ofx1jtl/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ofx1jtl)</sub>
