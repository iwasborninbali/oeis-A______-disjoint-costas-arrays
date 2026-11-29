#!/usr/bin/env bash
# The agent's exact.cpp, unchanged, on the lab's server: no 12 pairwise disjoint Costas arrays of order 13?
# From scratch (no checkpoint of the agent's container is used), five threads, no effective time cap.
cd "$(dirname "$(readlink -f "$0")")"
[ -d checkpoints/n13k12 ] && [ ! -f n13k12.started ] && { echo "checkpoints/n13k12 exists without our start marker" >&2; exit 2; }
date -u +%FT%TZ >> n13k12.started
./exact 13 12 10000000 5 >> n13k12.log 2>&1
s=$(grep '^SUMMARY' n13k12.log | tail -1)
/home/guide/home/bin/ring costas "Costas order 13, 12 arrays, the agent's program at home: ${s:-no summary line (look at ~/research/costas-agent-run/n13k12.log)}" || true
