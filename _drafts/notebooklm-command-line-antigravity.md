---
layout: post
title: "NotebookLM from the command line: connecting my project folder through Antigravity"
published: false
---

I usually start a project the same way: a folder on my machine with the sources I care about — papers, documents, slides, notes. I open that folder in [Antigravity](https://antigravity.google/), and my agent and I work from there.

[NotebookLM](https://notebooklm.google.com/) fits into this picture almost perfectly. It is great at turning a pile of sources into answers, infographics, and slide decks. There is just one problem: [NotebookLM](https://notebooklm.google.com/) lives in a web UI, and my agent cannot click. If the work happens in a project folder, I need [NotebookLM](https://notebooklm.google.com/) reachable from the command line.

## The preferred way: just ask the agent

These days I do not install or configure anything by hand. I open the project folder in [Antigravity](https://antigravity.google/) and ask the agent to set up the connection for me:

> Please link my [NotebookLM](https://notebooklm.google.com/) to this project. Install whatever you need, configure the [MCP](https://modelcontextprotocol.io/) connection, and verify it by listing my notebooks.

That is the whole setup. The agent finds the bridge tool, installs it, writes the [MCP](https://modelcontextprotocol.io/) configuration for [Antigravity](https://antigravity.google/), and walks me through the one step it cannot do for me: authenticating with my Google account. A minute later, [NotebookLM](https://notebooklm.google.com/) is part of the project workspace.

This is the part I want to show people. The interesting shift is not the specific tool — it is that "connect service X to my project" has become a prompt, not a procedure.

## Under the hood: notebooklm-mcp-cli

What the agent installs is [notebooklm-mcp-cli](https://pypi.org/project/notebooklm-mcp-cli/). One package gives you two faces:

- `nlm` — a command-line interface for scripting [NotebookLM](https://notebooklm.google.com/) directly from your terminal
- `notebooklm-mcp` — an [MCP](https://modelcontextprotocol.io/) server, so an agent in [Antigravity](https://antigravity.google/) (or Claude Code, Cursor, and others) can call [NotebookLM](https://notebooklm.google.com/) as a set of tools

If you prefer to do it manually — or want to see exactly what the agent is doing on your behalf — the commands are:

```bash
uv tool install notebooklm-mcp-cli
nlm setup add antigravity
```

The setup command writes the [MCP](https://modelcontextprotocol.io/) configuration for you — no manual JSON editing. Either way, you end up in the same place; asking the agent is simply the path I recommend now.

## First connection

After authenticating with my Google account, I asked the agent to list my notebooks. On November 14, [Antigravity](https://antigravity.google/) connected to [NotebookLM](https://notebooklm.google.com/) and all 19 of my notebooks loaded. That was the moment it clicked: my notebooks were no longer trapped in a browser tab — they were part of my project workspace.

[Frank: add a screenshot or terminal output of the notebook list here]

## Building a notebook from the project folder

The workflow I wanted looks like this:

1. Create a new notebook for the project — [Frank: which project to use as the demo example]
2. Add the selected sources from the project folder — [Frank: which sources, e.g. papers/docs/slides]
3. Ask questions against those sources from inside [Antigravity](https://antigravity.google/), without leaving the folder

[Frank: exact prompts you used, and one or two answers that impressed you]

## Generating the deck

This is where it connects back to my [previous post](/blog/google-notebooklm-after-gemini-pro-3/): once the sources are in [NotebookLM](https://notebooklm.google.com/), generate a slide deck or infographic from the selected sources, then download the result back into the project folder. The folder stays the single place where everything lives — sources in, deck out.

[Frank: the deck/infographic you generated, and how good the first draft was]

## Caveats

Two honest warnings:

- This is unofficial. [notebooklm-mcp-cli](https://pypi.org/project/notebooklm-mcp-cli/) uses [NotebookLM](https://notebooklm.google.com/)'s internal, undocumented APIs, which Google can change at any time. It works today; it may break tomorrow.
- The [MCP](https://modelcontextprotocol.io/) server exposes many tools, and they consume context. I toggle it off in [Antigravity](https://antigravity.google/) when I am not actively using [NotebookLM](https://notebooklm.google.com/).

## Closing

For me, the command line turned [NotebookLM](https://notebooklm.google.com/) from a website I visit into a tool my agent can use. Have you connected [NotebookLM](https://notebooklm.google.com/) to your own workflow — and if so, what did you build with it?
