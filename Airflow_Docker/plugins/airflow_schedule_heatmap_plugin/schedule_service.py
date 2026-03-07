"""Service module for computing Airflow schedule distribution analysis."""

from collections import Counter
from datetime import timedelta

import pendulum
from airflow.models import DagBag
from airflow.timetables.base import TimeRestriction


MAX_RUNS_PER_DAG = 500


def compute_schedule_distribution(lookahead_days: int = 14) -> dict:
    """
    Compute the distribution of scheduled DAG runs over a lookahead period.

    Analyzes all active DAGs in the Airflow environment and generates
    heatmaps, top run times, and recommended scheduling windows.

    Args:
        lookahead_days: Number of days to look ahead for scheduling
            analysis. Defaults to 14.

    Returns:
        A dictionary containing:
            - window_days: The lookahead period used
            - total_dags: Total number of active DAGs analyzed
            - projected_runs: Total projected runs in the period
            - heatmap: List of dicts with weekday, hour, and run counts
            - top_times: Top 20 most frequently scheduled times
            - recommended_windows: Suggested hours with low load
    """
    dagbag = DagBag(include_examples=False)

    now = pendulum.now("UTC")
    end = now.add(days=lookahead_days)

    weekday_hour_counter = Counter()
    exact_time_counter = Counter()

    total_dags = 0
    projected_runs = 0

    # Iterate through all DAGs and collect scheduling information
    for dag in dagbag.dags.values():

        if not dag.schedule:
            continue

        if getattr(dag, "is_paused", False):
            continue

        timetable = dag.timetable
        start_date = dag.start_date

        if start_date is None:
            continue

        start_date = pendulum.instance(start_date)
        earliest = max(start_date, now)

        restriction = TimeRestriction(
            earliest=earliest,
            latest=end,
            catchup=False,
        )

        last_data_interval = None
        runs_for_dag = 0

        # Collect all scheduled runs for this DAG within the limit
        while runs_for_dag < MAX_RUNS_PER_DAG:

            try:
                info = timetable.next_dagrun_info(
                    last_automated_data_interval=last_data_interval,
                    restriction=restriction,
                )
            except Exception:
                break

            if info is None:
                break

            run_after = pendulum.instance(info.run_after)

            if run_after > end:
                break

            weekday = run_after.weekday()
            hour = run_after.hour
            minute = run_after.minute

            weekday_hour_counter[(weekday, hour)] += 1
            exact_time_counter[f"{hour:02d}:{minute:02d}"] += 1

            projected_runs += 1
            runs_for_dag += 1

            last_data_interval = info.data_interval

            restriction = TimeRestriction(
                earliest=run_after + timedelta(seconds=1),
                latest=end,
                catchup=False,
            )

        total_dags += 1

    # Build heatmap from weekday-hour counters
    heatmap = [
        {
            "weekday": weekday,
            "hour": hour,
            "count": count,
        }
        for (weekday, hour), count in sorted(weekday_hour_counter.items())
    ]

    # Get top 20 most common exact times
    top_times = [
        {"time": t, "count": c}
        for t, c in exact_time_counter.most_common(20)
    ]

    # Calculate hourly load distribution
    hourly_load = {}

    for h in range(24):
        hourly_load[h] = sum(
            x["count"] for x in heatmap if x["hour"] == h
        )

    # Identify hours with zero scheduled runs
    free_hours = [
        {"hour": h, "count": c}
        for h, c in hourly_load.items()
        if c == 0
    ]

    # Sort hours by load and get the 5 least busy
    least_busy = sorted(
        hourly_load.items(),
        key=lambda x: x[1]
    )

    least_busy_hours = [
        {"hour": h, "count": c}
        for h, c in least_busy
        if c > 0
    ][:5]

    recommended_windows = free_hours + least_busy_hours

    return {
        "window_days": lookahead_days,
        "total_dags": total_dags,
        "projected_runs": projected_runs,
        "heatmap": heatmap,
        "top_times": top_times,
        "recommended_windows": recommended_windows,
    }
