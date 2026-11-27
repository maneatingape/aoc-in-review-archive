# \[2016 Day 3\] In Review (Squares With Three Sides)

`Other`

Day 3 finds us wandering into the graphic design department of EBHQ, where they apparently love triangles.  Including ones that are impossible in Euclidean geometry.

Much like the first number problem of 2015 (day 3), the input consists of three numbers per line (without the `x`s though, making parsing cleaner).  And we're to count the number of valid triangles.  The problem description is nice enough to give out the triangle inequality in its general form (there are other ways to express it).  This still allows for the discovery that you only need to check if the two shortest sum to more than the longest.  And so, it's even more like 2015/day 2... you want to bubble out the largest.

Part 2 changes the direction the input is to be treated, from rows to columns.  There's a number of ways to do this.  Reading lines in groups of 3 is a simple way.  With Perl, I used `zip` to transpose the input (I had slurped it into a 2D array).  With Smalltalk, I initially went with using `#gather:` to make a flat 1D array of the columns and then made a stream on it.  Later, I decided to do a second version using GNU Smalltalk's Generator functionality... which is basically a coroutine with a stream interface.

And so, we have a good first number problem.  A simple task, well spelled out, and similar in some ways to the first one from last year.  Changing the reading order away from sequential is an somewhat interesting twist... as many things about languages and computers lean to sequential access.  And this breaks that, but not in a drastic way... because this is only day 3.

⇧ **0** ⇩ (50% upvoted) · 💬 **5** comments

- 🔗 **Original:** <https://www.reddit.com/r/adventofcode/comments/1quib8n/2016_day_3_in_review_squares_with_three_sides/>
- 🗄️ **Archive:** <https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t3_1quib8n>

---

**💬 Comments** (5 archived) · Sort by: **Top**

---

**[u/ednl](https://www.reddit.com/user/ednl/)** · Feb 3, 2026, 09:22 UTC

I wouldn't have guessed it, because I thought the shortcircuit evaluation of the first version would make for 2 adds and 2 comparisons on average, while the second version always has 3 comparisons and 1 add, and on average 1 swap. But yeah, version 2 is about 17% faster (timing 576 vs. 690 time units for many loops). In C:

    static int istriangle1(const int a, const int b, const int c)
    {
        return (a + b > c) && (a + c > b) && (b + c > a);
    }
    
    static int istriangle2(int a, int b, int c)
    {
        if (a > b) {
            const int tmp = b;
            b = a;
            a = tmp;
        }
        if (b > c) {
            const int tmp = c;
            c = b;
            b = tmp;
        }
        return a + b > c;
    }

<sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1quib8n/2016_day_3_in_review_squares_with_three_sides/o3bbl57/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o3bbl57)</sub>

> **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Feb 3, 2026, 10:04 UTC
>
> Have you had a look at the generated code? Checking x86-64 clang at -O3 using [compiler explorer](https://godbolt.org/#z:OYLghAFBqd5QCxAYwPYBMCmBRdBLAF1QCcAaPECAMzwBtMA7AQwFtMQByARg9KtQYEAysib0QXACx8BBAKoBnTAAUAHpwAMvAFYTStJg1DIApACYAQuYukl9ZATwDKjdAGFUtAK4sGe1wAyeAyYAHI%2BAEaYxCBmZqQADqgKhE4MHt6%2BekkpjgJBIeEsUTFxtpj2eQxCBEzEBBk%2BflzllWk1dQQFYZHRsfEKtfWNWS2Dnd1FJf0AlLaoXsTI7BzmAMzByN5YANQma26D%2BKgAdAj72CYaAIJX1%2BOOyDvBBM%2BDxHiGwPRcEGgMg2egh2TFIO3%2BgJeOwiYIhryhyBmdxMAHYrDcdpidsRMARFgwdhAmHtLNC9mtsOCZiSAGzmGmE4nWcHkykRan0%2BmEiIkiwsi4gpFrdG3FEAEWRNweeCeULw70%2BRnoZggUNBQNeMI1VORaLuWOeVEZrOhHL1GINWLh2oILAS5LF0P2IstWJ5%2B0dTGd%2BtdIIdO1tCW9FsxqIlIcN3JNiL25uuvvBAkhwMD/tMwp9rqeHqdGYjBvda0dgeD8axYcz2Nx%2BL9zMLlPTIorNzuUJYTGCECRLbjBoAbp4mI56NqmUW3gQPl8ftBccgIEdgnNgHOFwR8Axl6vF5uhS6sQODMPMNrC475ZPFd9MCqVwR5zut/e1xunw/10u97qxRw5rROAArLwfgcFopCoJwbjWMyCgLEsJ7rDwpAEJov5zAA1iAkgaCcNIoiiZg0gAHGYACcGikaRaykfE/4cJIwGoeBnC8AoIAaMhqFzHAsBIGgdp0NE5CUPxCSCTEWxfGYXBcBxNC0AQ0RsRAERMREwR1AAnpwSHqcwxCaQA8hE2iYA4Om8PxbCCIZDC0NpoG8FgEReMAbhiLQbHcE5mDtkqKxgfgOIOHgfaYF5YGYKoZleIpFnkIIFRMbQeARMQWkeFg8WXiw8VhcQETJJgYq%2BdOwSgI5cxUAYwAKAAangmAAO6GQkjDxfwggiGI7BSDIgiKCo6iOaQugtAYRgoNBlj6KlbGQHMqAJFUXkALSGWsvCoPlHxYPNXatGZVQuAw7ieE0/inZMvQxC0OSpAIIzNIkyQPQw13FH0YwVEd7RDA052jIdIUCB09QfdMYz/U9ejjODwQ9J9t1zLBizLBIf6AYxI0QRwOyqERNKrTSkjghNwA7NJJxcCcGiErghAkCSaxcDMvAoZVGEgGsAEnGskhmCzAFEeRXBEZIAEAfonAMaQIFgbjrHsZxlWkDxiAgAsBAJLFwkQJg%2BBELteidcIojiH1puDWoTFjaQTXpQkFmYxwQFy0xuOGbFOuvKgRoE0TJNk18lM0zTdMQB4An0MQzOs%2BzXFc4LJykURGiSFwwtiyRmdcGs0v0djCssbYysc1oMwu2YRdbSX5doaQ%2BUpM4khAA%3D%3D) it's doing some things that I wouldn't expect (but are no doubt faster).
>
> No jumps or short-circuits in either of the compiled functions, it's done both of those with branchless conditional moves; quite impressive!
>
> <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1quib8n/2016_day_3_in_review_squares_with_three_sides/o3bfv9s/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o3bfv9s)</sub>
>
> > **[u/ednl](https://www.reddit.com/user/ednl/)** · Feb 3, 2026, 10:26 UTC
> >
> > aarch64 clang 17 (no difference with 21) -O3:
> >
> >     istriangle1:
> >         add     w8, w1, w0
> >         cmp     w8, w2
> >         add     w8, w2, w0
> >         ccmp    w8, w1, #4, gt
> >         add     w8, w2, w1
> >         ccmp    w8, w0, #4, gt
> >         cset    w0, gt
> >         ret
> >
> >     istriangle2:
> >         cmp     w0, w1
> >         csel    w8, w0, w1, gt
> >         csel    w9, w0, w1, lt
> >         cmp     w8, w2
> >         csel    w10, w8, w2, lt
> >         csel    w8, w8, w2, gt
> >         add     w9, w10, w9
> >         cmp     w9, w8
> >         cset    w0, gt
> >         ret
> >
> > <sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1quib8n/2016_day_3_in_review_squares_with_three_sides/o3bi7ru/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o3bi7ru)</sub>
> >
> > > **[u/DelightfulCodeWeasel](https://www.reddit.com/user/DelightfulCodeWeasel/)** · Feb 3, 2026, 13:18 UTC
> > >
> > > Those cmp & csels must just pipeline better than the add & (c)cmps or something like that. I wouldn't have expected that result either, that's really interesting. Thank you for running the numbers and sharing!
> > >
> > > <sub>⇧ **3** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1quib8n/2016_day_3_in_review_squares_with_three_sides/o3c4xb2/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o3c4xb2)</sub>

---

**[u/e\_blake](https://www.reddit.com/user/e_blake/)** · Feb 3, 2026, 14:26 UTC

My final solution ended up working on the input file but not the examples in the puzzle text as written - because the input files have fixed-width formatting (exactly 15 bytes per line, all numbers right-justified in columns of 3) while the example for part 2 has narrow lines that threw off my parser, and where making the parser more generic would also make it slower.

<sub>⇧ **2** ⇩ · [permalink](https://www.reddit.com/r/adventofcode/comments/1quib8n/2016_day_3_in_review_squares_with_three_sides/o3ch1i0/) · [archive](https://arctic-shift.photon-reddit.com/search?fun=ids&ids=t1_o3ch1i0)</sub>
