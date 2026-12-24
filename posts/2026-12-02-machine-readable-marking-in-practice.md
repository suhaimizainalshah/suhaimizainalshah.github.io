---
title: Machine-readable marking, in practice: how SHEworks flags AI-generated answers
date: 2026-12-02
summary: The 2 December deadline is here. This is how one real prototype, SHEworks, marks its AI-generated answers in a machine-readable format: the exact flag, where it lives, and what it does not do.
seo_title: Article 50 Machine-Readable Marking in Practice | AI Benar
seo_description: How SHEworks marks AI-generated answers with a machine-readable flag under EU AI Act Article 50(2), beside the visible chatbot label. Code and limits.
---
The 2 December deadline has arrived. My past post explained the duty: generative AI already on the EU market before 2 August 2026 must mark its outputs in a machine-readable format by 2 December 2026, under Article 50(2) of the AI Act. This post shows the work, not the theory. It’s how one real prototype does it, and what the flag does and does not do.

The prototype is SHEworks, an AI coach for women in French workplaces, built in the QS Responsible AI Consortium with Lenovo and Orange. I lead a four-person team on it. The coach answers questions from a small library of research and fictionalised stories, using a local model that runs on the same computer, so nothing leaves it. When it answers, the answer is AI-generated text, even though the passages it quotes are human-written. That is why it needs the flag.

## The flag, exactly

The flag is two things, both small.

First, a field in the JSON the server sends back:

```json
{
  "answer": "...",
  "ai_generated": true
}
```

Second, an attribute on the answer in the page:

```html
<article class="answer" data-ai-generated="true">
```

![The two markings, and who reads each one. From SHEworks 8.10.18.](/assets/machine-readable-diagram.png)

That is the whole implementation. A system that handles the answer afterwards can read the JSON field or the DOM attribute and know, without reading the words, that the text was artificially generated. That’s what “machine-readable” means: detectable by a machine, not just visible to a person.

## Where it lives, and where it does not

The flag is on the answer route only, and on both of its returns (a single-part answer and a multi-part answer). It is not on the greeting, the meta replies, the empty reply, the safety replies, or the blocked reply. Those are fixed template text, written by a person and served as-is. They are not generated, so they do not get the flag. This is the distinction that matters: flag what the model generated, not every word the system shows.

The flag also does not replace the visible notice. SHEworks already tells the user, in plain words on the page, that the introduction and the option summaries were written by an AI model and checked by code, and that the passages below are copied from the library. That is the visible side. The flag is the machine-readable side. Article 50 asks for both, in different places, and one does not substitute for the other.

![The visible notice in SHEworks (Article 50(1)): ‘You are chatting with an AI tool, not a person.’ The flag is the machine-readable side; this is the human-visible side.](/assets/sheworks-visible-notice.png)

## What the flag does not do

Three things the flag does not do, because teams often assume it does.

It does not make the answer accurate. A flag says who, or what, wrote the text. It says nothing about whether the text is right. SHEworks grounds its answers in a library and checks them against it, but the flag itself is not a quality mark.

It does not make the answer safe. The safety net, the keyword checks that catch risk to life or harassment and replace the answer with helplines and an HR note, is separate. The flag and the safety net do different jobs.

And it does not mean a human reviewed the answer. A human reviews the stories in SHEworks before they are published, every one of them. But the answers are generated live and shown to the user without a human reading them first. That is why the Article 50(4) exception does not apply here: that exception needs both human review and editorial responsibility before publication, and the answers have neither before the user sees them. The stories have both. The answers do not. So the answers get the flag.

## Why a JSON flag, not C2PA

C2PA, Content Credentials, is the standard for media files: images, video, audio. It embeds the provenance in the file. For a chat text answer, there is no file to embed it in. A JSON field plus a DOM attribute is the practical approach for text: it is machine-readable, it is detectable, and any downstream system can check it. If the same system generated an image, that image should carry C2PA. Text gets the flag. Each format gets the marking that fits it.

## Steal this

If you provide a generative AI system, here is the short version to copy:

1. Put the flag on every generated-text response, in the API response and in the page.
2. Do not put it on fixed or template text. Flag what was generated.
3. Keep the visible notice as well. The flag and the notice are two duties, not one.
4. Test it. SHEworks has tests that check the flag is present on answers. A flag you never test is a flag you cannot prove.
5. Keep a dated record of what was marked, how, and when. An audit trail beats a memory.

If you want to test a single piece of content against the duties, the free tool [AI Hakikat, the EU AI Act Article 50 label maker](/AI-Benar-Advisory/tools/article-50-labelling-helper.html) answers it in five questions and gives you the disclosure wording, the machine-readable marking to embed, and a dated audit record to file.

*Written by Suhaimi, with drafting assistance from an AI model, reviewed and edited by him before publication. [AI Benar Advisory](/AI-Benar-Advisory/) offers independent, practical compliance guidance on AI across Europe, Asia and the Arab Gulf. This post is general information about the EU AI Act, not legal advice for a specific system. If you are unsure whether a duty applies to you, that is what the [free 20-minute call](/AI-Benar-Advisory/#contact) is for.*
