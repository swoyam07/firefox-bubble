#!/usr/bin/env python3
"""Playback-only filter for the PulseAudio/PipeWire socket.

usage: audio-only-proxy.py LISTEN_SOCKET REAL_SOCKET

The sandbox talks to LISTEN_SOCKET. Only the commands needed to play sound are
forwarded; everything else (recording, listing microphones, loading modules...)
is answered with "access denied".
"""
import os, socket, struct, sys, threading

CONTROL = 0xFFFFFFFF          # channel number used for commands
MAX_FRAME = 16 * 1024 * 1024
AUTH = 8
ALLOWED = {
    3, 4,            # create / delete playback stream
    8, 9,            # auth, set client name
    10, 12, 13, 14,  # lookup sink, drain, stat, playback latency
    20, 21, 22,      # server info, sink (speaker) info
    29, 35, 37,      # sink-input info, subscribe, stream volume
    41, 42, 43, 46,  # pause, flush, trigger, rename playback stream
    60, 72, 74,      # prebuffer, buffer attributes, sample rate
    81, 82, 84, 85,  # playback stream / client properties
}


def read_exact(sock, n):
    buf = bytearray()
    while len(buf) < n:
        part = sock.recv(n - len(buf))   # plain recv: passed file descriptors are dropped
        if not part:
            raise EOFError
        buf += part
    return bytes(buf)


def read_frame(sock):
    head = read_exact(sock, 20)
    length, channel, _, _, flags = struct.unpack(">5I", head)
    if length > MAX_FRAME or flags & 0xFF000000:   # shared-memory frames are refused
        raise ValueError("unexpected frame")
    return head, channel, read_exact(sock, length)


def to_server(client, server, lock):
    while True:
        head, channel, body = read_frame(client)
        if channel == CONTROL:
            if len(body) < 10 or body[0:1] != b"L" or body[5:6] != b"L":
                raise ValueError("bad command")
            cmd, tag = struct.unpack(">I", body[1:5])[0], body[6:10]
            if cmd not in ALLOWED:
                if os.environ.get("AUDIO_PROXY_DEBUG"):
                    print("audio filter: refused command", cmd, file=sys.stderr, flush=True)
                err = b"L" + struct.pack(">I", 0) + b"L" + tag + b"L" + struct.pack(">I", 1)
                with lock:
                    client.sendall(struct.pack(">5I", len(err), CONTROL, 0, 0, 0) + err)
                continue
            if cmd == AUTH:   # clear the shared-memory flags in the version field
                if len(body) < 15 or body[10:11] != b"L":
                    raise ValueError("bad auth")
                version = struct.unpack(">I", body[11:15])[0] & 0xFFFF
                body = body[:11] + struct.pack(">I", version) + body[15:]
        server.sendall(head + body)


def to_client(server, client, lock):
    while True:
        head, _, body = read_frame(server)
        with lock:
            client.sendall(head + body)


def pump(func, a, b, lock):
    try:
        func(a, b, lock)
    except (EOFError, OSError, ValueError):
        pass
    for s in (a, b):
        try:
            s.shutdown(socket.SHUT_RDWR)
        except OSError:
            pass


def main():
    listen, real = sys.argv[1:3]
    os.umask(0o177)
    srv = socket.socket(socket.AF_UNIX)
    srv.bind(listen)
    srv.listen(16)
    while True:
        client, _ = srv.accept()
        server = socket.socket(socket.AF_UNIX)
        try:
            server.connect(real)
        except OSError:
            client.close()
            continue
        lock = threading.Lock()
        for f, a, b in ((to_server, client, server), (to_client, server, client)):
            threading.Thread(target=pump, args=(f, a, b, lock), daemon=True).start()


main()
