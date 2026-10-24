# Contributing

Thanks for taking the time to improve the developer kit.

## What is welcome

- Fixes and improvements to the MCP server in `mcp/`.
- New examples for popular SDKs, languages and agent frameworks.
- Corrections in the documentation: unclear steps, broken links, wrong IDs.
- Bug reports with a reproducible case.

## What is not in this repository

The Китай-API backend, billing, routing and provider integrations are not public. Please do not ask for that code or for internal endpoints.

## Before opening a pull request

1. Do not include real API keys, account data or customer data.
2. Run the MCP tests:

   ```bash
   cd mcp
   uv sync --extra dev
   uv run pytest
   ```

3. Keep the change focused. One fix or one example per pull request.
4. Describe what changed and how you tested it.

## Language

Documentation is in English and Russian. Examples and code comments are in English. Russian comments are fine in the Russian docs.

## License

By contributing, you agree that your contribution is released under the [MIT License](LICENSE).
