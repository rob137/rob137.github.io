---
layout: post
title: "Transformer Trees"
date: 2026-12-19 08:37:00 +0000
excerpt: "I could spend the rest of my life prompting a machine without ever having to supply it with a second idea."
---

![Travellers in straw hats carrying a palanquin past a shrine gate, with a horse and rider behind them and trees and houses disappearing into the mist](/assets/images/2026-12-19-transformer-trees.webp){: width="1600" height="1028"}
*Utagawa Hiroshige, Mishima, Asa Kiri (c. 1833–34). [The Metropolitan Museum of Art](https://www.metmuseum.org/art/collection/search/36933), public domain*

A friend of mine once remarked that the odd thing about LLMs is that they don't seem to want anything. Even a snail will turn its head towards something it wants to eat.

I think I could show him a machine doing Nobel Prize-winning work and still have trouble persuading him it had as much will as the snail.

There's a lot of scope for talking past one another about what a machine can do on its own. At what point do you leave it alone?

Take [the row on Twitter about whether Yann LeCun has moved the goalposts](https://x.com/ylecun/status/2124545821576147365). I had it in my head that he'd advised people to give up working on transformers, so I went back through [his Harvard slides from March 2024](https://cmsa.fas.harvard.edu/media/lecun-20240328-harvard_reduced.pdf#page=51). What he actually said was "Abandon generative models". A little further on he's showing us how to use a transformer to measure the height of trees.

I do think he's got himself into a bit of a corner over tool use. It's on his list of things autoregressive LLMs aren't much good at. [His defence](https://x.com/ylecun/status/2124566523528286212) is that once you introduce tools you no longer have a purely autoregressive system.

Fair enough. If I let a coding agent run the tests and have another go, the test suite is doing some of the work. But I think we're missing the AI wood for the transformer trees. Here's LeCun on human-level AI.

> Scaling up auto-regressive LLMs will not take us there

I think you could concede that in full and scarcely move your estimate of when we'll get there.

Ray Kurzweil was banking on a ["cascade of S-curves"](https://www.thekurzweillibrary.com/a-wager-on-the-turing-test-why-i-think-i-will-win). As one technology runs out of steam another takes over. The more compute and data you've got, the more it pays to find better ways of using them. Find one and it's worth buying more compute and collecting more data.

In 2011 the mean of DeepMind co-founder Shane Legg's forecast for human-level AI was 2028. [He dates the thinking behind it](https://www.dwarkesh.com/p/shane-legg) to reading Kurzweil in about 2001. At that point [the transformer](https://arxiv.org/abs/1706.03762) was still sixteen years away. It was one of the unspecified breakthroughs we were waiting for.

It may well turn out that scaling up LLMs is the quickest way of finding out what to replace them with.

At the [Q&A I recorded in Oxford after *Machine God*](/2026/12/04/machine-god-transcript/), Steve Hsu was willing to grant, for the sake of argument, that the models hadn't had an original idea between them.

Suppose you're trying to improve on the transformer and your thirteenth idea is the one that works. At a fortnight an experiment, you spend the best part of six months finding out that the first twelve are rubbish. If a coding agent gets that down to an afternoon apiece, it's brought your breakthrough forward by about five months. You had all thirteen ideas.

Now suppose you only had the first one.

In the last few pages of [*Computing Machinery and Intelligence*](https://www.cs.toronto.edu/~frank/csc2501/Readings/R1_Turing/Turing-1950.pdf#page=23) (1950), Alan Turing takes up Lady Lovelace's objection that a machine can only do what we tell it to do.

Turing likens putting an idea into somebody's head to firing a neutron into an atomic pile. In most of us, he reckons, each idea produces on average less than one further idea, so the reaction dies out. In a few people an idea can give rise to "a whole 'theory' consisting of secondary, tertiary and more remote ideas".

> Can a machine be made to be super-critical?

In both cases somebody else supplies the first neutron.

Your first experiment gives the machine the idea for the second and third. By the time it's done the thirteenth, it's opened up enough lines of enquiry to keep several labs busy for the next twenty years. You might have had to sit there typing "go on" at intervals throughout.

You've supplied it with another prompt each time. You haven't had to supply it with another idea.

I can save myself the typing by giving Codex a [`/goal`](https://developers.openai.com/cookbook/examples/codex/using_goals_in_codex). I still supply the goal. And even if we cracked continual learning tomorrow, I don't see why a machine that learnt from everything it ever did would want to do anything in the first place.

In the early thirties [Karl Jansky was investigating interference](https://www.aps.org/apsnews/2015/05/this-month-in-physics-history) on transatlantic telephone calls for Bell Labs. He traced some of it to local thunderstorms and some to distant ones. That left a steady hiss which peaked four minutes earlier each day. The hiss was coming from the Milky Way.

It was unlikely to cause much trouble on the telephone, so as far as Bell Labs was concerned the job was done. Jansky wanted to build a bigger aerial. Another radio engineer, Grote Reber, heard about Jansky's discovery and in 1937 built a radio telescope in his back garden.

If I asked a machine to look into a problem with the telephone and it gave me radio astronomy, I'd be fairly happy to credit it with an original thought.

I suspect my friend would still want to know whether it went home and built the telescope.
