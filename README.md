# Agent usage monitor

A tiny native macOS menu bar app that shows your **Claude** and **Codex** usage limits and service status at a glance.

```
Claude ▬▬░░ 2%    Codex ▬░░░ 7%
       ▬▬▬░ 18%
```

- **Menu bar:** each service gets mini bars. Claude shows weekly usage for all models on top and Fable below. Codex shows its 5-hour session on top and weekly usage below. Green means fine, orange is 70% or more, red is 90% or more. A small dot appears next to a name when that service is having an incident.
- **Click** to open a panel with progress bars, percent used and left, reset countdowns, plan badges, and live status from status.claude.com and status.openai.com.
- **Choose your agents:** open the panel’s gear menu to show Claude, Codex, or both. Your selection is saved on this Mac.
- **Starts automatically** at login.
- **Local build:** the menu bar app is compiled on your Mac.

## Install

Requirements: macOS 14 or later, plus Xcode Command Line Tools. The installer offers to install the Command Line Tools if they're missing.

```bash
git clone https://github.com/Sunny091/agent-usage-monitor.git
cd agent-usage-monitor
./install.sh
```

The installer asks whether to enable usage limits (see [Privacy](#privacy)). You can also skip the question:

```bash
./install.sh --with-limits   # show usage limits
./install.sh --privacy       # status pages only, never reads any credentials
```

To update, run `git pull && ./install.sh`. To uninstall, run `./uninstall.sh`.

## Choose which agents appear

Click the menu bar app, then the **gear icon** beside Refresh. The **Visible agents** popover has a switch for each agent, with a label showing whether it appears in the menu bar. For a Codex-only setup, turn **Claude** off and leave **Codex** on. Changes apply immediately to both the menu bar and the detail panel, and persist after restarting or reinstalling the app.

Both agents are shown by default. Hidden agents are no longer polled, and their saved logins are not read for new requests. If you turn off both agents, a settings icon stays in the menu bar so you can turn them back on.

## Privacy

This repository contains **no keys, accounts or personal data**. The app has two modes:

| Mode | What it reads | What it sends, and to whom |
|---|---|---|
| **Privacy mode** (default) | Nothing on your Mac | Anonymous `GET` requests to the public status pages `status.claude.com` and `status.openai.com` |
| **Usage limits** (opt-in) | Claude Code’s status-line readings, its saved login for missing limits, and the Codex CLI login (`~/.codex/auth.json`) | The Codex access token is sent to `chatgpt.com/backend-api/wham/usage`. Missing Claude limits use the Claude access token at `api.anthropic.com/api/oauth/usage`. |

In usage-limits mode the app:

- never writes, stores, logs, or refreshes credentials, so it can't break your CLI logins;
- never sends anything to third-party servers, and has no analytics or telemetry;
- stores only the Claude usage percentages, reset times and reporting time from the status line in app preferences.

You can switch modes at any time with the **Show usage limits** toggle at the bottom of the panel. The installer attaches the local reader to your Claude Code status line and preserves existing command output. Uninstalling removes the reader.

## How it works

- **Claude usage** shows the two weekly limits from Claude Code’s /usage view. Local status-line readings supply all-model usage. The account usage response supplies Fable’s model-specific percentage. The app reads the latest snapshot every minute and when the panel opens. Both windows keep their own latest reading and reporting time. A window shows “Awaiting Claude Code” until a reading arrives or after its last reading expires. An asterisk in the menu bar marks a last-known reading at least 30 minutes old. A partial response or failed refresh preserves each reading until its window resets. If either window is missing or at least 30 minutes old, the monitor automatically checks the account usage endpoint at most once every 30 minutes. Each window uses the most recently reported value. After HTTP 429 the monitor waits at least one hour and honors longer Retry-After values. The cooldown survives restarts. See the [Claude Code status-line documentation](https://code.claude.com/docs/en/statusline).
- **Codex usage and service status** refresh every minute, on wake and when the panel opens.
- **Launch at login:** a user LaunchAgent at `~/Library/LaunchAgents/io.github.agent-usage-monitor.plist`.
- **The app** is installed to `~/Applications/AgentUsageMonitor.app`, ad-hoc signed, and runs without a Dock icon.

## Troubleshooting

| Message | Fix |
|---|---|
| Awaiting Claude Code | A supported Claude Code session supplies limits after a model response. A project-specific status line may override the user-level reader. |
| `Not logged in to Codex` | Run `codex login`. |
| `Token expired – open the CLI once to refresh` | Run `codex` once to refresh its login. |
| Nothing in the menu bar | The menu bar may be full. Hide other icons, or hold ⌘ and drag icons to make room. |

The usage endpoints are undocumented and may change without notice.

## License

MIT
