---
layout: post
title: "Transformer Trees"
date: 2026-12-19 08:37:00 +0000
excerpt: "For most of the life of Shane Legg's prediction, the transformer was one of the breakthroughs we were still waiting for."
---

![Travellers in straw hats carrying a palanquin past a shrine gate, with a horse and rider behind them and trees and houses disappearing into the mist](/assets/images/2026-12-19-transformer-trees.webp){: width="1600" height="1028"}
*Utagawa Hiroshige, Mishima, Asa Kiri (c. 1833–34). [The Metropolitan Museum of Art](https://www.metmuseum.org/art/collection/search/36933), public domain*

I've been watching people [having a go at Yann LeCun on Twitter](https://x.com/ylecun/status/2124545821576147365) for moving the goalposts. I've got some sympathy with him. I'd understood his point to be a fairly restricted one about architecture. The way we're going about it at the moment won't work.

I thought we were missing the AI wood for the transformer trees.

I had it in my head that he'd advised people to give up working on transformers, so I went back through [his Harvard slides from March 2024](https://cmsa.fas.harvard.edu/media/lecun-20240328-harvard_reduced.pdf#page=14). [Slide 51](https://cmsa.fas.harvard.edu/media/lecun-20240328-harvard_reduced.pdf#page=51) says "Abandon generative models". By [slide 68](https://cmsa.fas.harvard.edu/media/lecun-20240328-harvard_reduced.pdf#page=68) he's showing us how to use a transformer to measure the height of trees.

I do think he's got himself into a bit of a corner. [Slide 17](https://cmsa.fas.harvard.edu/media/lecun-20240328-harvard_reduced.pdf#page=17) lists the things autoregressive LLMs aren't much good at. One of them is using tools. [LeCun's defence](https://x.com/ylecun/status/2124566523528286212) is that once you introduce tool use you no longer have a purely autoregressive system.

Fair enough. My coding agent can run the tests, read the error message and have another go. The test suite is doing some of the work here. I'd still give the model some credit for having learnt to use it.

Maths is on the list too. [DeepSeek reported](https://arxiv.org/html/2501.12948v1) that with reinforcement learning R1-Zero's chances of getting a question right in one go on the 2024 American Invitational Mathematics Examination went from 15.6% to 71%.

But here's [the conclusion](https://cmsa.fas.harvard.edu/media/lecun-20240328-harvard_reduced.pdf#page=91) about human-level AI.

> Scaling up auto-regressive LLMs will not take us there

I think you could concede that in full and scarcely move your estimate of when we'll get there.

In 2002 Ray Kurzweil [bet Mitch Kapor](https://longbets.org/1/) that a machine would pass the Turing test by the end of 2029. He was banking on [a "cascade of S-curves"](https://www.thekurzweillibrary.com/a-wager-on-the-turing-test-why-i-think-i-will-win). You could have been an excellent judge of how much further we'd get with vacuum tubes and a very poor judge of how much further we'd get with computers.

In 2011 Shane Legg, one of the founders of DeepMind, put the mean of his forecast for human-level AI at 2028. He [told Dwarkesh Patel](https://www.dwarkesh.com/p/shane-legg) he'd formed the view around 2001, having read Kurzweil.

> There's a lot of incentive to make a more scalable algorithm to harness all this computing data.

More compute and data make it worth finding better ways of using them. Find one and it's worth buying more compute and collecting more data.

The architectural breakthroughs are endogenous to the forecast. For the first sixteen years or so of Legg's forecast, [the transformer](https://arxiv.org/abs/1706.03762) was one of the unspecified breakthroughs we were waiting for.

In January I [likened these breakthroughs to petrol stations appearing out of the mist](/2026/01/06/local-maximum/). What I left out was that the busier the road gets, the more it pays to build a petrol station. I don't know how far it is to the next one.

[Nick Land](/2026/07/12/missing-the-singularity/) turns up in Steve Hsu's film *Machine God*. In [Steve's account of Land's idea](https://www.manifold1.com/episodes/machine-god-hsu-greer-huang-120/transcript), there's already a distributed intelligence at work allocating capital to whoever looks most likely to produce machine intelligence.

At the [Oxford Q&A I recorded last month](/2026/12/04/machine-god-transcript/), [Dominic Cummings pointed out](https://www.youtube.com/watch?v=mvpB_N9iQGI&t=986s) that the labs were already using their coding models to build the next lot. [Steve was willing to grant](https://www.youtube.com/watch?v=mvpB_N9iQGI&t=2952s), for the sake of argument, that the models hadn't had an original idea between them. Even then, how much quicker could you try out the human ones?

If you're trying to establish whether an AI can improve itself, I can see why you'd want to take the researcher out of the room.

If you're trying to work out how soon we'll have a better AI, I'd be inclined to let him back in.
