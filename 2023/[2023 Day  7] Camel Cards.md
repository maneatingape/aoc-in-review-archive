# \[2023 Day 7\] In Review (Camel Cards)

`Other`

After a 5-minute airship ride (which is 2 minutes longer than The Airship Blackjack track from FFVI), we get dropped off on the edge of Desert Island.  Where an Elf on a camel asks us if we've brought the parts to fix the machines to move the rocks and filter the sand.  And so we're tasked with finding out why those have stopped, and since the journey will take a few days, we get another game.  This time it's a poker variant.

First thing I did when seeing that was check the ordering of hands for any straights/run-based hands.  And there are none to worry about.  The ordering is entirely based on sets, and bigger is better.  Ties broken by rank of the cards... but in the order listed.

The input is a list of 1000 hands, with a bid amount.  Hands will win an amount equal to this bid times their ranking in the list.  We just need to work out the rankings.  And for part 2, Jacks become Jokers and wild.  And of particular note... JJJJJ is a hand in the input (but not in the test).  It is, in fact, the only hand with five of one card naturally in my input (and so the highest ranked hand for part 1).  But part 2 has 27 five-of-kinds and it's the lowest ranked of those because it has no naturals.

And what I did was treat the hands as hexadecimal numbers with:

    $hand =~ y#AKQJT#EDCBA#;

Then I built a signature to sort on for hand ranking by counting the size of the sets and sorting them.  So a full house would be 3200000000000.  So I just sort primarily on that, and then on the hexified hand value:

    @hands = sort {$a->[1] <=> $b->[1] or hex($a->[0]) <=> hex($b->[0])} @hands;

For part 2, it was a very quick turnaround.  I made Js into 0s (to lower them below 2s):

    $hand =~ y#AKQJT#EDC0A#;

And then sorted the counts without the Js, adding them to the biggest group:

    my @str = sort {$cards{$b} <=> $cards{$a}} (2 .. 9, 'A' .. 'E');
    $cards{$str[0]} += $cards{0};

One thing to note about this is that with Perl, I had the twelve 0s so there was something to add the J count to for the JJJJJ case.  My Smalltalk solution did things differently, and I needed to add a 0 so that case had something to add to.  So that line does catch some solutions.

But part of the reason I considered hexadecimal, was because of dc... because it can handle uppercase hex digits.  So if the input was in hex, I'd be fine.  The catch is... it involves a sort.  And so I finally decided to write one, and I went with an exchange sort shuttling between the main stack and a register stack.  Because for a stack based language, that is was the obvious and simple thing to do:

    [rq] sQ
    Ll Ll                       # next (ASSUME: at least 2 hands to sort)
    [
        [
            d3R d3R             # next top -> next top top next
            !>Q                 # if top >= next, rotate next on top and quit J loop

            Sl                  # push top back on input stack
            z 1<J               # quit if out next left on stack
        ] dsJx                  # next rest

        Ll d 0<S
    ] dsSx

Next problem is the dealing with the grouping signature.  With Perl and Smalltalk it's easy to just sort the counts, but even with the sort function that's not something I wanted to do twice.  So I turned things around... I go through all the cards, and add 10<sup>count</sup> of each.  Thus a full house becomes 16<sup>3</sup> + 16<sup>2</sup> + 11 * 16<sup>0</sup> , and two pair is 2 * 16<sup>2</sup> + 1 * 16<sup>1</sup> + 10 * 16<sup>0</sup> .  Basically, a hexadecimal number where the digits are the counts of the counts.

The other main trick is what I sort... and that's the grouping, the hand, and the bid (to keep it attached to the data) stuck together in one big number: `groupings * 16^8 + hand * 16^3 + bid`.

    perl -pe'y#TJQKA#ABCDE#;$_=sprintf("%s \U%x\n",split)' <input | dc -e'16i0Sl?[rd0Sc[10~d;c1+r:cd0<C]dsCxE[d;c10r^3R+r1-d1<I]dsIx*10 5^*+1000*+Sl?z0<L]dsLx[rq]sQLlLl[[d3Rd3R!>QSlz1<J]dsJxLld0<S]dsSx1[d4R1000%*3R+r1+z2<M]dsMxrp'

    perl -pe'y#TJQKA#A1CDE#;$_=sprintf("%s \U%x\n",split)' <input | dc -e'16i[rq]sQ[rd1=Qdscrdss]sM0Sl?[rd2Sc0ss[10~d;c1+dls<Mr:cd0<C]dsCxlcd;c1;c+r:cE[d;c10r^3R+r1-d1<I]dsIx*10 5^*+1000*+Sl?z0<L]dsLxLlLl[[d3Rd3R!>QSlz1<J]dsJxLld0<S]dsSx1[d4R1000%*3R+r1+z2<M]dsMxrp'

Part 2 is longer for the handling of Jokers, but if you change the translation from 1 to J, it will do part 1.  The use of 1 instead of 0 is because we don't want to lose leading 0s, and 1 is also < 2, which is the only requirement to make Jokers count the least.

This was a fun day.

⇧ **4** ⇩ (71% upvoted) · 💬 **3** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1w9kb05/2023_day_7_in_review_camel_cards/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1w9kb05>

---

**💬 Comments** (3 archived) · Sort by: **Top**

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Sep 7, 2026, 12:17 UTC

My initial m4 solution had a list of hand-written rank tables, after doing translit(hand, hand, 12345) (all repetitions of a letter in hand mapped to the replacement digit of that letter's first appearance). For example,

    _foreach(`define(`r'', `, 7)', , 11111, 1111, 111, 11, 1, )
    _foreach(`define(`r'', `, 6)', , 11115, 11141, 11311, 12111, 12222, 1114,
      1131, 1211, 1222, 113, 121, 122, 12)

says any hand (with J removed) where the first remaining card is also present in all subsequent positions has rank 7; any hand where I find four-of-a-kind and one other card (regardless of where in the hand that other card fell) is rank 6, and so on.

After reading the megathread, I saw a clever writeup where all hands can be mapped to a numeric rank given by hash(hand) = freq(hand[0]) + freq(hand[1]) + freq(hand[2] + freq(hand[3]) + freq(hand[4]). This results in 25 for 5-of-a-kind,
17 for 4-of-a-kind, then 13, 11, 9, 7, and 5 for each lower-ranked hand type. But for some reason, I didn't feel like sorting variable-length hex digits, so my m4 solution further compressed hash(hand) to ((f0+f1+f2+f3+f4)/2-2) as a hex digit in the set {
a, 6, 4, 3, 2, 1, 0}, so that after concatenation of the hash with my hand as a hex value gave me a fixed-width six-digit hex number to sort.

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1w9kb05/2023_day_7_in_review_camel_cards/p8c8by7/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p8c8by7)</sub>

---

**[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Sep 7, 2026, 08:51 UTC

One of my favourite parts of this puzzle is that the Joker upgrade path is fixed based on the non-Joker card counts, which allows you to do some neat table-based logic:

    ...
    else if (countCounts[2] == 1)
    {
        HandType promotions[] =
        {
            HandType::OnePair,
            HandType::ThreeOfAKind,
            HandType::FourOfAKind,
            HandType::FiveOfAKind,
        };
    
        assert(h.NumJokers < sizeof(promotions) / sizeof(promotions[0]));
        h.Type = promotions[h.NumJokers];
    }
    else
    ...

I like your approach of encoding the hands into a form that sorts naturally though.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1w9kb05/2023_day_7_in_review_camel_cards/p8bh68s/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p8bh68s)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Sep 7, 2026, 09:00 UTC

My original perl started out \_very\_ slow (0.2 s?) because I re-evaluated the rank of every hand each time it was used in the sort!

Switching to my classic approach (which I reinvented back around 1983, it was obviously known at least in the 1950'ies or during the Enigma WWII decoding) of first converting every complex record to a fixed-length string, was a couple of orders of magnitude faster.

Converted to Rust, which I started to do last evening, it is very natural to use nybbles (first\_count,second\_count, followed by the rank (1..=14) of each card.

All of these are in the top 32 bits of a u64, followed by the bid amount in the lower 32 bits.

Seems to be somewhere in the sub-90 us range, so about the same as Ape?

BTW, I initially misremembered the instructions, so I wrote code to first sort each hand by the rank of the cards, this was almost 50% slower.

Finally, when looking for the longest and second-longest rank, I start at 2, then I add the joker (1) count to the longest. This means that there is no special-casing/branching to handle part2, just the initial rank\[u8;256\] table which now has 1 instead of 11 for 'J' cards.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1w9kb05/2023_day_7_in_review_camel_cards/p8bi8zr/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p8bi8zr)</sub>
