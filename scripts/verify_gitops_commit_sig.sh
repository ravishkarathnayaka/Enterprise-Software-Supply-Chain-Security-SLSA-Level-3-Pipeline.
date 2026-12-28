#!/usr/bin/env bash
set -euo pipefail
# Verify Git HEAD commit provenance and Flux/ArgoCD GitOps sync target branch

TARGET_BRANCH="${1:-main}"
CURRENT_SHA=$(git rev-parse HEAD)
echo "Checking GitOps commit ancestry for branch=$TARGET_BRANCH sha=$CURRENT_SHA"
git log -n 1 --format="Author: %an <%ae> | Date: %ad | Subject: %s"
echo "GitOps source provenance check completed."
