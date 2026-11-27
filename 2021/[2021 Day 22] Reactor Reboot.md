# \[2021 Day 21\] In Review (Reactor Reboot)

`Other`

Our submarine's reactor has overloaded from the extreme conditions and needs to be rebooted.  And so we get a 3D version of the old light grid problem from day 6 of 2015... this time with only on and off instructions (no toggle, and no Ancient Nordic Elvish misinterpretation).

Part 1 gives us a small case to warm up that's very easy to brute force.  The ranges are particularly nice for languages that use that syntax for ranges:

    my ($act, $xr, $yr, $zr) = m#^(on|off) x=(.*),y=(.*),z=(.*)#;
    foreach my $x (eval $xr) {
        foreach my $y (eval $yr) {
            foreach my $z (eval $zr) {
                $Cubes{$x,$y,$z} = ($act eq 'on');
            }
        }
    }

What part 2 is apparent when you're told to ignore the last 400 lines of the input for part 1.  There could have been an additional surprise, but there isn't.  Just a lot of rules with much bigger numbers that you get to see coming.  My answer for part 2 ends up over 50-bits, which is less than the example which goes over 51.

And so, this is another one with a large spread in times to get part 2, but it's not as much as yesterday's. I managed to get in under 2 hours.  And that mostly comes down to the fact that I went with the grind I knew would work... Inclusion-Exclusion.  I remember spending a lot of time on this one making notes and diagrams on graph paper to make sure I had Inclusion-Exclusion correct before coding.  The basic idea is if two regions A and B that overlap, their intersection (A & B) will get counted twice, and so you need to exclude (subtract) that area (ie add a new cuboid of the intersection with negative weight).  If C comes along, then the region A & B & C gets counted three times, then excluded for each of the three pairs (A & B, B & C, A & C)... leaving nothing and so that intersection of A & B & C needs to be included (added) back in.  And it continues in this toggling fashion as more things overlap.

It's not the most exciting algorithm, it's really brute force grinding.  I basically keep a hash of weighted cuboids (coordinates => weight, which is 1/-1/0), then I take each of the input cuboids in turn and run them up against that growing list, taking the intersection, and if it exists, I create a new subcuboid (or add to that subcuboid if it already exists) with the negative weight of the one already in the cuboid set.  Then I do a pass to merge and prune any with 0 weight (which helps keep things down to ~3780 cuboids at the end instead of ~4250)... leaving a bunch of cuboids with weights of 1 or -1, which tells if they need to be adds or substracted.

And it was slow (I did Smalltalk first... I only did part 2 in Perl this year), but ultimately worked after some debugging against step-by-step in the small examples.  Some other tweaks and unrolling of things gets it to 15s (the Perl version is about 7s)... it ticks well enough along but really starts grinding in the 300s.  It's another input where it feels like its just at the length where things are starting to go bad for the simple approach.

Making doing something better, more optional and so I've never really thought about it.  This one was fun enough to work out a way to do with Inclusion-Exclusion.  It helped that there were smaller examples, and part 1 gave me a brute force guaranteed solver.  This really helped with implementing "off"... if this was just "on" then it's pure Inclusion-Exclusion (that's about just adding and dealing with overcounts).  At first I thought "off" would be weight -1 to start... but working on paper I quickly realized that's not right, they're weight 0.  The intersection of them with previous cuboids does affect those weights as things get turned off, but the non-intersecting bits cannot add or subtract anything (off changes on, but off from off is a no-op).

⇧ **6** ⇩ (100% upvoted) · 💬 **4** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1v3c7zc/2021_day_21_in_review_reactor_reboot/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1v3c7zc>

---

**💬 Comments** (5 archived; Reddit counted 4) · Sort by: **Top**

---

**[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Jul 22, 2026, 10:59 UTC

For [my solution](https://github.com/codewhippet/AdventOfCodeWhippet-Public/blob/main/AoC2021/Puzzle22.cpp) on this one I used an approach that I've used on a few others: map the actual co-ordinates used on each axis to a compact virtual set of co-ordinates. Then it's a case of mapping each cube into the smaller volume, performing the on/off logic on the volume, and finally calculating the *actual* size of the regions that are still on.

I also applied an arbitrary +200,000 offset to all co-ordinates to save dealing with crossing the 0 but I'm not entirely sure that made the code simpler; it probably simplified an earlier approach I was trying.

<sub>⇧ **4** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1v3c7zc/2021_day_21_in_review_reactor_reboot/oz1wgys/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oz1wgys)</sub>

> **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Jul 22, 2026, 14:18 UTC
>
> Putting some numbers to that: the compressed co-ordinate space creates a volume roughly 1,240x1,240x1,240 and the full boot-up sequence makes roughly 1,200,000,000 writes into the volume.
>
> Eats a couple of Gb and takes a few seconds to run, but it was fast to write!
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1v3c7zc/2021_day_21_in_review_reactor_reboot/oz2yiw0/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oz2yiw0)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jul 22, 2026, 12:32 UTC

This is day 22, not 21 (it's a shame reddit won't let you fix a typo in the title). And yet another day where reddit has decided I cannot see the post while logged in, even though I can copy the URL from an anonymous visit and then browse directly there. I'm getting tired of battling reddit just to see these.

This one was difficult for me, but not as difficult as day 19; I got part 1 on release day by using a double-scan-line approach (basically, copying what I did in 2015), but that was impractical for part 2, so I didn't come up with a working solution for that until the 27th. And even then, my first solution that got me the second star took over 15 minutes of runtime, in part because my scanline approach scaled horribly (at least O(n<sup>4</sup>), by looking at my loops), and in part because my 64-bit math operations on top of every one of those scanlines is slow in m4 that only has 32-bit native math. It wasn't until reading the megathread that I decided that a scanline approach was inefficient for this day, and switched to a simpler pairwise comparison of each cuboid to all later ones to do inclusion/exclusion, to get my runtime down to 2.7 seconds (no need for 64-bit math to check intersections, but only to compute volumes once the intersections are identified).  
  
One thing I did like about my original solution, though, and which still helps in my later rewrite, was dividing the input into partitions. By separating cuboids into the octant(s) they live in, sometimes by splitting a cuboid into two or four pieces (none of the part 2 cuboids split into 8 pieces: at least one of the 3 dimensions is solidly outside the part 1 region), I got 9 smaller lists of roughly 50 cuboids apiece, which in turn reduced the effort of pairwise computation between cuboids (9 \* 50\^2 is less than 450\^2 effort).

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1v3c7zc/2021_day_21_in_review_reactor_reboot/oz2c6mx/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oz2c6mx)</sub>

---

**[u/TheZigerionScammer](https://www.reddit.com/user/TheZigerionScammer/)** · Jul 28, 2026, 13:33 UTC

My solution uses a pretty simple optimization that I didn't see anyone else in the megathread or other places that discussed this problem before, and that's to go though the input backwards. Since a voxel is always on or off depending on what the last instruction for that voxel told it to do, any instruction on that voxel before its last instruction can be ignored. Otherwise [my solution](https://topaz.github.io/paste/#XQAAAQCcCgAAAAAAAAAkm4knd7YQLlLSeYcb3Rw4L0p3BWzBS5Qe4n3XqkRuwZTmx69FiAMZYgykkt8nEXr0XPcGSQSZf/Ok/FVu8ueEU357xyzeABz4UN46oeN1McLv9Bh8MQonw1Pjfp0LvABGDTbvB050JXQsS8WbnFm5duJD0dnt6JNpPDxeDb/W8+wB6HR/1vRoIYj2eaMuYTLa3Cvc390QfX/gizFPaeP117qfLlhvSK7QKtFgw4pCy/udnOB40rQOMc00JqDXXAJzNkcfipI12dOchczzOuGcD6JtYqSU7BbScR8O3UAS+pZeSOmohoYcqB0ipBeiz3rqJkR6KdNAeczGsCeAbkAgHdmQ3N9FGL0sfhpAd09DqWXtS3Z1dCNMpDJzvp2voLXUM+6LURXb1ZY+n00suHvxb04BFGSZOLx14Jucoapw1ik45ByfNH7nirf/pAwbIZm098WymmqXDfWHMgZqj4SeRQfLD7O1x112kOO5QBb2Qd3Kzi2Pq0+Cb5oubDB3iEN+OBj5nCdx+/edWD0lp/rbtj7l/gdezaiDhLXTVNkEu7NqZEhl3VX6a4CHz/45JbaH7gLfjYl2/Yo4Y8PD7vLE/qTTCDVxn55AuDlppwOYwV6i4wto+I6TadK2tTpkt2QOoBtqgYohdIZPOJ1OCGXiEYto8Bb9+SxPsaI/xnrmw/npVeAcoM++wGT+j5/z21VobgCRIV7ikjgNBcGgpuPsPkgiPHEWszcfESN/1pAwuar4oq9QxhAi8uUOyAX0Iq/POXEmcrDts15+iA/MG0sZH6ut2WS90f83/Y9OpkA7ytkFW5IL8ZQ/Im7iApKLfHlTsvbp6p/jr6K8/iOocDJO2wP1qNIRJF23/ML7BF3TiApzCcPx/lDsnewvJYjfpn9Y23Cx/G0vBD69aw3gKyOxl9uG0bafZTKlQgV9IBktWnhHe9OPqRDB5Z2UaQ0FEKueoitgM1Jf5pAbRNRLGBxyAWT9jxOQuQyijZDxkQmr2hloyF0Fpv9bLanpbW2zfJchyUtBbqjOVSt/YHJ8Wwv4+aUjlOcH/8lfpAo=) goes through the input backwards, takes each rectangular area and removes any portion of it that overlaps with a cube after it on the list, cracks it into multiple rectangular shapes if necessary, and calculates the area if it's an "on" cube and adds it to the total. This was a total headache when I did it the first time but the revised version is pretty neat and fast.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1v3c7zc/2021_day_21_in_review_reactor_reboot/p09fv5a/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_p09fv5a)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Jul 22, 2026, 14:32 UTC

I used the same idea here as on at least one previous multi-dimensional volume problem:

I split the total volume into individual rectangular blocks that only contained a single state, and I did so by, for each iteration, pick the axis with the most crossings and take the median:

Using that pick, split all volumes that straddle this plane, and recurse over the new & larger set of volumes.

For my input this resulted in 60984 calls to my partition() function and a final set of 30493 volumes, giving an answer of about 1.3e15 so close to the maximum size that can be stored exactly in the 53-bit mantissa of a double (the default Perl number format).

Runtime was 0.7 seconds, so fast enough, but just like the day before (and the next day, the 23rd) I had to take a long break between part1 and part2.

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1v3c7zc/2021_day_21_in_review_reactor_reboot/oz31qux/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oz31qux)</sub>
