# \[2020 Day 21\] In Review (Allergen Assessment)

`Other`

Having arrived at the end of the line (the desert only being ASCII art as well), we find there are no boats.  And so we build a raft.  But we'll need to get provisions, and we need to deal with not knowing the language again.  This time we're puzzlifying figuring out what ingredients have which allergens (conveniently enough, the warnings are understandable).

And to help us out we've got a set of assertions, much like a Nikoli puzzle.  Although this isn't anywhere near as complicated.  Each allergen is in only one ingredient, and each ingredient can contain at most one allergen (as there are a lot more ingredients).  And much like real life, foods don't always have the complete list of allergens.

My input has 34 foods, with 8 allergens, and 200 different ingredients.  Foods list 1 to 3 allergens (but may have more).  Each allergen is listed for 6-10 foods, and each ingredient is in 3-32 foods.

And as this is a Monday problem after a heavy day, it's a nice break.  I built a table of allergens to ingredients, tagged the possible ingredient/allergen pairs, and for any ingredient without any tags, it's perfectly safe and part of part 1.

For part 2, I think this comment sums it up:

    # Part 2 (day 16 deja vu):

Because I went and copied the code over, then processed the answer key for the answer.  Which is one of those rare ones which isn't a number, but a comma delimited string... sorted by allergen, but only listing the ingredients:

    print "Part 2: ", join( ',', map {$ans_key{$_}} sort keys %ans_key ), "\n";

My Smalltalk solver is the very simple:

    answer_key := LookupTable new.

    unsolved := table keys.
    [ unsolved notEmpty ] whileTrue: [
        unsolved do: [ :allergen |
            (table at: allergen) possibleIngredients ifOnlyOne: [ :ingredient |
                answer_key at: allergen put: ingredient.

                unsolved remove: allergen.
                table do: [:a | a remove: ingredient].
            ]
        ]
    ].

The table being a specialized Set subclass called Allergens.  Sets being nice for part 1 as well:

    safe := table inject: (Set from: all_ingreds)
                    into: [:set :allergen | set - allergen possibleIngredients].

The `#ifOnlyOne:` is an extension I added that does the obvious... it executes then block if the collection only has only one element and passes it in.  I think it really helps with the expressiveness of what we're doing.  Which is just find the singletons, mark, and cross them out from the others.  Basic logic puzzle stuff.

And so we get a well designed break day, so that people that weren't done day 20 yet (or the parsing problems I suppose) got some more time to throw at it.

⇧ **3** ⇩ (100% upvoted) · 💬 **2** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1ubih02/2020_day_21_in_review_allergen_assessment/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1ubih02>

---

**💬 Comments** (4 archived; Reddit counted 2) · Sort by: **Top**

---

**[u/Boojum](https://www.reddit.com/user/Boojum/)** · Jun 21, 2026, 08:57 UTC

Yeah, this one wasn't too bad.  Mostly set intersections on the ingredients lists containing a given allergen to see if we can isolate the ingredient containing that allergen.  And then just looping that as we solve them.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1ubih02/2020_day_21_in_review_allergen_assessment/oswtuyl/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oswtuyl)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jun 21, 2026, 11:51 UTC

I spent more code in m4 formatting the answer than finding it (total runtime 145ms), since m4 lacks both builtin sort and lexicographic comparison. My git comments mention that I got my second star by manually sorting debug output, prior to implementing a working word sort in m4.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1ubih02/2020_day_21_in_review_allergen_assessment/osxetow/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_osxetow)</sub>

> **[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jun 25, 2026, 10:22 UTC
>
> I further cut my m4 runtime to 95ms by improving my management of sets - there are fewer than 64 input lines, so bitmasks are more efficient than an O(n) walk of line number lists when determining which lines an ingredient appears in.
>
> <sub>⇧ **1** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1ubih02/2020_day_21_in_review_allergen_assessment/otp6u7r/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_otp6u7r)</sub>

---

**[u/terje\_wiig\_mathisen](https://www.reddit.com/user/terje_wiig_mathisen/)** · Jun 22, 2026, 19:32 UTC

This was another near-perfect fit for Perl, the hardest part was to figure out the unwritten assumptions, like every allergen can only occur in a single ingredient. 😄

For a faster Rust solution I would start with an FxHash to turn each token (ingredient or allergen) into an index, then the rest can be solved with (register) bitmap operations. Since I won't look at any solutions until I've done so, I'm just assuming that this is a good approach. 😄

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1ubih02/2020_day_21_in_review_allergen_assessment/ot6qjlr/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_ot6qjlr)</sub>
