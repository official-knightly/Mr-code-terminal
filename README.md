<p align="center">
  <img src=".github/assets/mrcoder.svg" alt="MrCoder logo" width="180">
</p>

<h1 align="center">MrCoder</h1>
<p align="center">The open-source AI coding agent.</p>
<p align="center">
  <a href="https://github.com/official-knightly/MrCoder/actions/workflows/mrcoder-desktop.yml"><img alt="Desktop builds" src="https://img.shields.io/github/actions/workflow/status/official-knightly/MrCoder/mrcoder-desktop.yml?branch=dev&style=flat-square"></a>
  <a href="https://github.com/official-knightly/MrCoder/releases"><img alt="Releases" src="https://img.shields.io/github/v/release/official-knightly/MrCoder?include_prereleases&style=flat-square"></a>
  <a href="https://github.com/official-knightly/MrCoder/blob/dev/LICENSE"><img alt="License" src="https://img.shields.io/github/license/official-knightly/MrCoder?style=flat-square"></a>
</p>

MrCoder keeps the existing coding-agent interface and workflows while shipping under the MrCoder identity.

## Desktop installation

Download the latest development installers from the [MrCoder releases](https://github.com/official-knightly/MrCoder/releases/tag/mrcoder-dev-latest).

| Platform | Installer |
| --- | --- |
| Windows x64 | `.exe` |
| macOS Apple Silicon | `.dmg` |
| Linux x64 | `.AppImage`, `.deb`, or `.rpm` |

The desktop app keeps the existing interface and features. The application identity, installer metadata, bundled CLI name, and app icons use MrCoder branding.

## Local AI model

MrCoder includes **Gemma 4 E2B (Q4_0)** as its ultra-light local model.

- GGUF size: approximately 2.8 GB
- Minimum RAM: 4 GB
- Runtime: `node-llama-cpp`
- First use downloads the model from Hugging Face; later runs reuse the local file
- Model files are stored in `~/.mrcoder/models`
- Inference runs locally; the local model endpoint binds to `127.0.0.1`

An internet connection is required for the first model download. No cloud inference provider is required to run Gemma locally.

## Coding workflows

The existing coding-agent workflows remain available, including:

- **Build** — full-access coding agent
- **Plan** — read-only analysis and code exploration
- File operations, terminal commands, and permission prompts
- MCP integrations and the existing provider ecosystem
- Desktop app, CLI, and existing session workflows

The public CLI command is `mrcoder`. The legacy `opencode` command remains available as a compatibility alias.

## Development

Requirements: Bun and the platform build tools used by Electron.

```bash
bun install
bun run --cwd packages/desktop dev
```

Build the CLI and desktop app for the current platform:

```bash
bun run --cwd packages/cli script/build.ts
bun run --cwd packages/desktop build
bun run --cwd packages/desktop pack
```

The cross-platform installer workflow runs from GitHub Actions on pushes to `dev`.

## Project

- [Source code](https://github.com/official-knightly/MrCoder)
- [Issues and bug reports](https://github.com/official-knightly/MrCoder/issues)
- [Releases](https://github.com/official-knightly/MrCoder/releases)
- [Security policy](SECURITY.md)

