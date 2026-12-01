# zerohttpd: HTTP server concurrency in C

`zerohttpd` is a Unix C teaching project that builds seven versions of a small HTTP server. The versions let learners compare how a server handles one request at a time, processes, threads, worker pools, `poll`, and Linux `epoll`.

## What is implemented

The Makefile builds these targets from separate source files:

| Target | Source | Concurrency model |
| --- | --- | --- |
| `iterative` | `01_iterative/main.c` | One accepted client handled before accepting the next |
| `forking` | `02_forking/main.c` | A child process per accepted connection |
| `preforked` | `03_preforked/main.c` | Pre-created worker processes |
| `threaded` | `04_threaded/main.c` | A thread per accepted connection |
| `prethreaded` | `05_prethreaded/main.c` | Pre-created worker threads |
| `poll` | `06_poll/main.c` | One event loop using `poll` |
| `epoll` | `07_epoll/main.c` | Linux event loop using `epoll` |

The server serves the bundled static content and has a Redis-backed `/guestbook` route. All variants expect Redis at `127.0.0.1:6379` by default; the executable accepts the HTTP port and Redis IPv4 address as positional arguments. The code is explicitly Unix-oriented; `epoll` is Linux-specific.

This is an instructional prototype, not a general-purpose or secure HTTP server. It has a narrow HTTP parser, closes the client connection after handling a request, and should only be run in a controlled local environment. Do not expose it to untrusted networks. The source should receive a security review before reuse; its request handling uses low-level C buffer and socket operations.

## Requirements

- Linux or another POSIX-like environment with GCC and GNU Make; use WSL for a Windows workstation.
- Redis available at `127.0.0.1:6379` for the guestbook implementation.
- The `epoll` target requires Linux. The project has no bundled Redis service or benchmark harness.

## Build

From this directory:

```sh
make iterative
make forking
make preforked
make threaded
make prethreaded
make poll
make epoll
```

Each command creates a binary in the project directory. `make all` builds all seven. The `threaded` and `prethreaded` targets link pthread support. On systems where `gcc` needs the standard pthread flag at compile time, use `-pthread` in those targets.

## Run and inspect

Start Redis separately, then run one target in the foreground:

```sh
./iterative 8000 127.0.0.1
```

Open `http://127.0.0.1:8000/` or `http://127.0.0.1:8000/guestbook`. Stop it with Ctrl+C. Try the other binary names on a different port after stopping the first server. Do not compare throughput without controlling hardware, Redis state, request mix, and client load; no benchmark results are provided by this repository.

Remove generated binaries with `make clean`.

## Architecture and learning path

Start with `01_iterative/main.c`: socket creation, bind/listen, accept, parse a request, write a response, and close the connection. Compare the loop and client handling in each later source. `poll` and `epoll` multiplex many file descriptors in one process, while fork/thread variants allocate execution resources per client or per worker. Redis is used by the guestbook route to store a visitor counter and submitted entries.

## Troubleshooting

- `make: gcc: command not found`: install GCC and Make in a supported Unix-like environment.
- `Address already in use`: stop the other server or choose a different first argument port.
- Startup exits while connecting to Redis: start Redis and verify `127.0.0.1:6379`, or pass a Redis server IPv4 address as the second argument.
- `epoll` headers are unavailable: build on Linux; it is not a portable POSIX API.
- `/guestbook` fails: verify Redis is reachable and the expected template path is present from the project working directory.

## Verification status and extensions

The repository contains the seven source variants and a Makefile, but no automated tests. A native compiler and Redis were not available in this review environment, so compilation and runtime behavior have not been verified here. Good extensions include request-parser tests, graceful shutdown, bounded worker pools, correct HTTP framing, and a repeatable benchmark harness; these are not implemented features.
