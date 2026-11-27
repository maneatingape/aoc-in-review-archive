# \[2021 Day 13\] In Review (Transparent Origami)

`Other`

Still needing to avoid the volcanic activity in the caves, we activate the thermal cameras.  Only to find out that we need an activation code.  Which comes on a piece of transparent paper we need to fold.  I've used transparent candy wrappers for origami, but never transparencies (as linked).  That would be awful to fold (even one time)... it's more of a job for a box cutter and stacking.  The best paper to fold for origami is tissue paper spray glued to aluminum foil.

The input is a long list of dots as `x,y` coordinates (about 800 which will collapse to about 90 unique points), followed by a second section of folding instructions.  The instructions are either to fold in either the x or y direction, with a the line to fold over.  Which is always in half.  So the first x and y values are important to tell you the size of the paper (there is an x coordinate in mine right at the far edge, but that's not the case for y).  So you could choose to ignore most of those values if you want.  But, the last x and y fold lines are convenient in that they give the size of the final rectangle.

Reflections are a much easier translation than rotation.  Here we want to take the values greater than the fold line and move then the same distance away from the line on the lesser side.  Or, `new = line - (old - line)`, which simplifies to `new = 2 * line - old`.

But before doing the whole thing, part 1 nicely provides a validation that you're doing the translation correctly, by just asking for the unique dots remaining after one fold.  Part 2 wants you to get the final code (no surprise there).

And I did have a good amount fun with this.  I did do a Perl solution where I did the output in Space Image Format (day 8 or 2019).  Basically, you have a layer of 2s for each fold and a layer of 0s on the bottom.  Then anytime a fold maps a point onto the final rectangle, you put a 1 at that coordinate in that layer.  It's a pretty simple and nice implementation... so much so that I did `perl-p2-nosifsif.pl`, cutting out the actual SIF stuff and layers and just doing the mapping directly.

For Smalltalk, I taunted Bobby Tables and used the axis text from the input for code.  Because Points in Smalltalk have get and set methods called `x`, `y`, `x:`, and `y:`.  So I just turned them into symbols (which is how you access methods):

    get := fold key asSymbol.
    set := (fold key, ':') asSymbol.

Then I had a generic way to code the transformation:

    points := points collect: [ :pt |
                  | x |
                  x := pt perform: get.
                  pt perform: set with: (x - (2 * fold value * (x > fold value))) abs; yourself.
              ].

Using another variant of the calculation here that avoids an `if`, which I designed for a dc solution which works along similar lines (which is why I tested it here).  Smalltalk doesn't coerce Booleans to numbers naturally... I extended them to do that with:

    Boolean extend  [
        generality  [^1]
        truncated   [^self asCBooleanValue]
    ]

That comes from learning how Smalltalk does coercion... `generality` is used for comparing levels (and `Booleans` should be low), `truncated` is what's called for converting.  This is joy of a duck typing language.

⇧ **1** ⇩ (66% upvoted) · 💬 **1** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1uv7hhz/2021_day_13_in_review_transparent_origami/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1uv7hhz>

---

**💬 Comments** (1 archived) · Sort by: **Top**

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Jul 13, 2026, 20:44 UTC

Part 2 has a nice speedup - since every fold is in half, the mapping of the final fold is repetitive across all larger folds, over the field of dots then the (empty) fold line. For example, the y=6 fold means that the y coordinates mod 14 form a repeating pattern abcdef_fedcba_ where you can bypass all other folds and just do the last one per dimension.

It was also nice that the characters in the answer match the same font as prior years, so my OCR code was reusable to condense the final bit field down to letters for pasting in the webpage.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1uv7hhz/2021_day_13_in_review_transparent_origami/oxcj05i/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_oxcj05i)</sub>
