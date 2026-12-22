#!/usr/bin/env bash
if [[ -f "$1" ]]; then
        cat "$1" | cut -d, -f2,4 | sort
else
        echo "No existe: $1"
        exit 1
fi
