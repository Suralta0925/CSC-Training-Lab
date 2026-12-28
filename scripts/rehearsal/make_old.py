import sys, os
os.environ["CSC_DATA_DIR"]="/tmp/rehearse/data"
sys.path.insert(0, "/tmp/old2004/backend")
from fastapi.testclient import TestClient
from app.main import create_app
with TestClient(create_app()) as c:
    for seed, leaf in ((1,"B1/Percentages/Simple interest"),(2,"A1/Synonyms"),(3,"C2/Truth tables")):
        s=c.post("/api/sessions",json={"mode":"topic","leaf_keys":[leaf],"count":6,"seed":seed}).json()
        for i in range(6):
            r=c.put(f"/api/sessions/{s['id']}/answers/{i}",json={"chosen":i%4}); assert r.status_code==200,r.text
        c.post(f"/api/sessions/{s['id']}/submit")
    print("old data created", c.get("/api/progress").json()["attempts"] if "attempts" in c.get("/api/progress").json() else "ok")
