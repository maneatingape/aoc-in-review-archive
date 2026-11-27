# \[2022 Day 13\] In Review (Distress Signal)

`Other`

Having reached the top of the hill, we receive a distress signal.  But since the device is still malfunctioning, the packets are out of order.

The input for this one is like that of Snailfish numbers.  Lists of lists using a common syntax for such things, so some popular languages don't have any parsing to do.  Writing a parser for this one is slightly more complicated than the one for Snailfish numbers... empty lists exist, as does the two digit number 10.

Once you have the packet structures loaded, the problem asks essentially for a comparator and provides a nice description of what it wants.  And for part 1 it just to test it on pairs, and for part 2 it wants the position of two markers in the full list.

So, I just treated is as coding to a spec, and then:

    $part1 += $i  if (cmp_packet( $left, $right ) < 0);

    $part2 = product inc indexes {$_ == $markers[0] or $_ == $markers[1]} sort cmp_packet @input;

I didn't really spend anymore time thinking about it.  I believe the markers `[[2]]` and `[[6]]` do occur at the start of the sections that start with a 2 and  6 respectively.  And I recall some people did use that to shortcut.  But with the comparator already in hand, just using it to sort and then grabbing the indexes is so programmer efficient, that doing anything else felt like more work.  It's not like the problem is that intensive... I have a Smalltalk solution that returns almost immediately and it's just using:

    part2 := ((allPackets count: [:p | p <= pack2]) + 1) * ((allPackets count: [:p | p <= pack6]) + 2).

IE, comparing everything in the list against each of the markers and counting.

The bulk of this problem for any beginner is going to be getting that spec right (and maybe doing a parser).  And the description does include step-by-step comparisons of the test cases to verify your code against.

⇧ **3** ⇩ (100% upvoted) · 💬 **3** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1vn1px6/2022_day_13_in_review_distress_signal/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1vn1px6>

---

**💬 Comments** (3 archived) · Sort by: **Top**

---

**[u/TheZigerionScammer](https://www.reddit.com/user/TheZigerionScammer/)** · Aug 13, 2026, 11:42 UTC

This one was hilarious to me, I actually had a hell of a time because I couldn't get the comparisons with the complicated rules to work properly and made a convoluted mess that only worked because I combed through the entire input and put in exceptions and special cases as I spotted them in my code. Part 2 was easier since it was easier to simply evaluate how many items were smaller than [[6]] or smaller than [[6]] and [[2]]. I made no secret of how sloppy my code was when I submitted it to the megathread.

The hilarious part was that there was someone else who made a thread asking for advice because he didn't understand why two packets were considered to be out of order when he thought they weren't. The conversation with the commenters basically went like this:

"Why is this line out of order, it doesn't seem like that to me."

"It's not out of order, why do you think it is?"

"Because I downloaded a solution from the megathread and it said that pair was out of order."

"Well it isn't, you need to check the solution you downloaded."

And then this person PMed me, telling me that my solution had an error in it, and then I put the pieces together and asked him "Did you download my solution and used it to troubleshoot your program despite me saying how bad my own code was in the megathread?" Yeah, he did. So my code was so bad it not only messed me up it messed someone else up too.

Good times.

<sub>⇧ **4** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1vn1px6/2022_day_13_in_review_distress_signal/p3fbpfu/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p3fbpfu)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Aug 13, 2026, 10:43 UTC

My git history for this day says that the problem seemed so simple that I got both stars with golfed m4, and only then rewrote it in longhand for speed (45ms). I got my stars at 473 bytes and 3.7 seconds of execution by including an O(n<sup>2</sup>) bubble sort for `[[2]]` and `[[6]]` in part 2, then realized that just counting the comparisons of all other numbers against `2` and `6` would get the answer in much less code and O(n) time. My latest version of the golf now needs only 325 bytes and finishes in about 80ms.

    define(d,$0efine($@))d(f,$1)d(a)d(s,$0hift($@))d(c,`+0ifelse($1,$2,`c(',$1,,
    `1a(',$2,,`a(',a$1a$2,,`c(f$1,f$2,(s$1),(s$2),',a$1,,`c($1,($2),',a$2,,
    `c(($1),$2,',`+($1<$2)a(')s(s($@)))')eval(translit(_(,1,include(I)),[
    ],(,)d(a_,`) eval((1$1)*(2')d(_,`c($3,$4)*$2a$6_(c($3,2)c($4,2)$1,
    -~$2s(s(s(s($@)))))c($3,6)c($4,6)'))))

A key part of that solution is that in m4, a$1 is a call to macro `a` with no output when $1 is a `(...)` list, but an unrecognized macro name that outputs as-is if $1 is a digit.

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1vn1px6/2022_day_13_in_review_distress_signal/p3f2pj6/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p3f2pj6)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Aug 13, 2026, 10:45 UTC

My Perl parser was mostly embedded in the comp() function, it was by far the largest part of the code. Previous to that I simply had a tokenizer which split each line into separate characters before merging any string of digits into single tokens.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1vn1px6/2022_day_13_in_review_distress_signal/p3f309b/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p3f309b)</sub>
