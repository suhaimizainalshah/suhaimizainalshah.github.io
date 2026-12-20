---
title: "Benar Tanya: ask an AI about the trackers"
date: 2026-12-10
summary: "Benar Tanya is a public MCP server over the ASEAN, EU and MENAT AI governance trackers. It answers questions from verified records, with the source attached, or it stays silent. It costs nothing to run."
seo_title: Benar Tanya: Grounded AI Answers from Trackers | AI Benar
seo_description: Benar Tanya is a free MCP server over the ASEAN, EU and MENAT trackers. It answers from verified records with sources, or stays silent. No guessing.
---

I keep three AI governance trackers. The ASEAN one lists 74 incidents, 100 responses and 112 instruments. The EU one has 18, 33 and 68. The MENAT one has 86 records across 20 jurisdictions. They are public, they are verified, and almost nobody reads them. A JSON file is not something a person opens to answer a question. People ask in plain language: what happened with deepfake scams in Singapore? Ask a chatbot and the usual result is confident, fluent and half invented.

Benar Tanya is my answer to that. The name is Malay for to ask, and it pairs with AI Jawab, my other tool, which answers questionnaires. It is a public MCP server: a small service any AI app can query. It knows three things: how to search the trackers, how to fetch one record by its id, and how to report the live counts. It has no model of its own. Your model's words, the tracker's facts. That split is the whole design.

If you would rather see the picture than the paragraph, there is an interactive diagram that shows how a question travels from an app, through the server, to the trackers, and what happens when there is no answer: [how Benar Tanya works](/benar-tanya/architecture.html).

The rule it lives by is cite or stay silent. Every answer has to come from a verified tracker record, with the source attached, or the server says exactly one sentence, "No matching record in the trackers," and stops. There is no browsing, no guessing, no filling in from training data. Silence is a feature, not a failure mode. A tracker that invents a law is worse than a tracker that admits it has no record.

I connected it to Perplexity first, because that is where I could test it without asking an admin. The connector page states the promise in one line: every answer comes from a verified tracker record with its source, or it stays silent. Perplexity lists the three tools under Read-only tools. The server can only read; it cannot change anything.

![The Benar Tanya connector in Perplexity: Connected, with the three tools under Read-only tools, all allowed.](/assets/benar-tanya-perplexity-connector.png)

Then I asked it questions. The first was the obvious one: what does the ASEAN tracker say about deepfake scams in Singapore? It came back with three verified incidents, the police response that recovered US$499,000, and the Scams (Countermeasures) Act 2026, each with its source, and it added, unprompted, that the tracker does not link that law to the cases.

The second question was harder, and it convinced me the idea works. I asked how deepfake management differs across the EU, ASEAN and MENAT. It searched all three trackers and summarised the differences in a table: one binding law for the whole EU, country by country elsewhere, labelling required EU-wide and only in Vietnam in ASEAN. Then the caveat that matters most: the comparison only covers what the trackers record, and the MENAT tracker has far fewer deepfake records than the other two.

![Asked how deepfake management differs across the EU, ASEAN and MENAT, Benar Tanya compared all three trackers in a table, then noted the MENAT tracker has far fewer deepfake records.](/assets/benar-tanya-perplexity-answer.png)

Perplexity is only where I tested it. The server does not belong to Perplexity, or to any one company. MCP is an open standard, so the same server answers the same way in Claude, ChatGPT, VS Code, Cursor and anything else that speaks the protocol: one address, no account, no sign-in. That is the point of building on a standard instead of a single product. If one app changes its rules, the trackers are still there, and the server still answers from them.

It costs nothing to run. It sits on Cloudflare Workers Free: no database, no paid bindings, nothing stored. Each question is answered from the trackers' public files, fetched fresh and cached for an hour. There is a fairness limit of 60 requests a minute per visitor, and a hard ceiling of 100,000 requests a day, after which requests fail. They are never billed, because there is no payment method attached to any of this. A free public research tool should not be able to surprise its owner with a bill.

To use it, add this block to Claude Desktop, VS Code or Cursor, or add it as a custom connector in Perplexity:

```json
{
  "mcpServers": {
    "benar-tanya": {
      "url": "https://benar-tanya.suhaimizainalshah.workers.dev/mcp"
    }
  }
}
```

VS Code and Cursor take the same block: add an MCP server with type `http` and the same URL. The live status page is at [benar-tanya.suhaimizainalshah.workers.dev](https://benar-tanya.suhaimizainalshah.workers.dev/).

It will not do everything. It can only answer what is in the trackers, and the trackers have backlogs: 107 items waiting in ASEAN, 45 in the EU. A question about a case that has not been verified yet will come back silent, and that silence means the record is not there, not that nothing happened. It has no chat front end of its own: the model that writes the answers has to be paid for by someone, and that is a decision I have not made yet.

Pull requests add the same block to all three tracker READMEs, so a reader who finds a tracker finds the server too. The next step is listing it in the official MCP Registry, the directory other directories read from. After that, the question is whether researchers actually use it. If you try it, tell me what you asked and what it said. The useful test of a tool like this is not whether it works in my hands. It is whether it answers honestly in yours.
