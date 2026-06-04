#!/bin/zsh
set -euo pipefail

ROOT="$(cd "$(dirname "$0")" && pwd)"
cd "$ROOT"

if [ ! -d "task_manager" ]; then
  mkdir task_manager
  echo "Created task_manager directory."
else
  echo "task_manager directory already exists."
fi

for file in validation.py task_utils.py; do
  if [ -f "$file" ]; then
    mv "$file" task_manager/
    echo "Moved $file into task_manager/."
  fi
done

echo "Setup complete. If the files already exist inside task_manager/, no action was needed."
