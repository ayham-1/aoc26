#!/bin/sh

tmux new-session -s aoc -n code -d

tmux new-window -t aoc:2 -n files
tmux new-window -t aoc:3 -n git

tmux send-keys -t 'code' 'nvim' Enter

tmux send-keys -t 'files' 'man tmux' Enter

tmux send-keys -t 'git' 'git log' Enter

tmux select-window -t aoc:1
tmux -2 attach-session -t aoc
