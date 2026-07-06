# RB Interlinker — Onboarding & Usage Guide

**For copywriters who have never used a command line before.**

This guide walks you, step-by-step, from "I have a Windows laptop and a blog draft" to "Claude just suggested 5 internal links for my draft." No prior experience needed. If a step uses a word you don't know, it's explained in the next paragraph.

---

## What is this thing?

**RB Interlinker** is a tool that reads your draft blog post (for blog.ritchiebros.com) and suggests internal links to add before you publish — the same kind of links the team is adding to old posts in bulk. It tells you:

- **What anchor text to use** (the blue, clickable words).
- **What page that link should point to.**
- **Why** it picked that link.

It will *not* publish anything. It only suggests. You still copy the final draft into WordPress yourself.

To use it, you talk to **Claude** — an AI assistant from Anthropic. You'll run Claude in a small black-and-white text window on your computer called **PowerShell**. Don't worry, you only type a handful of commands ever.

---

## What you need before you start

1. A Windows 10 or Windows 11 laptop.
2. About 20 minutes for the one-time setup.
3. An Anthropic account (the company that makes Claude). If you don't have one, sign up at **claude.ai** with your work email — your team lead can confirm whether the company already has a workspace you should join.
4. Your blog draft, saved as a `.txt`, `.md`, or `.docx` file somewhere on your computer (Desktop is fine).

---

## Part 1 — One-time setup (do this once, ever)

### Step 1.1 — Open PowerShell

PowerShell is a text window where you type commands instead of clicking buttons.

1. Press the **Windows key** on your keyboard (the one with the little flag).
2. Type the word `powershell`.
3. Click **Windows PowerShell** in the results.

A dark blue window opens with a blinking cursor. That's PowerShell. Leave it open.

> **Tip:** If you ever close PowerShell by accident, just open it again the same way. Nothing you did before is lost.

### Step 1.2 — Install Node.js

Node.js is a small program that Claude needs in order to run. You only install it once.

1. Open your web browser and go to **https://nodejs.org**.
2. Click the big green button that says **LTS** (it stands for "Long Term Support" — that's the stable version).
3. A file ending in `.msi` downloads. Double-click it.
4. Click **Next, Next, Next, Install, Finish**. Accept all the defaults. Don't tick any extra boxes.
5. **Close your PowerShell window and open a new one.** This is important — PowerShell only sees Node.js after you reopen it.

To check it worked, type this in the new PowerShell window and press Enter:

```
node --version
```

You should see something like `v22.10.0`. If you see a version number, you're done with this step.

### Step 1.3 — Install Claude Code

Claude Code is the version of Claude that runs in PowerShell. To install it, type this exact line in PowerShell and press Enter:

```
npm install -g @anthropic-ai/claude-code
```

You'll see lots of text scroll by for about a minute. When it stops and your cursor is blinking again, it's done.

To check it worked, type:

```
claude --version
```

You should see a version number. If you do, great — Claude is installed.

### Step 1.4 — Log in to Claude

In PowerShell, type:

```
claude
```

The first time you run this, Claude will open your web browser and ask you to log in to your Anthropic account. Log in. Once it says "Login successful," close the browser tab and come back to PowerShell.

When PowerShell shows a prompt like `>` or a chat-style cursor, Claude is running and waiting for you. For now, type:

```
/exit
```

…and press Enter to close Claude. You'll come back to it in a minute.

### Step 1.5 — Install the RB Interlinker skill

A **skill** is a folder of instructions that teaches Claude how to do one specific job — in our case, how to suggest internal links the way the RB editorial team wants them done.

Easiest way to install it (no Git needed):

1. In your browser, open the skill's GitHub page (your team lead will give you the link, it looks like `https://github.com/<something>/rb-interlinker-skill`).
2. Click the green **Code** button → **Download ZIP**.
3. The file `rb-interlinker-skill-main.zip` lands in your Downloads folder.
4. **Right-click** the ZIP → **Extract All…** → click **Extract**. You now have a folder called `rb-interlinker-skill-main`.
5. Open **File Explorer** and paste this into the address bar at the top, then press Enter:

   ```
   %USERPROFILE%\.claude\skills
   ```

   If the folder doesn't exist yet, File Explorer will say so — just create it: right-click in the empty area → **New → Folder** → name it `skills`. You may also need to create the parent `.claude` folder first the same way.

6. **Rename** the extracted folder from `rb-interlinker-skill-main` to just `rb-interlinker`, and **drag it into** `skills`.

You should now have a folder at:

```
C:\Users\<your-name>\.claude\skills\rb-interlinker\
```

Inside it you'll see `SKILL.md`, a `data` folder, an `examples` folder, etc. If you see those, the skill is installed.

**Setup is done. You will never have to do Part 1 again.**

---

## Part 2 — Using the skill on a draft

This is what you'll do every time you have a new draft.

### Step 2.1 — Put your draft somewhere easy

Save your draft to your Desktop. Call it something simple like `edmonton-recap.md` or `edmonton-recap.docx`. The skill accepts:

- Markdown (`.md`)
- Plain text (`.txt`)
- HTML (`.html`)
- Word documents (`.docx`)

> **About .docx:** Claude can read Word documents directly. You don't have to convert anything. Just save your draft as a normal `.docx` and point Claude at it.

### Step 2.2 — Open PowerShell in your Desktop folder

In PowerShell, type:

```
cd $HOME\Desktop
```

…and press Enter. `cd` means "change directory" — basically, "go to this folder." You're now telling Claude to work out of your Desktop.

### Step 2.3 — Start Claude

Type:

```
claude
```

…and press Enter. Claude starts and shows you a prompt where you can type messages, just like a chat app.

### Step 2.4 — Ask Claude to interlink your draft

Type a message like this (you can copy it word-for-word, just change the filename):

```
Please interlink edmonton-recap.docx using the rb-interlinker skill.
```

Press Enter. Claude will:

1. Read your draft.
2. Classify what kind of article it is (event recap, how-to guide, buying guide, market report, or other).
3. Read the catalog of 467 approved internal link targets.
4. Suggest links, each with: the exact anchor text, the URL it should point to, which section of your draft it goes in, and why it's a good fit.
5. End with a **SUMMARY** that flags anything you should know about (e.g., "this how-to draft has no mid-article call-to-action — consider adding one").

### Step 2.5 — Review the suggestions

Claude will print blocks like this:

```
[anchor: "upcoming auctions in Edmonton"]
→ target: https://www.rbauction.com/heavy-equipment-auctions/nisku-ab-2026150
→ pool: category
→ priority: no
→ slot: upcoming-auction-same-city
→ section: "What's next"
→ rationale: Event page is the next scheduled Nisku/Edmonton auction; matches the recap's region exactly.
```

For each one, you decide:

- **Accept it:** copy the anchor text and URL into your draft in WordPress.
- **Edit it:** maybe you'd phrase the anchor slightly differently — that's fine, just keep the URL.
- **Reject it:** if you don't like it, ignore it. Claude won't argue.

### Step 2.6 — Ask for the linked draft if you want it

If you'd rather get the whole draft back with the links already inserted (as Markdown), just say:

```
Great. Now give me the full draft back with the accepted links inserted as Markdown.
```

Claude will paste back your draft with `[anchor text](url)` style links in place. Copy that into WordPress's text/HTML view.

### Step 2.7 — Exit Claude

When you're done, type:

```
/exit
```

…and press Enter. You can close PowerShell now. You're done.

---

## Part 3 — Auto-pilot mode (`--dangerously-skip-permissions`)

By default, every time Claude wants to read a file or do something on your computer, it stops and asks you "is it OK if I read this file?" That's safe, but for this skill it gets annoying fast — the skill reads the same few files every time, and they're all files you put there yourself.

There's a flag (a fancy word for "option") you can add when you start Claude that tells it: *don't ask me, just go.* It's called `--dangerously-skip-permissions`.

### When is this safe?

The RB Interlinker skill is **read-only by design**. It reads your draft, reads the catalog, prints suggestions. It does not edit your draft, does not upload anything, does not touch WordPress. So if you're only using Claude for this skill, auto-pilot mode is reasonable.

### How to use it

Instead of typing `claude`, type:

```
claude --dangerously-skip-permissions
```

That's it. Now Claude won't pause to ask for permission — it'll just read your draft and print suggestions in one go.

### A long flag is annoying. Make a shortcut.

If you'd like a shorter command, paste this into PowerShell **once**:

```
notepad $PROFILE
```

If Notepad asks whether to create a new file, click **Yes**. In the file that opens, paste this line:

```
function rbclaude { claude --dangerously-skip-permissions $args }
```

Save the file, close Notepad, **close PowerShell, and reopen it.** Now you can just type:

```
rbclaude
```

…instead of the long flag, every time.

### When NOT to use auto-pilot

- If you start using Claude for other things — writing emails, editing files, running scripts — go back to plain `claude` (with permissions on). Auto-pilot turns *all* permission prompts off, not just the ones for this skill.
- If you're not 100% sure what file you just pointed Claude at. With permissions on, Claude will tell you "I'm about to read X" before doing so — a useful safety net.
- On a work-issued laptop where IT has rules about what tools can run unattended. Ask your IT person first.

> **Rule of thumb:** use `--dangerously-skip-permissions` when you're doing the same routine task over and over (like interlinking drafts). Turn it off the moment you're doing something new or unfamiliar.

---

## Tips & tricks

### Tip 1 — Drag-and-drop the file path

In Step 2.4, instead of typing the filename, you can drag the draft file from your Desktop straight into the PowerShell window. Windows will paste the full path for you. Then write your sentence around it:

```
Please interlink C:\Users\me\Desktop\edmonton-recap.docx using the rb-interlinker skill.
```

### Tip 2 — Ask follow-up questions

Claude remembers the conversation, so you can keep talking:

- *"Why didn't you suggest a link to the financing page?"*
- *"Add one more link in the conclusion section if you can find a tight fit."*
- *"Re-do the picks but skip the priority-flagged ones."*

### Tip 3 — Always read the SUMMARY block

The summary tells you when something needs your attention. The most common flag is **"Mid-article CTA position check: FAIL"** — that means your how-to article doesn't have a "next step" link before the last quarter of the body. Add one before publishing.

### Tip 4 — Save Claude's suggestions

Claude doesn't auto-save your conversation. If you want to keep the suggestions, copy the whole output and paste it into your draft document at the bottom, or into a Notes app. Once you exit, the conversation is gone.

### Tip 5 — Don't trust loose picks

The skill is built to drop weak links. If Claude says "I considered X but it was a loose fit, so I dropped it," trust that. Two strong links beat five mediocre ones for SEO.

---

## Common problems & how to fix them

**"`claude` is not recognized as a command."**
→ You skipped Step 1.3 or you didn't close-and-reopen PowerShell after installing Node.js. Reopen PowerShell and try again. If still broken, re-run `npm install -g @anthropic-ai/claude-code`.

**"`node` is not recognized as a command."**
→ Node.js didn't install correctly, or you didn't reopen PowerShell. Reinstall from nodejs.org, then **fully close every PowerShell window** and open a new one.

**Claude says it can't find the skill.**
→ The skill folder is in the wrong place. Open File Explorer, paste `%USERPROFILE%\.claude\skills` into the address bar, and confirm there's a folder called exactly `rb-interlinker` (not `rb-interlinker-main`, not `rb-interlinker-skill`). Rename it if needed.

**Claude says it can't read my .docx.**
→ Make sure the file isn't open in Word at the same time. Word locks the file. Close Word, then re-run the command.

**Claude suggests the same link twice.**
→ Tell it: "You proposed two links to the same URL. Pick the better one and drop the other." It'll fix the output.

**PowerShell pasted my command on multiple lines.**
→ When copying multi-line commands, paste them one line at a time. Or use **right-click** in PowerShell to paste, which usually handles multi-line correctly.

---

## Quick reference card

Print or pin this to your monitor.

| What you want to do | What to type |
|---|---|
| Start Claude | `claude` |
| Start Claude in auto-pilot mode | `claude --dangerously-skip-permissions` |
| Go to your Desktop | `cd $HOME\Desktop` |
| Ask Claude to interlink a draft | `Please interlink <filename> using the rb-interlinker skill.` |
| Get the linked draft back as Markdown | `Now give me the full draft with the accepted links inserted as Markdown.` |
| Exit Claude | `/exit` |
| Where the skill lives | `%USERPROFILE%\.claude\skills\rb-interlinker\` |

---

## When to ask for help

If something doesn't work and the troubleshooting section above doesn't fix it, message your team lead or whoever set this up for you. Include:

1. The exact command you typed.
2. The exact error message PowerShell or Claude printed back (a screenshot is fine).
3. What step of this guide you were on.

That's almost always enough information to fix the problem in one back-and-forth.

Happy interlinking.
