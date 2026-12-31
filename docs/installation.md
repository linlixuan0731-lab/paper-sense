# Installing Paper Sense

You need Codex or Hermes with a model, permission to read and write files, and Python 3.9 or newer. The scripts use the standard library. Independent research requires web access.

## 1. Find the folder to copy

Extract the ZIP file.

- **Skill ZIP** — look for `paper-sense/SKILL.md`.
- **GitHub source ZIP** — open the extracted project and then `skill/paper-sense/`.

Copy the folder that directly contains `SKILL.md`, including its contents.

## 2. Install it

| Agent | Parent directory | Final file |
| --- | --- | --- |
| [Codex](https://learn.chatgpt.com/docs/build-skills) | `~/.agents/skills/` | `~/.agents/skills/paper-sense/SKILL.md` |
| Hermes, default home | `~/.hermes/skills/research/` | `~/.hermes/skills/research/paper-sense/SKILL.md` |

On macOS, open Finder, press **Shift + Command + G** and enter the parent directory. If it is missing, start at your home folder, press **Shift + Command + period** to see hidden folders and create any missing directories.

On Linux, open your home folder and show hidden files. In many file managers, **Ctrl + H** toggles them. On Windows with native Codex, enter `%USERPROFILE%\.agents\skills` in File Explorer. If your agent runs in WSL, a container or a remote computer, use the home directory there. A custom Hermes profile may use a separate skills directory.

Paste the copied folder into the parent directory. Start a fresh session.

## 3. Check installation

In Codex, type `$paper-sense` and look for the skill. In Hermes, start a session with `hermes chat -s paper-sense`. Provide an accessible paper in a writable folder.

~~~text
Use Paper Sense to assess the attached study for a science feature.
Save the brief and evidence record here and tell me where to find them.
~~~

Open the run's `final/` folder. It should contain `research-brief.md` and `evidence.json`. Ask which evidence supports the headline. You can also [inspect a saved example](../examples/dna-state-machine/README.md) without running a model.

## Troubleshooting

- **Missing skill** — check for an extra level such as `paper-sense/paper-sense/SKILL.md`. Check that you installed it where your agent runs.
- **Python error** — ask the agent to check its Python version.
- **Only a citation is available** — provide a PDF you have permission to use. A DOI cannot guarantee full-text access.
- **Missing sources** — check web search access.
- **Missing outputs** — ask for the exact save path and any validation error.

To update, move the old copy outside the skills directory before installing a replacement. To uninstall, remove only the skill folder. Keep your reports separately.
