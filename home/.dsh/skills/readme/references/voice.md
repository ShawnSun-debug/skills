# Voice: making a README sound like a person

The gap between a README people read and one they skip is not polish. It is whether a specific human seems to be talking. What follows are the moves that create that impression, and the tics that destroy it.

## The specificity test

A sentence sounds human when it contains something the author could only know by doing the work:

- a measured number, with the conditions attached ("4 MB cold start on a 2019 ThinkPad", not "lightweight")
- a limitation stated plainly ("no Windows ARM build yet", "single-threaded, and it shows above ~2 GB")
- the reason the obvious approach was rejected
- something that broke, and stayed broken for a while

None of these can be regenerated from a project description. That is exactly why they read as true. One of them is worth more than any amount of adjective.

## Trust signals

- **Name who it is not for.** Readers keep hunting for the catch until the author names it out loud.
- **State the tradeoff before the reader finds it.** A README that admits a cost is believed about everything else.
- **Quote the error, not the advice.** "`EACCES` here means the cache dir is root-owned" beats "make sure your permissions are set up correctly". Advice cannot fail; an error message can be matched.
- **Keep the rough edges that carry character.** An aside about why the CLI flag is named that way costs four words and buys a lot of credibility.

## Words that cost trust

seamless, powerful, blazing fast, effortless, robust, cutting-edge, game-changing, production-ready, "built for modern teams", "designed with developers in mind".

Each is an adjective doing a noun's job. Replace with the mechanism or the number, or delete the sentence. When several appear together, the reader learns the author is not describing a specific thing.

## Patterns to remove while editing

- **Throat-clearing openers.** "In today's fast-paced world", "As developers, we all know". Start at the first claim.
- **Triad rhythm.** "Fast, simple, and secure" — say which property matters here, and by how much. The three-beat list is the loudest machine cadence in technical prose.
- **The negate-then-assert frame.** "It's not just a linter. It's a new way of thinking about code." Also appears as "不是……而是……" in Chinese. One clause of negation, then the real claim; the rhetorical pair is what reads as generated.
- **Recap endings.** "In conclusion", "Overall", "Ultimately" followed by a paragraph restating the file. The reader was just there. End on the last concrete point or the next action.
- **Aphorism endings.** A metaphor standing where a fact would go. Delete it rather than improving it; end on the clearest concrete sentence already present.
- **Hedge stacking.** "may potentially help". Pick the strength you can defend.
- **Mid-sentence bold** for emphasis, and headers over two-sentence sections. Format follows content; it does not decorate it.
- **Decorative dashes.** A cluster of em dashes used as a rhythm crutch is a tell. Commas, periods, parentheses.

## Edit or detect

**Edit (default).** Read the whole draft first. Identify the core point and the voice traits to preserve: vocabulary, cadence, bluntness, humor, uncertainty, digressions. Then make the minimum effective change and output the draft plus a short *What changed*. Check the result against this file before returning it.

**Detect.** When asked whether something reads as AI, name each pattern that appears, quote the line, give the fix in a few words. Do not rewrite, do not score, do not guess authorship — AI detectors guess, and the user cannot verify a score. Named patterns are evidence they can check.

A rough draft with a real voice should still sound like the same person afterwards.

## 中文专属禁句

这个用户明确要求过的，写中文文案时同样适用：

- 「不是……而是」句式。改成客观陈述，一句说清是什么。
- 用省略号当停顿。
- 「比如说」「或者类似的」这类含糊的泛化说法。直接给那个具体的例子。
- 「什么……效果」这类反问填充。
- 营销词：无缝、强大、极致、一站式、赋能、颠覆。

中文技术文案的通病是把动词换成名词短语（"进行了优化"、"实现了对接"）。用动词。
