# Too tired to notice

After a short night, does feeling tired tell you how much slower you are? Two public sleep studies, 105 people, and a reaction check you can take yourself.

- `web/index.html`: the whole page. Open it in a browser.
- `PROTOCOL.md`: written and committed before any relationship was looked at. `DEVIATIONS.md`: what changed. `GIT-LOG.txt`: the order.
- `src/analysis.py`: main results. `src/length.py`: how long the check should be. `out/`: all numbers.

## Run it
    pip install numpy scipy
    python src/download.py data
    cd src && python analysis.py ../data/sb ../data/cq && python length.py ../data/sb ../data/cq && python export.py ../data/sb

Data: OpenNeuro ds000201 (Stockholm Sleepy Brain Study) and ds004902 (Xiang et al. 2024), both CC0.
Built with Claude Code.
