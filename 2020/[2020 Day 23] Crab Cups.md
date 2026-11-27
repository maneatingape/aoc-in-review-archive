# \[2020 Day 23\] In Review (Crab Cups)

`Other`

Still on the raft, our friendly crab has returned the favour with a game of its own.  And it is a game involving a ring, much like the Elves like to play.

Reading this one, I was happy because I don't get to do linked structures that often, and this is a ring.  Of course, like many such problems in AoC, I didn't actually use pointers, just an array where each element is the index that that position points to (the index serves as the data).  Then you just need iterate grabbing three cups, finding the destination (avoid collisions), and relink the section in:

    ($ring[$curr], $ring[$tail], $ring[$dest]) = ($ring[$tail], $ring[$dest], $ring[$curr]);

It's easy to get right if you make a diagram:

    Before:
    -> curr -> one -> two -> tail -> next ->

              -> dest -> dnext ->

    After:
         +--------------------------------+
         |                                v
    -> curr      one -> two -> tail      next -> 
                  ^              |
                  |              v
              -> dest          dnext ->

In this case, the pointer from curr points to what tail was point to, dest to what curr was, and tail to what dest was.  I scribbled this on a pad to help visualize and make sure I got it right, and then just did the thing.

And having done the thing, it was easy to just make this do part 2, where we get a million cups and 10 million iterations.  It was a bit slow because I hadn't done anything for efficiency (part 1 used a hash to track grabbed cups).  So the solution can be easily bummed down to under 10s on the old hardware... by removing hashes and unrolling small loops (these two steps can be done concisely with an array, map, and grep... but the size is only 3):

    my $one  = $ring[$curr];
    my $two  = $ring[$one];
    my $tail = $ring[$two];

    my $dest = $curr - 1;
    while ($dest == $one or $dest == $two or $dest == $tail) {
        $dest = ($dest - 1) % 1_000_000;
    }
                                                                                                    And also removing special casing for 0 (by making that 1 million, and checking at the end when calculating the answer... because that's only once):

    print "Part 2: ", ($ring[1] || 1_000_000) * ($ring[$ring[1]] || 1_000_000), "\n";

Building that ring for part 2 was also pretty fun (0 is the tail, and it points to the head):

    my $prev = 0;
    $prev = ($ring[$prev] = $_)  foreach (@input, 10 .. 999_999, 0);

    my $curr = $ring[0];

This one was fun just for doing the linked structure, so I've never really looked further at it.  The number of hits that my input gets for the destination is about 112k, and only 187 of them have to subtract 2 (and none require more).  None hit all three.

I can see some people having some issues wrapping their head around the indirection... especially if you're trying to do it like this with an array (it might actually be simpler for some people in C with structs of data and pointer).  You need to understand when you want the pointer and not the element.  Fortunately the example is very simple with a full listing of what's supposed to happen, which is always nice if you need to debug.

⇧ **5** ⇩ (100% upvoted) · 💬 **3** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1ud8s8c/2020_day_23_in_review_crab_cups/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1ud8s8c>

---

**💬 Comments** (3 archived) · Sort by: **Top**

---

**[u/ednl](https://www.reddit.com/user/ednl/)** · Jun 23, 2026, 09:23 UTC

You recently mentioned a Van Eck-like sequence where there was no way around just doing the work, and today is another one of those. The challenge here is to come up with a clever data structure for keeping the runtime manageable, instead of a clever algorithm. I think it's right that there are few of those in a sea of the other, and maybe there could be more, but I don't think a lot of AoCers feel that way.

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1ud8s8c/2020_day_23_in_review_crab_cups/otajzyd/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_otajzyd)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jun 23, 2026, 12:30 UTC

How big is this raft, anyways? Even using shot glasses with their smaller dimensions,  you're looking at 27000 sq ft (2500 m<sup>2</sup> or 35% of a FIFA pitch) just to support those one million cups. Since that makes for one crowded raft, I compensated by minimizing my solution to 349 bytes of C89:

    a[1<<20],l=48,h=57,d,J,K,L,r=100,c,i,j,y=10;
    D(){d=d-l?d-1:h,d-J&&d-K&&d-L||D();}
    R(){for(a[i]=c;r--;)L=a[K=a[J=a[d=c]]],D(),c=a[c]=a[L],a[L]=a[d],a[d]=J;}
    main(){for(c=i=getchar();(j=getchar())>l;)a[i-l]=j-l,i=a[i]=j;
    *a=c-l++,R();for(j=l;a[j]-l;j=a[j])putchar(a[j]);
    for(l=1,h=1e6,r=y*h,i-=48;y<=h;y++)i=a[i]=y;
    c=*a,R(),printf(" %ld",1L*a[1]*a[a[1]]);}

Compiler warnings can be ignored, right?

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1ud8s8c/2020_day_23_in_review_crab_cups/otbawi2/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_otbawi2)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jun 23, 2026, 10:58 UTC

This one is the other CPU burner of 2020, requiring over 2 minutes of execution on m4 when I first solved it in 2020, because it is that expensive to create 1 million macros to track the ring structure. One of the tweaks I added later that sped up my answer to just under 70 seconds was realizing that counting up to 10 million using `incr` requires m4 to run a binary-to-decimal conversion for every iteration, which I was then passing to `ifelse` to see if iteration was complete. My rewrite created 1 thousand macros named bNnn where most of them output the decrement value (the binary-to-decimal cost is only spent once up front instead of on every iteration, and on shorter strings), then b1 was special-cased to output `0,_` where the _ can then concatenate with the next macro name to let me have a progress indicator and run 10000 rounds of decrementing from 1000 to 0 without the overhead of a conditional in the hot loop.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1ud8s8c/2020_day_23_in_review_crab_cups/otawah2/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_otawah2)</sub>
