sudo venv/bin/python -m cProfile -o program.prof video-edger.py -c

snakeviz program.prof