"""Record the mock-IO observations from the local Sample EarthRanger.

The `mock-io` test case (and CI) replaces `get_subjectgroup_observations` with
dev/mock-io/get-subjectgroup-observations.example-return.parquet. The platform's
own example return has no `extra__observation_details` or `extra__subjectsource__*`
columns, which this workflow reads the voltage from, so this records a real-shaped
response instead: the workflow's own call, made against the Sample EarthRanger.

What's recorded: the Sample EarthRanger's "Rhinos" group (three collared rhinos in
Laikipia, one of whose collars is failing), November 2024, with observation and
subject-source details. The Sample EarthRanger computes everything from a seed, so
re-recording gives the same file.

Start the Sample EarthRanger first (it serves http://127.0.0.1:8797, or set
SAMPLE_ER_URL), then run from the repo root:

    pixi run --manifest-path ecoscope-workflows-source-voltage-workflow/pixi.toml \
        -e default python dev/record_mock_observations.py
"""

from __future__ import annotations

import os
from datetime import datetime, timezone
from pathlib import Path

from ecoscope.platform.connections import EarthRangerConnection
from ecoscope.platform.tasks.filter import UTC_TIMEZONEINFO, TimeRange
from ecoscope.platform.tasks.io import get_subjectgroup_observations

SERVER = os.environ.get("SAMPLE_ER_URL", "http://127.0.0.1:8797")
GROUP = "Rhinos"
SINCE = datetime(2024, 11, 1, tzinfo=timezone.utc)
UNTIL = datetime(2024, 12, 1, tzinfo=timezone.utc)
OUT = Path(__file__).parent / "mock-io" / "get-subjectgroup-observations.example-return.parquet"


def main() -> None:
    # The Sample EarthRanger accepts any username and password.
    client = EarthRangerConnection(server=SERVER, username="demo", password="demo").get_client()
    observations = get_subjectgroup_observations(
        client=client,
        subject_group_name=GROUP,
        time_range=TimeRange(since=SINCE, until=UNTIL, timezone=UTC_TIMEZONEINFO),
        filter="clean",
        raise_on_empty=True,
        include_details=True,
        include_subjectsource_details=True,
        include_subject_additional=False,
    )
    # Parquet can't store a column whose every value is an empty dict (e.g.
    # extra__subjectsource__additional), and the workflow doesn't read those.
    empty_dicts = [
        col
        for col in observations.columns
        if observations[col].dtype == object
        and observations[col].map(lambda v: isinstance(v, dict) and not v).all()
    ]
    observations = observations.drop(columns=empty_dicts)
    if empty_dicts:
        print(f"Left out columns holding only empty dicts: {empty_dicts}")
    OUT.parent.mkdir(parents=True, exist_ok=True)
    observations.to_parquet(OUT)
    subjects = sorted(observations["extra__subject__name"].unique())
    print(f"Wrote {len(observations):,} observations of {len(subjects)} subjects {subjects} to {OUT}")


if __name__ == "__main__":
    main()
