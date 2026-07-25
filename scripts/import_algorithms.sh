#!/usr/bin/env bash
set -euo pipefail

script_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
project_dir="$(cd "${script_dir}/.." && pwd)"

if ! command -v vcs >/dev/null 2>&1; then
  echo "Install python3-vcstool or run scripts/setup_orin_humble.sh first." >&2
  exit 1
fi

mkdir -p "${project_dir}/algorithms"
vcs import --skip-existing "${project_dir}" < "${project_dir}/upstream/algorithms.repos"

echo "Algorithm sources imported. Treat them as reference first: the Waterloo"
echo "workspace targets Foxy-era APIs and must be ported package-by-package on Humble."
echo "They are kept outside ros2_ws/src so they cannot break the core build."
