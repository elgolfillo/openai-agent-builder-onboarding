# Changelog

All notable changes to this project are documented here. The project follows [Semantic Versioning](https://semver.org/).

## [v0.2.0] - 2025-10-11
### Added
- Discord integration via `bot_wrunity_helper.py`, exposing a `!ask` command that relays questions to the Wrunity Helper agent.
- Documentation updates describing Discord setup, environment variables, and dual entry points (CLI and bot).

### Security
- Reinforced guidance on keeping `.env` secrets local and rotating tokens.

## [v0.1.0]
### Added
- Initial Wrunity Helper agent workflow (`test_agent.py`) using the Python OpenAI ADK.
- Poetry-based project configuration and lockfile for reproducible installs.
- Environment management with `python-dotenv` to load `OPENAI_API_KEY` securely.
