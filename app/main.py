from datetime import date, timedelta
from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI(title="Data Engineering Lab", version="0.1.0")


def demo_records():
    today = date.today()
    return [
        {
            "id": i + 1,
            "date": (today + timedelta(days=i % 2)).isoformat(),
            "region": region,
            "event": event,
            "venue": f"Local de demonstração {i + 1}",
            "status": "Demonstração",
            "source": "synthetic",
        }
        for i, (region, event) in enumerate([
            ("Região Norte", "Evento Alfa"),
            ("Região Sul", "Evento Beta"),
            ("Região Central", "Evento Gama"),
        ])
    ]


@app.get("/health")
def health():
    return {"status": "ok", "data_mode": "synthetic"}


@app.get("/api/events")
def events():
    rows = demo_records()
    return {"items": rows, "count": len(rows), "data_mode": "synthetic"}


@app.get("/", response_class=HTMLResponse)
def dashboard():
    return """<!doctype html>
<html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Data Engineering Lab</title>
<style>
:root{font-family:Arial,sans-serif;color:#172033;background:#f4f6fa}
body{margin:0;padding:24px}main{max-width:960px;margin:auto}
header,.panel{background:white;border:1px solid #e3e8f0;border-radius:14px;padding:20px;margin-bottom:16px}
h1{margin:0 0 8px}.muted{color:#64748b}.tag{display:inline-block;background:#e8f5ee;color:#176b3a;padding:5px 9px;border-radius:20px;font-size:12px}
table{width:100%;border-collapse:collapse}th,td{text-align:left;padding:12px;border-bottom:1px solid #e8edf3}
@media(max-width:600px){body{padding:12px}.panel{overflow-x:auto}th,td{padding:9px;font-size:13px}}
</style></head><body><main>
<header><span class="tag">AMBIENTE DE DEMONSTRAÇÃO</span>
<h1>Data Engineering Lab</h1><p class="muted">Painel de consulta de dados sintéticos.</p></header>
<section class="panel"><h2>Eventos</h2><p id="state" class="muted">Carregando...</p>
<table><thead><tr><th>Data</th><th>Região</th><th>Evento</th><th>Local</th><th>Status</th></tr></thead>
<tbody id="rows"></tbody></table></section></main>
<script>
fetch('/api/events').then(r=>r.json()).then(data=>{
 document.getElementById('state').textContent=data.count+' registros • origem: dados sintéticos';
 document.getElementById('rows').innerHTML=data.items.map(x=>'<tr><td>'+x.date+'</td><td>'+x.region+'</td><td>'+x.event+'</td><td>'+x.venue+'</td><td>'+x.status+'</td></tr>').join('');
}).catch(()=>document.getElementById('state').textContent='Não foi possível carregar os dados.');
</script></body></html>"""
