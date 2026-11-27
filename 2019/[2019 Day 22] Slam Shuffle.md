# \[2019 Day 22\] In Review (Slam Shuffle)

`Other`

Today we're still in space waiting for the ship to be repairs and shuffling cards.  But we do get a fly-by of Halley's Comet (1P/Halley).  Which has passed apoapsis since this this question originally ran, and is now closer to its next appearance than its last.

Today we're getting another scrambling problem.  Part 1 with the small prime sized deck of 10007, and part 2 with a much larger (47-bit) prime.  The part 2 deck would have [a mass of about 1/1000th of Halley's Comet](https://www.wolframalpha.com/input?i=mass+of+119315717514047+playing+cards+%2F+mass+of+1P%2FHalley).

For part 1, it's easy to just manually do it, the shuffles are all simple things.  It was not lost on me that this time there wasn't a non-linear thing like a swap in there.  But I still put off doing the composition while doing a more efficient part 1 to think about if there wasn't some dynamic trick I might also be missing.

But ultimately, it came down to the fact that, this time, unlike previous scrambles, the shuffle methods are all linear and compositions of linear transformations are linear.  I remember the first math class in high school to bring that up... it was right at the end of the term and just mentioned at the very end of the term, dropped like it needed to be in the curriculum and not explored or tested.  It wasn't until years later in University that Linear Algebra made the point of how useful this is.  And this problem is also great example why.

The shuffles are (in mod p):

* deal into a new stack: -x - 1
* cut c: x - c
* deal with increment m: mx

They're all linear of the form Ax+B and when you compose them you always get some A'x+B'.

For example, composing a stack deal with an existing Ax+B:

    -(Ax+B) - 1 => -Ax + (-B-1), giving A' = -A and B' = -B-1

In general, for an Ax+B and Cx+D:

    A(Cx+D) + B => ACx + AD+B, giving A' = AC and B' = AD + B

And with a function that does that, you can compose all the shuffles listed together into one A'x+B', and then compose that with itself the number of times you want to shuffle, producing some A"x + B" representing the entire transformation.

But the number of shuffles we need to do is also a 47-bit number.  Fortunately, we can easily divide and conquer.  Because if compose the initial full shuffle with itself you get the transformation for shuffling twice.  If you compose that with itself, you get 4x, and again gets you 8x, and so on.  We've done this for previous problems before.  It just happens to be extra good here.

Because we still need to find the answer once we've got the constants for the linear transformation of all the shuffling.   Which is to say, what x for our Ax + B ≡ 2020 mod p?

    Ax + B ≡ 2020 mod p
        Ax ≡ (2020 - B) mod p
         x ≡ A^-1 * (2020 - B) mod p

That's our x, and so we're left with needing to find A<sup>-1</sup>, the multiplicative inverse of A mod p (to multiply 2020-B by).  Which is where another theorem that's immensely useful comes in: Fermat's Little.  Typically expressed as "a<sup>p</sup> ≡ a mod p" or "a<sup>p-1</sup> ≡ 1 mod p", but we want to see it as "a⸳a<sup>p-2</sup> ≡ 1 mod p" here.  Because that tells us what to multiple A by to get 1 (which is the inverse), namely A<sup>p-2</sup>.  Which can be found with the same divide and conquer we used to shuffle... the exponentiation is just composing Ax with itself p-2 times (with x=1).

I loved this little math based problem.  Linear transformations and Fermat's Little Theorem are two very useful tools to know.

⇧ **2** ⇩ (100% upvoted) · 💬 **4** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1tkfx93/2019_day_22_in_review_slam_shuffle/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1tkfx93>

---

**💬 Comments** (5 archived; Reddit counted 4) · Sort by: **Top**

---

**[u/TheZigerionScammer](https://www.reddit.com/user/TheZigerionScammer/)** · May 22, 2026, 12:18 UTC

Ahh yes, the most infamous problem on the entire website. It also holds the honor of being the only problem pre-2021 (the year I started doing Advent of Code) where I cracked and had to look up online how to solve it, but I was very proud of how far I got by simply experimenting on my own and discovered a lot about modular math on my own. The key insight that I needed to solve the problem was the bit you called "divide and conquer". I did realize that you could nest the "Ax + B" statements together to get something like A(Ax + B) + B but the variables A and B would get exponentially bigger, I didn't realize you could modulo those variables by the deck size if they got too big.

However I did have an insight that I didn't see anyone else come up with that circumvents the need to do multiplicative inverses or Fermat's Little Theorem as you used in your solution. It relied on two observations, A) That the card sequences will repeat every N-1 shuffles, where N is the number of cards in the deck (so the original deck of 10007 card would repeat every 10006 times.*) and B) When the website asks for which card ends up in position 2020 after X number of shuffles, it's the same as asking where card 2020 will end up if you shuffled backwards X number of times. I didn't reconfigure my entire deck shuffling program to shuffle backwards though, I just had it tell me what position card 2020 ended up after N - X - 1 number of shuffles, and that was the answer.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tkfx93/2019_day_22_in_review_slam_shuffle/on8ffue/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_on8ffue)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · May 22, 2026, 13:19 UTC

Ahh, this one. I solved it in C before Dec 25, but my git notes mention referring to the megathread to get unstuck, so I didn't quite get to the modular arithmetic tricks on my own by that point. But now that I've seen the trick, I can't unsee it, so there have been other modular arithmetic problems that I solved later where my experience here let me reach a solution without megathread help.

At any rate, the reason this day is memorable to me is my m4 implementation. The very first problem: m4 is capped at 32-bit signed arithmetic, and not just that, but strongly favors decimal arithmetic (everything is string based).  So implementing % 119315717514047 was not looking trivial. By this point (Jan 2020) in my m4 journey, I had already implemented 64-bit add and mul for intcode (this day even forced me to fix a bug in that implementation which my intcode had not tickled -  splitting a string such that a base-10000 chunk started with a leading 0 caused m4 to treat that chunk as octal and messed up the multiply).

But implementing bigint division in m4 was more than I wanted to tackle (among other things, it would mean extending 64-bit mul into more generic bigint mul, before even tackling the division aspect).  So with a little bit of googling at the time, I stumbled on a wikipedia article about [Montgomery Multiplication](https://en.wikipedia.org/wiki/Montgomery_modular_multiplication). I had never encountered it in my college years, but it immediately struck me as something that would fit the problem - it allows you to transform modular arithmetic from one base to another, and then with an operation named REDC (I guess Montgomery decided to perform a reduction on the word "reduce"), transform back into an answer modulo the original base. In other words, you can compute arbitrary math modulo R (where R > N), and then use REDC to convert that answer back to math modulo N, without ever actually directly dividing by N, all while exploiting that math modulo R can be easier.

So, with just the wikipedia article in hand, I proceeded to see if I could rewrite part 1 to use REDC. Of course, MOST examples of Montgomery multiplication are on powers of 2, since that's what hardware naturally does. But I was coding in m4, and my bigint library already had powers of 10000 (ie. breaking a decimal number into 4-digit chunks), so that was my end goal. I first tested things out by rewriting part 1 to do things in chunks of 1000000 (instead of computing (Ax+B) mod 10007, I computed in Montgomery space modulo 1000000 for all intermediate operations, and then did a final REDC back to base 10007 for the final answer).  And when it worked, it wasn't much longer before I also got part 2 working with R=10000000000000000.

The end result - my m4 solution solves the day in less than 1 second, and with NO / or % operator anywhere. Talk about [upping the ante](https://www.reddit.com/r/adventofcode/comments/eqn0la/2019_day_22_m4_implementation_without_division/)!

\[Side note - your browser is probably using Montgomery Multiplication as you read this over https. All modern crypto libraries require doing modular bigint math for encryption/decryption, and Montgomery Multiplication has the NICE property that you can break things down into chunks of 2\^64 to perform modular divisions much faster than by any odd number, even though encryption is based heavily on prime (and therefore odd) numbers. It ALSO has the NICE property that it can be coded to perform a constant amount of work for given input sizes, regardless of the number of 1's and 0's in the two numbers being multiplied, which prevents the TIME of the operation from becoming a side-channel leak about the CONTENTS of the operation, unlike some other bigint multiplication implementations. Just because you probably never learned it in school doesn't make it any less important!\]

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tkfx93/2019_day_22_in_review_slam_shuffle/on8qli3/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_on8qli3)</sub>

---

**[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · May 22, 2026, 17:06 UTC

You can tell by the half-actual-maths-half-home-brew in [my solution](https://github.com/codewhippet/AdventOfCodeWhippet-Public/blob/main/AoC2019/Puzzle22.cpp) that I managed to arrive at a solution myself, and I was pretty pleased with that! I do need to go back and learn the 'proper' way of doing the maths behind this one though.

I'm half way through 2017 on my all-solutions rewrite, so it'll most likely be another month or so before I get to this one.

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tkfx93/2019_day_22_in_review_slam_shuffle/ona28lq/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ona28lq)</sub>

> **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Sep 2, 2026, 12:01 UTC
>
> A massive thanks to both you [u/musifter](https://www.reddit.com/user/musifter/) and to [u/romkatv](https://www.reddit.com/user/romkatv/) whose [post](https://www.reddit.com/r/adventofcode/comments/eepz2i/2019_day_22_part_2_clean_annotated_solution_in_c/) (combined with this post) is helping me untangle a few oddities about my original solution, including why I ended up needing to build the equation in reverse compared to everyone else.
>
> Fingers crossed I can finally get rid of the 128-bit maths I ended up using!
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tkfx93/2019_day_22_in_review_slam_shuffle/p7czp7t/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p7czp7t)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · May 23, 2026, 21:04 UTC

Having worked a bit on crypto algorithms, from DES 40+ years ago to AES I knew about modular exponentiation and linear operations. This one came out quite nicely in Perl with Bigint:

    my $x = 2020;
    
    my $y = p2($x,$DECK_SIZE,@inp);
    my $z = p2($y,$DECK_SIZE,@inp);
    my $base = Math::BigInt->new($x-$y+$DECK_SIZE);
    my $a = ($y-$z) * $base->bmodinv($DECK_SIZE);
    $a = $a->bmod($DECK_SIZE);
    my $b = Math::BigInt->new($y-$a*$x);
    $b = $b->bmod($DECK_SIZE);
    my $p = $a->copy();
    my $p = $p->bmodpow($ITERATIONS,$DECK_SIZE);
    
    my $a_m1 = $a->badd(-1);
    
    $part2 = ($p*$x + ($p->badd(-1))*$a_m1->bmodinv($DECK_SIZE)*$b) % $DECK_SIZE;

  

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1tkfx93/2019_day_22_in_review_slam_shuffle/onhsry8/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_onhsry8)</sub>
