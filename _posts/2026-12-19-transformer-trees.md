---
layout: post
title: "Transformer Trees"
date: 2026-12-19 08:37:00 +0000
excerpt: "I could spend the rest of my life prompting a machine without ever having to supply it with a second idea."
---

![Travellers in straw hats carrying a palanquin past a shrine gate, with a horse and rider behind them and trees and houses disappearing into the mist](/assets/images/2026-12-19-transformer-trees.webp){: width="1600" height="1028"}
*Utagawa Hiroshige, Mishima, Asa Kiri (c. 1833–34). [The Metropolitan Museum of Art](https://www.metmuseum.org/art/collection/search/36933), public domain*

I've been watching people [having a go at Yann LeCun on Twitter](https://x.com/ylecun/status/2124545821576147365) for moving the goalposts. I've got some sympathy with him. I'd understood his point to be a fairly restricted one about architecture. The way we're going about it at the moment won't work.

I thought we were talking past one another. Missing the AI wood for the transformer trees.

I had it in my head that he'd advised people to give up working on transformers, so I went back through [his Harvard slides from March 2024](https://cmsa.fas.harvard.edu/media/lecun-20240328-harvard_reduced.pdf#page=51). What he actually said was "Abandon generative models". A little further on he's showing us how to use a transformer to measure the height of trees.

I do think he's got himself into a bit of a corner over tool use. He lists it as one of the things autoregressive LLMs aren't much good at. [His defence now](https://x.com/ylecun/status/2124566523528286212) is that once you introduce tools you no longer have a purely autoregressive system.

Fair enough. My coding agent can run the tests, read the error message and have another go. The test suite is doing some of the work here. I'd still give the model some credit for having learnt to use it.

Maths is on the list too. [DeepSeek reported](https://arxiv.org/html/2501.12948v1) that with reinforcement learning R1-Zero's chances of getting a question right in one go on the 2024 American Invitational Mathematics Examination went from 15.6% to 71%.

But LeCun's conclusion about human-level AI was quite specific.

> Scaling up auto-regressive LLMs will not take us there

I think you could concede that in full and scarcely move your estimate of when we'll get there.

In 2002 Ray Kurzweil [bet Mitch Kapor](https://longbets.org/1/) that a machine would pass the Turing test by the end of 2029. He was banking on [a "cascade of S-curves"](https://www.thekurzweillibrary.com/a-wager-on-the-turing-test-why-i-think-i-will-win). You could have been an excellent judge of how much further we'd get with vacuum tubes and a very poor judge of how much further we'd get with computers.

In 2011 Shane Legg, one of the founders of DeepMind, put the mean of his forecast for human-level AI at 2028. He [told Dwarkesh Patel](https://www.dwarkesh.com/p/shane-legg) he'd formed the view around 2001, having read Kurzweil.

> There's a lot of incentive to make a more scalable algorithm to harness all this computing data.

More compute and data make it worth finding better ways of using them. Find one and it's worth buying more compute and collecting more data. The lab that found it is now an obvious place to put your money. You can see why [Nick Land](/2026/07/12/missing-the-singularity/) attributes a certain amount of intelligence to capital itself.

The architectural breakthroughs are endogenous to the forecast. For the first sixteen years or so, [the transformer](https://arxiv.org/abs/1706.03762) was one of the unspecified breakthroughs we were waiting for.

In January I [likened these breakthroughs to petrol stations appearing out of the mist](/2026/01/06/local-maximum/). What I left out was that the busier the road gets, the more it pays to build a petrol station. I don't know how far it is to the next one.

At the [Q&A I recorded in Oxford](/2026/12/04/machine-god-transcript/) after last month's screening of *Machine God*, Dominic Cummings pointed out that the labs were already using their coding models to build the next lot. Steve Hsu [was willing to grant](https://www.youtube.com/watch?v=mvpB_N9iQGI&t=2952s), for the sake of argument, that the models hadn't had an original idea between them.

Suppose your thirteenth idea is the one that works. At a fortnight an experiment, you spend the best part of six months finding out that the first twelve are rubbish. If a coding agent gets that down to an afternoon apiece, it's brought your breakthrough forward by about five months. You had all thirteen ideas.

LeCun may well be right that scaling up LLMs won't get us to human-level AI. It may still be the quickest way of finding out what will.

What if I only had the first idea?

I went back to Alan Turing's [*Computing Machinery and Intelligence*](https://www.cs.toronto.edu/~frank/csc2501/Readings/R1_Turing/Turing-1950.pdf#page=23) this morning. Towards the end of the 1950 paper he takes up Lady Lovelace's objection that a machine can only do what we tell it to do.

Turing likens putting an idea into somebody's head to firing a neutron into an atomic pile. In most of us, he reckons, each idea produces on average less than one further idea, so the reaction dies out. In a few people an idea can give rise to "a whole 'theory' consisting of secondary, tertiary and more remote ideas".

> Can a machine be made to be super-critical?

In both cases somebody else supplies the first neutron.

The result of my first experiment might give the machine the idea for the second and third. By the time it's done the thirteenth it might have opened up enough lines of enquiry to keep several labs busy for the next twenty years. I might have had to sit there typing "go on" at intervals throughout.

I've supplied it with another prompt each time. I haven't had to supply it with another idea. As far as Legg's forecast is concerned, I doubt we're going to run short of people willing to type "go on".

Here's where I think we're liable to talk past one another again. A friend of mine once remarked that the odd thing about LLMs is that they don't seem to want anything. Even a snail will turn its head towards something it wants to eat.

In practice I can save myself the typing by giving Codex a [`/goal`](https://developers.openai.com/cookbook/examples/codex/using_goals_in_codex). It feels a bit like the various ways we get round the limitations of a model's memory, compacting a conversation or writing up a skill for it to consult next time.

But I still supply the goal. And if we cracked continual learning tomorrow I don't see why a machine that learnt from everything it ever did would want to do anything in the first place.

In the early thirties [Karl Jansky was investigating interference](https://www.aps.org/apsnews/2015/05/this-month-in-physics-history) on transatlantic telephone calls for Bell Labs. He traced some of it to local thunderstorms and some to distant ones. That left a steady hiss which peaked four minutes earlier each day. The hiss was coming from the Milky Way.

It was unlikely to cause much trouble on the telephone, so as far as Bell Labs was concerned the job was done. Jansky wanted to build a bigger aerial. Another radio engineer, Grote Reber, heard about Jansky's discovery and in 1937 built a radio telescope in his back garden.

If I asked a machine to look into a problem with the telephone and it gave me radio astronomy, I'd be fairly happy to credit it with an original thought.

I suspect my friend would still want to know whether it went home and built the telescope.
