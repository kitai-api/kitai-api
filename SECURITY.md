# Security policy

## Reporting a vulnerability

Email **support@kitai-api.ru** with `Security` in the subject. Include:

- what is affected: the MCP server, an example, documentation or the service;
- steps to reproduce, or a proof of concept;
- the commit or version you tested.

Do not open a public issue for a vulnerability. We will confirm receipt and keep you updated.

## Scope

This repository contains a client-side MCP server, examples and documentation. It has no access to the Китай-API backend.

The production service at `api.kitai-api.ru` has its own perimeter. Do not run scans, load tests or exploitation attempts against it without written permission. Testing that affects other customers, availability or data is out of scope.

## API keys

- Never commit a real key. The only key in this repository is the placeholder `sk-kitai-your-key`.
- If a key leaks, revoke it in the console at [app.kitai-api.ru](https://app.kitai-api.ru) and issue a new one.
- The MCP server sends the key only to the configured HTTPS endpoint. It refuses non-HTTPS URLs and any redirect, so the key cannot be forwarded to another host.
