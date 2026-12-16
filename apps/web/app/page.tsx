"use client";
import { useEffect, useState } from "react";

type Metrics = { samples:number; cells:number; avgUtilizationPct:number; avgLatencyMs:number; avgThroughputMbps:number };
type EventRow = { eventId:string; cellId:string; scenarioId:string; timestamp:string; throughputMbps:number; latencyMs:number; packetLossPct:number; utilizationPct:number; activeUes:number };
const API = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8080";

export default function Home() {
  const [metrics,setMetrics] = useState<Metrics | null>(null);
  const [events,setEvents] = useState<EventRow[]>([]);
  const [error,setError] = useState("");
  async function refresh() {
    try {
      const [m,e] = await Promise.all([fetch(`${API}/api/v1/metrics`,{cache:"no-store"}),fetch(`${API}/api/v1/telemetry`,{cache:"no-store"})]);
      if (!m.ok || !e.ok) throw new Error("Control-plane API is not ready");
      setMetrics(await m.json()); setEvents(await e.json()); setError("");
    } catch { setError("Waiting for telemetry. Start the simulator or wait for its Kafka batch."); }
  }
  useEffect(() => { refresh(); const timer=setInterval(refresh,5000); return () => clearInterval(timer); }, []);
  const cards = [
    ["Telemetry samples",metrics?.samples ?? "—"],
    ["Active cells",metrics?.cells ?? "—"],
    ["Avg utilization",metrics ? `${metrics.avgUtilizationPct}%` : "—"],
    ["Avg latency",metrics ? `${metrics.avgLatencyMs} ms` : "—"],
    ["Avg throughput",metrics ? `${metrics.avgThroughputMbps} Mbps` : "—"]
  ];
  return <main className="shell">
    <header><div className="brand">◈ ORION <span>6G</span></div><div className="status"><i/> LOCAL RESEARCH TESTBED</div></header>
    <section className="hero"><p className="eyebrow">AI-NATIVE RAN INTELLIGENCE</p><h1>Network intelligence,<br/><em>with accountability.</em></h1><p className="sub">A simulated multi-cell telemetry and orchestration research console.</p></section>
    {error && <p className="notice">{error}</p>}
    <section className="metrics">{cards.map(([label,value])=><article className="metric" key={label}><p>{label}</p><strong>{value}</strong></article>)}</section>
    <section className="panel"><div className="panelhead"><div><p className="eyebrow">OBSERVABILITY</p><h2>Recent cell telemetry</h2></div><button onClick={refresh}>Refresh ↻</button></div>
      <div className="tablewrap"><table><thead><tr><th>Cell</th><th>Scenario</th><th>Throughput</th><th>Latency</th><th>Loss</th><th>Utilization</th><th>UEs</th></tr></thead>
      <tbody>{events.slice(0,30).map(e=><tr key={e.eventId}><td>{e.cellId}</td><td>{e.scenarioId}</td><td>{e.throughputMbps.toFixed(1)} Mbps</td><td>{e.latencyMs.toFixed(1)} ms</td><td>{e.packetLossPct.toFixed(2)}%</td><td><div className="bar"><i style={{width:`${Math.min(100,e.utilizationPct)}%`}}/></div>{e.utilizationPct.toFixed(1)}%</td><td>{e.activeUes}</td></tr>)}</tbody></table>
      {!events.length && <div className="empty">No telemetry has arrived yet.</div>}</div>
    </section>
    <footer><span>ORION 6G · SOFTWARE SIMULATION ONLY</span><span>Metrics refresh every 5 seconds</span></footer>
  </main>;
}
