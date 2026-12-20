from flask import Flask, jsonify, render_template_string
from risk_engine import classify_risk
import json, os
app=Flask(__name__)
ROOT=os.path.dirname(os.path.dirname(__file__))
SCENARIOS=json.load(open(os.path.join(ROOT,"data","scenarios.json"),encoding="utf-8"))
idx=0
PAGE="""<!doctype html><html><head><meta name='viewport' content='width=device-width,initial-scale=1'>
<title>CrossSafe AI</title><style>
*{box-sizing:border-box}body{margin:0;background:#081321;color:#edf4ff;font-family:Arial,sans-serif}
header{padding:24px 5%;background:#101f33;border-bottom:1px solid #263b55}
h1{margin:0;color:#72e0c0;letter-spacing:.5px}small{color:#a9bbd1}
main{max-width:1050px;margin:28px auto;padding:0 18px}.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:16px}
.card{background:#13243a;border:1px solid #29425f;border-radius:16px;padding:20px}
.big{font-size:42px;font-weight:bold;margin:10px 0}.DANGER{color:#ff7070}.CAUTION{color:#ffd36b}.CLEAR{color:#72e0c0}.UNKNOWN{color:#c4b5fd}
button{background:#72e0c0;color:#071321;border:0;border-radius:10px;padding:13px 18px;font-weight:bold;cursor:pointer;margin-top:14px}
.road{height:170px;background:#263447;border-radius:12px;position:relative;overflow:hidden;margin-top:15px}
.lane{position:absolute;left:50%;height:100%;border-left:4px dashed #d9e2ed}
.car{position:absolute;right:18%;top:45%;font-size:30px}.person{position:absolute;left:22%;top:42%;font-size:30px}
footer{color:#9fb1c7;font-size:12px;margin:24px 0}
</style></head><body><header><h1>CrossSafe AI</h1><small>Blind-spot-aware safe crossing prediction · Prototype dashboard</small></header>
<main><div class='grid'><section class='card'><small>LIVE CROSSING STATUS</small><div id='state' class='big {{state}}'>{{state}}</div><div id='msg'>{{message}}</div></section>
<section class='card'><small>ESTIMATED TIME TO ARRIVAL</small><div class='big' id='tta'>{{tta}}</div><small>Illustrative sensor input · seconds</small></section>
<section class='card'><small>APPROACHING VEHICLE</small><div class='big'>{{speed}} m/s</div><small>Estimated range: {{distance}} m</small></section></div>
<section class='card' style='margin-top:16px'><b>Crossing zone visualisation</b><div class='road'><div class='lane'></div><div class='person'>🚶</div><div class='car'>🚗</div></div>
<button onclick='next()'>Next scenario</button> <small id='scenario'>Scenario {{number}} of {{total}}</small></section>
<footer>Decision support prototype only. Never use this simulation to decide whether to cross a real road. Sensor calibration and controlled validation are required.</footer></main>
<script>async function next(){let r=await fetch('/next');let d=await r.json();document.getElementById('state').textContent=d.state;document.getElementById('state').className='big '+d.state;document.getElementById('msg').textContent=d.message;document.getElementById('tta').textContent=d.tta_s===null?'—':d.tta_s+' s';document.getElementById('scenario').textContent='Scenario '+d.number+' of '+d.total;}</script></body></html>"""
def current():
    s=SCENARIOS[idx]
    r=classify_risk(s.get("distance_m"),s.get("speed_mps"),s.get("stale",False))
    return s,r
@app.route("/")
def home():
    s,r=current()
    return render_template_string(PAGE,state=r["state"],message=r["message"],tta=(str(r["tta_s"])+" s" if r["tta_s"] is not None else "—"),speed=s.get("speed_mps","—"),distance=s.get("distance_m","—"),number=idx+1,total=len(SCENARIOS))
@app.route("/next")
def next_scenario():
    global idx
    idx=(idx+1)%len(SCENARIOS); s,r=current()
    return jsonify({**r,"number":idx+1,"total":len(SCENARIOS)})
if __name__=="__main__": app.run(debug=False)
