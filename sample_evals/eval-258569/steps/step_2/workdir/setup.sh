#!/bin/bash
# Open this step: submit_answer records answers under this step's key.
set -euo pipefail
mkdir -p /var/lib/multistep
printf '%s\n' 2 > /var/lib/multistep/current_step
rm -f -- "$0"
