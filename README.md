# tripo-prompt

A Claude skill for Tripo Studio (AI image-to-3D and text-to-3D): the input pictures and their checks, the prompts, the settings card (generator, polycount, texture, export), moving versus steady models, and reading the result to fix the next try. Made for game assets drawn first in 2D.

It writes prompts and settings only; you run them in the tool yourself.

## Install in Claude Code

macOS or Linux:

```
git clone https://github.com/Sabdakan/tripo-prompt-skill.git ~/.claude/skills/tripo-prompt
```

Windows (PowerShell):

```
git clone https://github.com/Sabdakan/tripo-prompt-skill.git "$env:USERPROFILE\.claude\skills\tripo-prompt"
```

**Update** to the newest version at any time:

```
git -C ~/.claude/skills/tripo-prompt pull
```

(on Windows: `git -C "$env:USERPROFILE\.claude\skills\tripo-prompt" pull`)

## Install in the Claude app

Download [tripo-prompt.zip](https://github.com/Sabdakan/tripo-prompt-skill/releases/latest/download/tripo-prompt.zip) and add it in the app's Skills settings. The link always gives the newest version: download it again and replace the skill to update.

## Your own project's rules

Write them in a file named `PROJECT-NOTES.md` beside `SKILL.md`: your style, your characters, sizes, who makes what. The skill reads it first, and its rules win over the skill's defaults. Git ignores the file, so updates never touch it.

## Start here

Read [MANUAL.md](MANUAL.md): how to talk to the skill and what each answer contains.

Works well with [dreamina-prompt](https://github.com/Sabdakan/dreamina-prompt-skill).
