#!/bin/sh
set -eu
cd "$(dirname "$0")"
exec "${HOME}/.elan/bin/lean" Hadwiger.lean
