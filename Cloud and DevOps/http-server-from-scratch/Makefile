iterative: 01_iterative/main.c
		gcc -o $@ $<

forking: 02_forking/main.c
		gcc -o $@ $<

preforked: 03_preforked/main.c
		gcc -o $@ $<

threaded: 04_threaded/main.c
		gcc -pthread -o $@ $<

prethreaded: 05_prethreaded/main.c
		gcc -pthread -o $@ $<

poll: 06_poll/main.c
		gcc -o $@ $<

epoll: 07_epoll/main.c
		gcc -o $@ $<

all: iterative forking preforked threaded prethreaded poll epoll

.PHONY: all iterative forking preforked threaded prethreaded poll epoll clean

clean:
	rm -f iterative forking preforked threaded prethreaded poll epoll
