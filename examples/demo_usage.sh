#!/usr/bin/env bash

set -e

cd "$(dirname "$0")/.."

echo "-----help-----"
python main.py --help

echo "-----i data/input.txt --thickness 2.5-----"
python main.py -i data/input.txt --thickness 2.5

echo "-----i data/input.txt -o data/cooked.txt -m process --thickness 2.5 --sauce BBQ --temperature 180 -v-----"
python main.py -i data/input.txt -o data/cooked.txt -m process --thickness 2.5 --sauce BBQ --temperature 180 -v

echo "-----i data/input.txt -m analyze --sauce BBQ --temperature 180-----"
python main.py -i data/input.txt -m analyze --sauce BBQ --temperature 180

echo "------i data/input.txt -m analyze --thickness 1 -v-----"
python main.py -i data/input.txt -m analyze --thickness 1 -v

echo "------i data/input.txt-----"
python main.py -i data/input.txt