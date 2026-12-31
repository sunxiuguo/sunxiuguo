"""Reproduce JSON-complete but HTTP-incomplete bodies via an isolated loopback server."""
import asyncio
import json
from dataclasses import dataclass

import httpx

PAYLOAD = b'{"choices":[{"message":{"content":"ok"}}]}'
INVALID = b'{"choices":'

@dataclass(frozen=True)
class Result:
    verdict: str
    received_bytes: int

async def serve_case(reader, writer, case):
    try:
        await reader.readuntil(b"\r\n\r\n")
        payload = INVALID if case == "invalid_json" else PAYLOAD
        if case == "missing_chunk_terminator":
            headers = b"HTTP/1.1 200 OK\r\nContent-Type: application/json\r\nTransfer-Encoding: chunked\r\nConnection: close\r\n\r\n"
            body = f"{len(payload):X}\r\n".encode() + payload + b"\r\n"
        else:
            length = len(payload) + (7 if case == "short_content_length" else 0)
            headers = f"HTTP/1.1 200 OK\r\nContent-Type: application/json\r\nContent-Length: {length}\r\nConnection: close\r\n\r\n".encode()
            body = payload
        writer.write(headers + body)
        await writer.drain()
    finally:
        writer.close()
        await writer.wait_closed()

def parse(data):
    try:
        value = json.loads(data)
    except (ValueError, UnicodeError):
        return Result("invalid_json", len(data))
    return Result("json_ok" if isinstance(value, dict) else "wrong_shape", len(data))

async def consume(url, *, unsafe):
    data = bytearray()
    completed = False
    try:
        async with httpx.AsyncClient(trust_env=False, timeout=3.0) as client:
            async with client.stream("GET", url) as response:
                response.raise_for_status()
                async for chunk in response.aiter_bytes():
                    data.extend(chunk)
                completed = True
    except httpx.RemoteProtocolError:
        # The anti-pattern: interpreting partial accumulated bytes as a success.
        if unsafe:
            return parse(data)
        return Result("transport_incomplete", len(data))
    if not completed:
        return Result("transport_incomplete", len(data))
    return parse(data)

async def run():
    expected = {
        "clean": ("json_ok", "json_ok"),
        "short_content_length": ("json_ok", "transport_incomplete"),
        "missing_chunk_terminator": ("json_ok", "transport_incomplete"),
        "invalid_json": ("invalid_json", "invalid_json"),
    }
    print(f"HTTPX {httpx.__version__}; body={len(PAYLOAD)} bytes")
    for case, (want_old, want_new) in expected.items():
        server = await asyncio.start_server(
            lambda r, w: serve_case(r, w, case), "127.0.0.1", 0
        )
        async with server:
            port = server.sockets[0].getsockname()[1]
            url = f"http://127.0.0.1:{port}/"
            old = await consume(url, unsafe=True)
            new = await consume(url, unsafe=False)
            assert old.verdict == want_old, (case, old)
            assert new.verdict == want_new, (case, new)
            assert old.received_bytes == new.received_bytes
            print(f"{case}: received={old.received_bytes}; unsafe={old.verdict}; checked={new.verdict}")

if __name__ == "__main__":
    asyncio.run(run())
