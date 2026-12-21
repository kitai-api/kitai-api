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

- Never commit a real key. Public examples use placeholders only.
- Issue separate restricted-budget keys per integration. Keep keys in a secret manager or private process environment; do not put real keys in frontend code, shared configs, command history or issue reports.
- MCP client 1.0.1 accepts only the official HTTPS origin `https://api.kitai-api.ru` (an optional /v1 suffix is normalized). HTTP redirects are refused. The local process sends the key in the Authorization header, not in MCP tool arguments.
- The client masks exact occurrences of the configured key in HTTP response bodies and avoids returning raw transport errors. This is a safeguard, not a guarantee against disclosure by a compromised client or secret store.
- Revoke a leaked key in the [console](https://app.kitai-api.ru) and issue a new one. Rotate affected credentials even if the leaked file is subsequently deleted.
- The service's account authentication, server-side key storage and provider credentials are outside this repository's scope.
