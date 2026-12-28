import sqlite3, json, sys
con=sqlite3.connect("/tmp/rehearse/data/csc_training.db")
tabs=["exam_sessions","session_questions","user_answers","study_progress","question_stats","settings","question_categories","subjects","questions"]
out={}
for t in tabs:
    try: out[t]=[tuple(r) for r in con.execute(f"select * from {t} order by 1")]
    except Exception as e: out[t]=str(e)
json.dump(out,open(sys.argv[1],"w"),default=str)
print({k:(len(v) if isinstance(v,list) else v) for k,v in out.items()})
