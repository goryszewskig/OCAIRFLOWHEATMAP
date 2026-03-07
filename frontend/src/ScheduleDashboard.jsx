import React, { useEffect, useMemo, useState } from "react";
import ReactECharts from "echarts-for-react";

const weekdayLabels = ["Mon","Tue","Wed","Thu","Fri","Sat","Sun"];

/* ---------- CARD ---------- */

function Card({title,subtitle,children,rightSlot}){

  return(
    <div
      style={{
        background:"#111b33",
        border:"1px solid #1e3357",
        borderRadius:12,
        padding:20
      }}
    >

      {(title || rightSlot) && (
        <div
          style={{
            display:"flex",
            justifyContent:"space-between",
            marginBottom:16,
            alignItems:"center"
          }}
        >

          <div>

            <div
              style={{
                fontSize:15,
                fontWeight:600,
                color:"#e5e7eb"
              }}
            >
              {title}
            </div>

            {subtitle && (
              <div
                style={{
                  marginTop:4,
                  fontSize:13,
                  color:"#94a3b8"
                }}
              >
                {subtitle}
              </div>
            )}

          </div>

          {rightSlot}

        </div>
      )}

      {children}

    </div>
  )

}

/* ---------- METRIC ---------- */

function MetricCard({label,value}){

  return(
    <div
      style={{
        border:"1px solid #1e3357",
        borderRadius:10,
        padding:16,
        background:"#0f1a31"
      }}
    >

      <div
        style={{
          fontSize:11,
          fontWeight:700,
          letterSpacing:"0.06em",
          textTransform:"uppercase",
          color:"#94a3b8",
          marginBottom:6
        }}
      >
        {label}
      </div>

      <div
        style={{
          fontSize:26,
          fontWeight:700,
          color:"#e5e7eb"
        }}
      >
        {value}
      </div>

    </div>
  )

}

/* ---------- DAY BUTTON ---------- */

function DayButton({value,selected,onClick}){

  return(
    <button
      onClick={()=>onClick(value)}
      style={{
        border:selected ? "1px solid #2563eb":"1px solid #1e3357",
        background:selected ? "#2563eb":"#0f1a31",
        color:selected ? "#ffffff":"#e5e7eb",
        borderRadius:8,
        padding:"6px 12px",
        fontSize:13,
        fontWeight:600,
        cursor:"pointer"
      }}
    >
      {value}d
    </button>
  )

}

/* ---------- DASHBOARD ---------- */

export default function ScheduleDashboard(){

  const [data,setData] = useState(null)
  const [days,setDays] = useState(14)

  useEffect(()=>{

    fetch(`/smart-scheduling/heatmap?days=${days}`)
      .then(res=>res.json())
      .then(setData)

  },[days])

  const peak = data?.top_times?.[0]

  /* ---------- Hourly Load ---------- */

  const hourlyLoad = useMemo(()=>{

    if(!data?.heatmap) return Array.from({length:24},()=>0)

    return [...Array(24).keys()].map(hour=>{

      const rows = data.heatmap.filter(x=>x.hour===hour)

      return rows.reduce((a,b)=>a+b.count,0)

    })

  },[data])

  const maxLoad = Math.max(...hourlyLoad,1)

  const recommended = (data?.recommended_windows || []).map(x=>x.hour)

  /* ---------- Heatmap ---------- */

  const heatmapData = (data?.heatmap || []).map(d=>[
    d.hour,
    d.weekday,
    d.count
  ])

  const heatmapOption = {

    backgroundColor:"transparent",

    tooltip:{position:"top"},

    grid:{
      left:50,
      right:20,
      top:10,
      bottom:60
    },

    xAxis:{
      type:"category",
      data:[...Array(24).keys()],
      axisLabel:{color:"#94a3b8"},
      axisLine:{lineStyle:{color:"#1e3357"}}
    },

    yAxis:{
      type:"category",
      data:weekdayLabels,
      axisLabel:{color:"#94a3b8"},
      axisLine:{lineStyle:{color:"#1e3357"}}
    },

    visualMap:{
      min:0,
      max:Math.max(...(data?.heatmap||[]).map(x=>x.count),1),
      calculable:true,
      orient:"horizontal",
      left:"center",
      bottom:0,
      textStyle:{color:"#94a3b8"},
      inRange:{
        color:["#10233f","#153b73","#1d5fd3","#4f8df7","#8ab6ff"]
      }
    },

    series:[{
      type:"heatmap",
      data:heatmapData,
      label:{
        show:true,
        formatter:p=>p.value[2],
        color:"#e5e7eb"
      }
    }]

  }

  /* ---------- Load Curve ---------- */

  const loadCurveOption = {

    backgroundColor:"transparent",

    xAxis:{
      type:"category",
      data:[...Array(24).keys()],
      axisLabel:{color:"#94a3b8"},
      axisLine:{lineStyle:{color:"#1e3357"}}
    },

    yAxis:{
      type:"value",
      axisLabel:{color:"#94a3b8"},
      splitLine:{lineStyle:{color:"#1e3357"}}
    },

    series:[{
      type:"line",
      smooth:true,
      data:hourlyLoad,
      lineStyle:{
        width:3,
        color:"#3b82f6"
      },
      areaStyle:{
        color:"rgba(59,130,246,0.15)"
      }
    }]

  }

  /* ---------- Histogram ---------- */

  const histogramOption = {

    backgroundColor:"transparent",

    xAxis:{
      type:"category",
      data:[...Array(24).keys()],
      axisLabel:{color:"#94a3b8"},
      axisLine:{lineStyle:{color:"#1e3357"}}
    },

    yAxis:{
      type:"value",
      axisLabel:{color:"#94a3b8"},
      splitLine:{lineStyle:{color:"#1e3357"}}
    },

    series:[{
      type:"bar",
      data:hourlyLoad,
      itemStyle:{
        color:"#2563eb"
      }
    }]

  }

  if(!data) return <div style={{padding:40,color:"#94a3b8"}}>Loading...</div>

  return(

    <div style={{display:"grid",gap:24}}>

      {peak?.count > 200 && (
        <div
          style={{
            background:"#3a2413",
            border:"1px solid #7c4a1f",
            borderRadius:10,
            padding:"12px 16px",
            fontSize:14,
            fontWeight:600,
            color:"#fdba74"
          }}
        >
          High scheduler congestion detected at {peak.time} ({peak.count} scheduled runs)
        </div>
      )}

      <Card
        title="Overview"
        subtitle={`Projected over the next ${days} days`}
        rightSlot={
          <div style={{display:"flex",gap:8}}>
            {[7,14,30].map(d=>(
              <DayButton
                key={d}
                value={d}
                selected={days===d}
                onClick={setDays}
              />
            ))}
          </div>
        }
      >

        <div
          style={{
            display:"grid",
            gridTemplateColumns:"repeat(4,1fr)",
            gap:16
          }}
        >

          <MetricCard label="Total DAGs" value={data.total_dags}/>
          <MetricCard label="Projected Runs" value={data.projected_runs}/>
          <MetricCard label="Peak Schedule" value={peak?.time}/>
          <MetricCard label="Peak Load" value={peak?.count}/>

        </div>

      </Card>

      <Card
        title="Schedule Heatmap"
        subtitle="Weekday × hour distribution of projected DAG starts"
      >
        <ReactECharts option={heatmapOption} style={{height:420}}/>
      </Card>

      <Card
        title="Scheduler Load Curve"
        subtitle="Hourly trend across the selected planning window"
      >
        <ReactECharts option={loadCurveOption} style={{height:320}}/>
      </Card>

      <Card title="Hourly Distribution">
        <ReactECharts option={histogramOption} style={{height:320}}/>
      </Card>

      <Card
        title="Daily Scheduler Load"
        subtitle="Free hours are highlighted in green. Recommended windows are marked with a star."
      >

        <div style={{display:"grid",gap:10}}>

          {[...Array(24).keys()].map(hour=>{

            const load = hourlyLoad[hour]

            const isFree = load===0

            const intensity = Math.max(load/maxLoad,0.08)

            return(

              <div
                key={hour}
                style={{
                  display:"grid",
                  gridTemplateColumns:"48px 1fr 70px 24px",
                  alignItems:"center",
                  gap:12
                }}
              >

                <div style={{fontSize:13,color:"#94a3b8"}}>
                  {hour}:00
                </div>

                <div
                  style={{
                    height:12,
                    borderRadius:999,
                    background:isFree
                      ? "#22c55e"
                      : `rgba(79,141,247,${intensity})`
                  }}
                />

                <div
                  style={{
                    fontSize:12,
                    color:isFree ? "#e5e7eb":"#94a3b8",
                    textAlign:"right",
                    fontWeight:600
                  }}
                >
                  {isFree ? "FREE":load}
                </div>

                <div
                  style={{
                    color:recommended.includes(hour) ? "#f59e0b":"transparent",
                    fontSize:16,
                    textAlign:"center"
                  }}
                >
                  ★
                </div>

              </div>

            )

          })}

        </div>

      </Card>

    </div>

  )

}