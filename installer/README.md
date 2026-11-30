# UI Spec Studio

Use the UI Spec Studio Skill with **Codex, Claude Code, Cursor, OpenCode or Antigravity**.

## Install

```powershell
npx --yes ui-spec-studio@latest
```

Choose your tool and whether to install for the current project or all projects under your user account.

To install directly for Antigravity or Codex:

```powershell
npx --yes ui-spec-studio@latest install --agent antigravity --global
npx --yes ui-spec-studio@latest install --agent codex --global --lang zh
```

Both Antigravity and Codex install to `.agents/skills/ui-spec` (project) and `~/.agents/skills/ui-spec` (`--global`). When installing globally for Antigravity, an older `~/.gemini/config/skills/ui-spec` copy is automatically cleaned up so it cannot shadow `~/.agents/skills/ui-spec`. When upgrading or uninstalling Codex, unmodified legacy managed custom roles under `.codex/` are cleaned up automatically while preserving user edits.

## Already have UI Spec Studio?

The installer lets you keep the current version or back it up and update. When you choose backup and update, uninstalling restores the previous installation.

For a terminal without interactive prompts, explicitly allow the backup:

```powershell
npx --yes ui-spec-studio@latest install --agent codex --global --migrate --no-tui
```

Existing files are never replaced without your choice or an explicit migration option.

## Check, update or uninstall

```powershell
npx --yes ui-spec-studio@latest status --agent antigravity --global
npx --yes ui-spec-studio@latest install --agent antigravity --global --upgrade
npx --yes ui-spec-studio@latest uninstall --agent antigravity --global
```

**Requirements:** Node.js 20 or newer. No custom subagent adapters or Python runtime are required for installation.

For more help, run `npx --yes ui-spec-studio@latest --help --lang zh`.

[Installation guide](https://github.com/D1ChangGeng/UI-Spec-Studio/blob/main/docs/INSTALL.md) · [简体中文说明](https://github.com/D1ChangGeng/UI-Spec-Studio/blob/main/README.zh-CN.md)
