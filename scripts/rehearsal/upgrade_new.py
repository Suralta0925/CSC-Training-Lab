import sys, os
os.environ["CSC_DATA_DIR"]="/tmp/rehearse/data"
sys.path.insert(0, "/home/claude/csc-training-lab/backend")
from fastapi.testclient import TestClient
from app.main import create_app
with TestClient(create_app()) as c:
    p=c.get("/api/progress").json(); print("progress ok", len(p["leaves"]), "leaves")
    print("analytics", c.get("/api/analytics").status_code, "mistakes", c.get("/api/mistakes").status_code, "export", c.get("/api/export").status_code, "exams", [e["key"] for e in c.get("/api/examinations").json()])
    s=c.post("/api/sessions",json={"mode":"topic","leaf_keys":["B1/Percentages/Simple interest"],"count":3,"seed":9}); print("new session", s.status_code)
