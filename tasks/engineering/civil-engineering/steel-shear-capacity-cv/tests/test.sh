#!/bin/bash
set -euo pipefail

pytest "$(dirname "$0")/test_outputs.py"
