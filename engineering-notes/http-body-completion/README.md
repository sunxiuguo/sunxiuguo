# A valid JSON body is not a completed HTTP response

**A hands-on engineering note • 31 December 2026**

When an API client is collecting bytes for a JSON response, the last visible character can be a perfectly good closing brace. That is not necessarily the end of the HTTP message. If the application checks only whether those bytes parse, an interrupted response can appear to be a successful API call.

This is a particularly awkward failure for a model gateway or test runner that compares responses from several providers. A syntactically valid answer can still have arrived over a broken exchange. A green JSON check should not hide a transport failure.

## Make the failure happen on an actual socket

This reproduction avoids model accounts, API keys, external endpoints, and mock network clients. The accompanying [eof_demo.py](eof_demo.py) starts an HTTP/1.1 server on a random loopback port, then sends familiar-looking model-response JSON:

```json
{"choices":[{"message":{"content":"ok"}}]}
```

The server deliberately varies how it ends the response, without changing the valid JSON in the first three cases:

| Exchange | Bytes received | Parse buffered bytes even after an error | Require completed exchange |
|---|---:|---|---|
| Correct Content-Length | 42 | json_ok | json_ok |
| Advertised 49 bytes, closes after 42 | 42 | json_ok | transport_incomplete |
| Chunked body, final zero-size chunk missing | 42 | json_ok | transport_incomplete |
| Complete HTTP message, invalid JSON | 11 | invalid_json | invalid_json |

These are actual results from Python 3.12 with HTTPX 0.28.1, not a hypothetical table. The script asserts each result. It disables environment-proxy use and opens only loopback connections. Run it in a disposable virtual environment:

```sh
python -m venv .venv
# Activate the environment as appropriate for your shell.
python -m pip install httpx==0.28.1
python eof_demo.py
```

The key observation is that both faulty responses delivered *all 42 bytes of valid JSON*, yet HTTPX raised RemoteProtocolError when the iterator tried to finish: the length-delimited response was seven bytes short, and the chunked response lacked its completion marker. The unsafe consumer catches that error and still invokes the parser on its buffer. That is where the false success comes from; HTTPX itself did not mark the interrupted messages as complete.

The behavior makes sense under [RFC 9112 §8](https://www.rfc-editor.org/rfc/rfc9112.html#section-8): a chunked message that lacks its terminal chunk, or a length-delimited message that ends early, is incomplete. The JSON parser cannot check either property.

## One decision, two separate checks

The simplest repair is to keep the transport outcome separate from decoding the body. In the small reproduction:

```python
data = bytearray()
try:
    async with client.stream("GET", url) as response:
        response.raise_for_status()
        async for chunk in response.aiter_bytes():
            data.extend(chunk)
except httpx.RemoteProtocolError:
    return "transport_incomplete"

return decode_and_validate(data)
```

This is intentionally abbreviated code for the demonstration, not a production client. Distinguish non-success HTTP status, timeouts, cancellation, size limits, malformed data and transport/protocol errors in the actual API contract. Do not convert a user cancellation into an ordinary success, or use an unbounded buffer in production. HTTPX's [async streaming documentation](https://www.python-httpx.org/async/#streaming-responses) explains the context-managed lifecycle and the difference between decoded and raw byte iterators.

If an existing client already uses a normal fully buffered response method that propagates transport failures, there is no reason to add a second pass over the response. Preserve its error handling. The bug matters when a custom stream reader, recording layer, or fallback parser treats the accumulated prefix as a complete body.

## What to assert in a regression test

A test that only supplies malformed JSON misses this failure. Start with four distinct cases:

1. Correct framing and valid JSON, so a successful path stays successful.
2. Correct framing and malformed JSON, so parsing failures remain distinct.
3. Valid JSON followed by an abnormal stream end, so valid bytes cannot mask failure.
4. A separate cancellation or deadline test, so the fix does not hang waiting for a completion signal or pretend a timed-out request succeeded.

For SSE and other intentionally incremental APIs, the contract can be different: the consumer may deliberately stop at a documented terminal event. This demonstration is about **buffered JSON over HTTP/1.1**, not an assertion that every application must wait for HTTP socket closure, or an assurance about HTTP/2, TLS, SSE or every custom transport. Do not retry non-idempotent requests without considering whether the remote side may already have performed the operation.

## Why this example exists

An upstream [OpenAI API Tester issue #61](https://github.com/davlgd/openai-api-tester/issues/61) raised the related custom-stream failure. The associated [PR #62](https://github.com/davlgd/openai-api-tester/pull/62) was submitted with additional lifecycle and transport regression tests; it was open at the time of this note. The original issue describes a custom transport that reports an error after yielding valid JSON; its ordinary CLI already passed real truncated-response checks. This is a separate original socket-level example, not a claim that the upstream ordinary transport reproduces that issue or a copy of its implementation.

The practical takeaway: **validate both the transport and the payload.** A test report that counts successfully decoded JSON bodies without preserving transport failures can misstate the reliability of an API.

*AI-assisted technical writing and implementation; the experiment was actually executed. No customer data, private prompts, production claims, API keys, affiliate links or real provider traffic are part of this example.*
