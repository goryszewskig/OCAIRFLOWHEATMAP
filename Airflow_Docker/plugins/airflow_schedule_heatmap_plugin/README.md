# Airflow Schedule Heatmap Plugin

Airflow 3.1 plugin for DAG schedule distribution analysis with a mounted React UI.

## What it provides

- API: `/smart-scheduling/heatmap?days=14`
- UI: `/smart-scheduling/ui/`
- Airflow navigation entry: **Browse → Schedule Insights**

## Install

Copy this folder into:

`/opt/airflow/plugins/airflow_schedule_heatmap_plugin/`

Restart Airflow after copying the plugin.

## Frontend build

Copy your built React `dist/` contents into:

`airflow_schedule_heatmap_plugin/dist/`

The final structure should look like:

```text
airflow_schedule_heatmap_plugin/
  __init__.py
  airflow_plugin.py
  api.py
  schedule_service.py
  dist/
    index.html
    assets/
      ...
```

## Important for Vite

Set the Vite base path so built assets load under the plugin route:

```js
export default defineConfig({
  base: "/smart-scheduling/ui/",
})
```

## URLs

- UI: `/smart-scheduling/ui/`
- API: `/smart-scheduling/heatmap?days=14`
