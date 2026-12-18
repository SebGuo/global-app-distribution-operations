"""Reproduce the fictional channel comparison using only Python and SQLite."""
import csv
import sqlite3
from pathlib import Path
from random import Random

ROOT = Path(__file__).resolve().parent
QUERY = (ROOT / 'sql/funnel.sql').read_text()


def funnel(events):
    db = sqlite3.connect(':memory:')
    db.execute('CREATE TABLE events(id INTEGER, platform TEXT, channel TEXT, event TEXT, t INTEGER)')
    db.executemany('INSERT INTO events VALUES(?,?,?,?,?)', events)
    cursor = db.execute(QUERY)
    rows = cursor.fetchall()
    columns = [field[0] for field in cursor.description]
    db.close()
    return columns, rows


def sample():
    rng = Random(25)
    # Fictional probabilities of click and conditional first open
    rates = {'website': (.60, .75), 'community': (.72, .46),
             'creator': (.55, .66), 'partner': (.52, .60)}
    visit = 0
    for platform in ['Android', 'iOS']:
        for channel, (click, opened) in rates.items():
            for _ in range(500):
                visit += 1
                key = (visit, platform, channel)
                yield (*key, 'visit', 0)
                if rng.random() < click:
                    yield (*key, 'click', 20)
                    if rng.random() < opened:
                        yield (*key, 'first_open', 180)


def check():
    fixture = [(i, 'test', 'web', name, t) for i, sequence in enumerate([
        [('visit', 0), ('click', 2), ('click', 3), ('first_open', 86400)],
        [('visit', 0), ('first_open', 1), ('click', 2)],
        [('visit', 0), ('click', 1), ('first_open', 86401)],
        [('visit', 0), ('first_open', 5)]
    ]) for name, t in sequence]
    assert funnel(fixture)[1][0][2:5] == (4, 3, 1)
    assert funnel(fixture[:1])[1][0][6] is None


if __name__ == '__main__':
    check()
    header, data = funnel(sample())
    assert sum(row[2] for row in data) == 4000
    assert all(r[2] >= r[3] >= r[4] for r in data)
    with (ROOT / 'results/funnel.csv').open('w', newline='') as output:
        csv.writer(output).writerows([header, *data])
