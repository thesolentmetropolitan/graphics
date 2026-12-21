# How this was made: AI is the UI

The idea, the composition and every design decision came from Rob, the founder of The Solent Metropolitan. Claude (Anthropic's AI) acted as the interface to the SVG. Rob described what he wanted in conversation, as he would with a designer. Claude wrote and adjusted the SVG code, rendered previews and checked measurements. That replaces clicking through tool buttons in Inkscape. Rob then reviewed each version and directed the next.

The final SVG is plain, editable vector code, so it can still be opened and refined by hand in Inkscape.

**A note on completeness:** the conversation was long, so its early turns survive only as a condensed summary; those are marked *(paraphrased)*. Everything from the choice of the sunrise colours onwards is Rob's words verbatim, lightly trimmed of filler. Claude's replies are summarised.

---

## 1. The brief *(paraphrased)*

> Rob: A post for the new year, for the dance section. Outlines of a man's and a woman's shoe prints, sole and heel, like marks left in wet concrete. They're opposite each other on a diagonal, with dotted curved arrows showing the steps. Use purple for Culture/dance and deep blue for the evening. It's about stepping from 2026 into 2027. Make it an SVG I can edit in Inkscape.

**Claude:** Drew the men's and women's prints as SVG paths, using the site's Culture purple. Placed them on a diagonal with dotted step arrows, and labelled the years.

## 2. First corrections *(paraphrased)*

> Rob: The dotted line needs flipping so it goes through the man's feet and through the lady's feet. Put 2027 top right and 2026 bottom left. Shift the lady's feet up a bit diagonally, so that her left foot is between the man's feet. Don't mirror them exactly.

**Claude:** Redrew the shoe shapes, which had looked like shields, and rotated the dividing line through both pairs of feet. Swapped the years and offset her steps from his.

## 3. Two triangles *(paraphrased)*

> Rob: Take off the Solent Metropolitan logo and slogan, but keep culture/dance and make it bigger. The dotted line should be an invisible divider: two triangles. 2026 is the lower triangle with its corner at the bottom left, and 2027 the upper one with its corner at the top right. Portray 2027 as brighter, maybe blue for 2026 and yellow for 2027. Give me some suggestions. The shoes need to contrast well. When I see it, I'll figure it out.

**Claude:** Split the canvas corner to corner and offered two palettes: night blue with gold, and night blue with the site's orange-to-pink "sunrise". On the dark side the prints use lavender outlines, and on the bright side deep purple outlines.

## 4. Sunrise chosen (verbatim from here)

> Rob: Yep, I agree about the sunrise one. I think that's pretty close… I think the shoes could be a bit bigger, scale them up. I think the diagonal could not be 45 degrees… it could start, say, about an eighth of the way to the right at the top… and then accordingly at the bottom finishing at 12.5% away from the bottom right hand corner… have 2026 and 2027 at the top on the same line… and an arrow between them… And then at the bottom below the feet… have the words, when you're halfway in 2027. Kind of really signifying people thinking ahead after Christmas… I think yellow is too harsh.

**Claude:** Made the split steeper, scaled the shoes up 25%, and set "2026 → 2027" in one row with the arrow over the split. Added the caption, and suggested "into" as smoother wording.

## 5. Steeper again, and the caption

> Rob: I think we could probably take it to 25% in at the top and 25% back at the bottom… raise it above the feet a little bit more, have a space there… perhaps we could say something like, when half of you is in 2027. I think it's more about referring to the person, and that's how the feet denote that. 1 foot is in 2026, 1 foot is in 2027… When half of you is already in 2027… with the lady's right foot, we've got a dotted line and an arrow that is a bit over the dotted circle of her heel. If we could just separate that out… and the faded curved dotted line, the longer one… can we make that all the same colour and not fade… the 2027 should be in the pink side… it should be a dark colour.

**Claude:** Moved the split to 25%, raised the years row, and shortened the heel arrow. Made the long arrow solid white. Positioned the caption so the split falls just before "2027", which turns navy on the pink side.

## 6. Spacing, and a puzzle kept

> Rob: Shift the graphic up a little bit so that there's a gap between the feet and the when half of you is already in 2027… obviously this is going on social media, so just things have to be big enough, there has to be enough margin… It's supposed to be worked out by people a bit… did I want to have a man and a lady dancing in the top right-hand corner… a bit like the emoji icons, but monochrome?

**Claude:** Moved the feet up and checked every margin against Instagram's crop. Made a variant with OpenMoji's line-art dancing figures (CC BY-SA 4.0), but recommended leaving them out so the puzzle stays intact.

> Rob: Yeah, let's not have those… The puzzle is that is the thing… are the fonts big enough?

**Claude:** Estimated the on-phone sizes: the caption is about body-text size, and the web address is the smallest element but still readable. Checked the margins (left 70px, bottom 92px), then made a 689 KB JPEG for LinkedIn's 5 MB limit.

## Result

`final/dancing-feet-sunrise-v6.svg`, posted to Instagram and LinkedIn in December 2026.
