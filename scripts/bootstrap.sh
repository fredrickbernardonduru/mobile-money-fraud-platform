#!/usr/bin/env bash
set -euo pipefail

echo "Bootstrapping mobile-money-fraud-platform environment..."
cp -n .env.example .env || true
echo "Done."
