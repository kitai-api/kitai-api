# Errors

The API uses standard HTTP codes and returns a JSON body with `error.message`.

| Code | What it means | What to do |
| --- | --- | --- |
| 400 | Bad request: invalid JSON, empty `messages`, unknown model ID | Check the body and the model ID against the [catalog](models.md) |
| 401 | Key missing, invalid or revoked | Check the `Authorization` header; issue a new key |
| 402 / 403 | Not enough balance, or the key has no access to this model | Top up the balance, check the key limits in the console |
| 404 | Wrong path | Check `base_url` and `/chat/completions` |
| 429 | Too many requests | Reduce concurrency; retry with backoff |
| 500–504 | Provider-side failure | Retry later; check [status](https://kitai-api.ru/status.html) |

Example error body:

```json
{
  "error": {
    "message": "Invalid API key",
    "type": "invalid_request_error"
  }
}
```

## Retries

- Retry `429` and `5xx` with exponential backoff: 1 s, 2 s, 4 s, 8 s.
- Do not retry `400`, `401`, `402`, `403` or `404` without changing the request.
- Use an idempotency key on your side if a retry could duplicate a paid request.

## Streaming errors

If a stream breaks in the middle, the connection closes without `data: [DONE]`. Treat the answer as incomplete and decide whether a retry is safe for your use case.
