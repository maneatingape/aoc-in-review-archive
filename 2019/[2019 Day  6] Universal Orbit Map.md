# \[2019 Day 6\] In Review (Universal Orbit Map)

`Other`

Mercury is the home of the Universal Orbit Map facility, where we'll get information on orbits to help find an efficient route.  There is the concept of the [Interplanetary Transport Network](https://en.wikipedia.org/wiki/Interplanetary_Transport_Network).  Basically if you want to get somewhere in the Solar System cheaply, there's a way to do it (it just might take a very long time).  The distance for fuel considerations is delta-V.  On this measure, Deimos is close like the Moon, but travelling there takes a lot longer.  You see some of this in the [MESSENGER](https://en.wikipedia.org/wiki/MESSENGER) mission to Mercury... Mercury is so downwell, that the delta-V makes it remarkably hard to orbit (you don't get aerobraking as an option, and extreme lithobraking leads to very short missions).  And so the path taken, to keep fuel down (and the Tyranny of fuel for that fuel) took many years, involving many flybys of Earth, Venus, and Mercury to dial in to the correct delta-V for orbit insertion.   Taking 6 and half years to get there.  Juno took 5 to get to Jupiter.  Spaceflight is weird like that... what seems further can be nearer.

Anyways, back to AoC, the problem is a simple tree problem, as bodies here only orbit one other body (thus a tree of orbits rooted at the universal Center of Mass: COM).  We get a little interesting format choice, where our orbital pairs are delimited with ASCII art for an orbit, `)`.

A good chunk of Part 1 is recognizing what you're actually calculating.  It is a trope that a problem is presented as calculating something, but reframing it makes what needs to be done clearer (just like real life).  Here the problem gives examples of listing the of orbits from various bodies on the tree (with a diagram to reference).  Thus helping spell out that the number of orbits related to each of the bodies is just their depth in the tree.  So what we're really being asked is for the sum of depths of all nodes.  Which is a little more complicated than simple node counting, in that we track and add the depths instead of 1s.

Part 2 essentially wants to find the common ancestor of two nodes (and return the sum of distances from it).  Again, that takes a little realization compared to how it's described (which might lead to someone coding a graph walk there they move the YOU node around).  I initially just took part 1 and adapted it.  Basically, if instead of accumulating up a number, I accumulated a hash of nodes with their depths.  Eventually some node collects the hash with both:

    my %ret = map {&walk_tree( $_, $depth + 1 )} @{$orbs{$node}};
    if (exists $ret{YOU} and exists $ret{SAN}) {
        print "Transfers: ", $ret{YOU} + $ret{SAN} - 2 * $depth, "\n";
        exit;
    }

So we add their depths, and subtract twice the shared path back to COM from the shared ancestor.  That was the programmer efficient solution for me given I had the tree and recursive walk to start with.

But after, I also did the solution I would have done if part 2 had been the part 1.  Which is to build the tree with reversed links (child to parent).  Then finding a common ancestor is as simple as walking from one of the nodes back to the root getting its path (and the number of steps at each).

    my %you_path;
    for (my ($p, $i) = ($orbs{YOU}, 0); exists $orbs{$p}; $p = $orbs{$p}, $i++) {
        $you_path{$p} = $i;
    }

Then I can walk from $orbs{SAN} until I run into something in that hash.  Distance will be the sum of steps with the value in the hash.  No recursion needed, just two short walks.

Which is an approach that shows the benefit of sometimes reversing the structure you're given.  So this problem is more than just "tree stuff".

⇧ **5** ⇩ (100% upvoted) · 💬 **1** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1t59y83/2019_day_6_in_review_universal_orbit_map/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1t59y83>

---

**💬 Comments** (2 archived; Reddit counted 1) · Sort by: **Top**

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · May 6, 2026, 12:05 UTC

This one is in a family of several puzzles that provide good practice in topological sorting.  More interesting to me was figuring out how to parse it in m4, due to the unbalanced `)` in the input file.  My original solution in 2021 required an alternative command line to inject the input file as a string, and it bugged me that it was different from all my other m4 solutions, to the point that a couple weeks later I figured out a way to abuse GNU m4's `changecom()` builtin to redefine the comment token to match the head of the input file.  But this year, when I started testing all my m4 solutions against BSD m4, it turns out that my changecom hack didn't work there (BSD implicitly treats end-of-file as the end of a comment, whereas GNU lets a comment spill over until the end-comment delimiter supplied after use of `include()`); so I ended up coming up with yet another approach of a self-feeding macro (the macro's expansion includes an unbalanced `$0(` at the end that will pair up with the next `)` in the input file, until such time as a sentinel is found to break out of the loop by redefining $0. And in fact, the self-feeding macro chain is something that I wish I had known about in 2021 - it makes it possible to do an O(n) pass over an input file using just POSIX m4 constructs, whereas all my previous attempts had been O(n\^2) (using `shift($@)` recursion) or O(n log n) (using a sequence of `substr()` to divide-and-conquer the file into half-length strings); so I've been gradually changing many of my other m4 solutions to also use `translit(include(file), nl, \`)')` to also benefit from the O(n) self-feeding macro parse on a line-by-line basis.

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1t59y83/2019_day_6_in_review_universal_orbit_map/ok8ijqp/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ok8ijqp)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · May 8, 2026, 18:45 UTC

Looks like my own Perl solution is very similar to yours: I started with a hash of sat->body and a hash of arrays listing all sats orbiting a given body.

After the above loading of the input file, part1 is simply iterating over the orbits while part2 picks up the path from the two objects to COM, reversing both, then proceeds to skip all the shared parts.

<sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1t59y83/2019_day_6_in_review_universal_orbit_map/okouvj5/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_okouvj5)</sub>
