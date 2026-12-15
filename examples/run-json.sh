#!/usr/bin/env bash
set -euo pipefail
echo 'Running MarkdownForge checks'
pytest -q
