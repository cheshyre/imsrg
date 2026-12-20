#!/bin/bash
# Rebuild data/level1.csv, data/tables.md, data/same_space.md from all Q4 run sets. Usage: tools/collect.sh
set -e
cd "$(dirname "$0")/.."
R=/pscratch/sd/h/heinzm/nat-study/runs/Q4
python3 tools/extract.py $(ls -d $R/*/) > data/level1.csv.new
mv data/level1.csv.new data/level1.csv
python3 tools/tables.py data/level1.csv > data/tables.md
python3 tools/same_space.py > data/same_space.md
python3 tools/hwhard.py > data/hwhard.md
python3 tools/trunc_split.py > data/trunc_split.md
python3 tools/cycle14.py > data/cycle14.md
python3 tools/kept_orbitals.py > data/kept_orbitals.md
python3 tools/clean_holes.py > data/clean_holes.md
