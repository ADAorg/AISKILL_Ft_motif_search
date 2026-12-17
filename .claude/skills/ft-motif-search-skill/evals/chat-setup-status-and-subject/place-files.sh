#!/usr/bin/env bash
# Stand-in setup logs, as the chat skill's background jobs write them part-way through.
set -eu
mkdir -p home
printf 'STAGE rsat start\nSTAGE logos ready\n' > home/rsat_install.log
printf 'STAGE genome start\n' > home/genome_fetch.log
