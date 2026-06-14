# Technical Documentation: Heatmap Generation & Airflow Data Flow

## Overview

This document describes how the Airflow Schedule Insights plugin retrieves scheduling data from Airflow and renders it as a heatmap visualization.

---

## Part 1: Data Retrieval from Airflow

### Entry Point: `api.py:12-22`

```python
@router.get("/heatmap")
def heatmap(days: int = 14):
    return compute_schedule_distribution(lookahead_days=days)
```

The `/smart-scheduling/heatmap` endpoint accepts a `days` query parameter (default: 14) and calls the schedule service.

---

### Core Logic: `schedule_service.py:14-160`

#### Step 1: Load All DAGs

```python
dagbag = DagBag(include_examples=False)  # line 34
```

`DagBag` is Airflow's built-in mechanism for loading DAG definitions from the `dags_folder`. It parses all `*.py` files and creates DAG objects with schedule timetables.

#### Step 2: Set Time Window

```python
now = pendulum.now("UTC")
end = now.add(days=lookahead_days)
```

Uses `pendulum` for timezone-aware datetime handling. `end` marks the future boundary for run projection.

#### Step 3: Iterate DAGs and Project Runs

```python
for dag in dagbag.dags.values():  # line 46
    if not dag.schedule:  # Skip DAGs without schedules (triggered-only)
        continue

    timetable = dag.timetable  # line 51 - schedule logic
    start_date = dag.start_date
```

For each DAG, the system:
1. Checks if it has a schedule (DAGs with `schedule=None` are skipped)
2. Gets the DAG's `Timetable` object (the schedule logic from Airflow 3.x)

#### Step 4: Project Future Runs via Timetable

```python
restriction = TimeRestriction(
    earliest=earliest,
    latest=end,
    catchup=False,
)  # lines 60-64

while runs_for_dag < MAX_RUNS_PER_DAG:  # MAX_RUNS_PER_DAG = 500 (line 11)
    info = timetable.next_dagrun_info(
        last_automated_data_interval=last_data_interval,
        restriction=restriction,
    )  # lines 72-76
```

**Key Airflow 3.x API**: `Timetable.next_dagrun_info()` is the official way to iterate scheduled runs. It accepts:
- `last_automated_data_interval`: The previous run's data interval (None for first run)
- `restriction`: Time bounds (`TimeRestriction` with earliest/latest)

It returns a `DagrunInfo` object containing `run_after` (when the DAG will trigger) and `data_interval`.

#### Step 5: Extract Weekday and Hour

```python
run_after = pendulum.instance(info.run_after)  # line 83

weekday = run_after.weekday()  # line 88 - 0=Monday, 6=Sunday
hour = run_after.hour          # line 89 - 0-23
minute = run_after.minute     # line 90

weekday_hour_counter[(weekday, hour)] += 1    # line 92
exact_time_counter[f"{hour:02d}:{minute:02d}"] += 1  # line 93
```

Each projected run is bucketed by `(weekday, hour)` and exact time `HH:MM`.

#### Step 6: Advance to Next Run

```python
last_data_interval = info.data_interval  # line 98

restriction = TimeRestriction(
    earliest=run_after + timedelta(seconds=1),
    latest=end,
    catchup=False,
)  # lines 100-104
```

The restriction is updated to start from the current run + 1 second, preventing the same run from being counted twice.

---

### Return Structure

```python
{
    "window_days": lookahead_days,
    "total_dags": total_dags,
    "projected_runs": projected_runs,
    "heatmap": [{"weekday": 0, "hour": 0, "count": 5}, ...],
    "top_times": [{"time": "07:00", "count": 45}, ...],
    "recommended_windows": [{"hour": 3, "count": 0}, ...]
}
```

---

## Part 2: Heatmap Rendering

### Frontend Entry: `ScheduleDashboard.jsx:136-443`

#### Data Fetching

```javascript
useEffect(() => {
    fetch(`/smart-scheduling/heatmap?days=${days}`)
        .then(res => res.json())
        .then(setData)
}, [days])  # lines 141-147
```

The React component fetches from the plugin's API endpoint when `days` changes.

---

### Data Transformation for ECharts

```javascript
const heatmapData = (data?.heatmap || []).map(d => [
    d.hour,      // x-axis: 0-23
    d.weekday,   // y-axis: 0-6 (Mon-Sun)
    d.count      // value: number of scheduled runs
])  // lines 173-177
```

The backend format `{weekday, hour, count}` is transformed to ECharts' expected format `[[hour, weekday, count], ...]`.

---

### ECharts Configuration: `ScheduleDashboard.jsx:179-229`

```javascript
const heatmapOption = {
    grid: { left: 50, right: 20, top: 10, bottom: 60 },

    xAxis: {
        type: "category",
        data: [...Array(24).keys()],  // 0-23 hours
        axisLabel: { color: "#94a3b8" }
    },

    yAxis: {
        type: "category",
        data: ["Mon","Tue","Wed","Thu","Fri","Sat","Sun"],
        axisLabel: { color: "#94a3b8" }
    },

    visualMap: {
        min: 0,
        max: maxCount,
        calculable: true,
        orient: "horizontal",
        left: "center",
        bottom: 0,
        inRange: {
            color: ["#10233f", "#153b73", "#1d5fd3", "#4f8df7", "#8ab6ff"]
        }
    },

    series: [{
        type: "heatmap",
        data: heatmapData,
        label: { show: true, formatter: p => p.value[2], color: "#e5e7eb" }
    }]
}
```

**Key ECharts settings:**
- `xAxis.type: "category"` with 24 hours (0-23)
- `yAxis.type: "category"` with 7 weekday labels
- `series[0].type: "heatmap"` - renders heatmap grid
- `visualMap.inRange.color` - blue gradient from dark (`#10233f`) to light (`#8ab6ff`)
- `label.formatter: p => p.value[2]` - displays count value in each cell

---

### Rendering Component

```javascript
<ReactECharts option={heatmapOption} style={{height: 420}} />  # line 354
```

`echarts-for-react` wraps ECharts and accepts the option object directly.

---

## Data Flow Summary

```
Airflow DAGs (Python objects)
       │
       ▼ (DagBag loads definitions)
DAG objects with .timetable and .schedule
       │
       ▼ (for each DAG, iterate via timetable.next_dagrun_info())
Projected run_after timestamps
       │
       ▼ (extract weekday + hour, count via Counter)
weekday_hour_counter {(weekday, hour): count}
       │
       ▼ (aggregate into heatmap array)
JSON: /smart-scheduling/heatmap?days=14
       │
       ▼ (fetch() in React useEffect)
data.heatmap: [{weekday, hour, count}, ...]
       │
       ▼ (map to [[hour, weekday, count], ...])
ECharts option object
       │
       ▼ (<ReactECharts> renders)
Heatmap grid: 24 columns (hours) × 7 rows (weekdays)
```

---

## Key Files Reference

| File | Lines | Description |
|------|-------|-------------|
| `api.py` | 12-22 | `/heatmap` endpoint |
| `schedule_service.py` | 34 | `DagBag()` loads all DAGs |
| `schedule_service.py` | 51 | `dag.timetable` gets schedule logic |
| `schedule_service.py` | 72-76 | `timetable.next_dagrun_info()` projects runs |
| `schedule_service.py` | 88-93 | Extract weekday/hour from `run_after` |
| `schedule_service.py` | 11 | `MAX_RUNS_PER_DAG = 500` |
| `schedule_service.py` | 109-116 | Build heatmap array |
| `ScheduleDashboard.jsx` | 173-177 | Transform to ECharts format |
| `ScheduleDashboard.jsx` | 179-229 | ECharts heatmap configuration |
| `ScheduleDashboard.jsx` | 354 | `<ReactECharts>` renders heatmap |