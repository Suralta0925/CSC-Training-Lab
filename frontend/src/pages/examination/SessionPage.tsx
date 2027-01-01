import { useEffect, useState } from 'react';
import { Link, useParams } from 'react-router-dom';
import { Feedback } from '../../components/Feedback';
import { Options } from '../../components/Options';
import { QuestionNav } from '../../components/QuestionNav';
import { Stimulus } from '../../components/Stimulus';
import { Timer } from '../../components/Timer';
import { ErrorBox, Loading } from '../../components/ui';
import { useAsync } from '../../hooks/useAsync';
import { useSession } from '../../hooks/useSession';
import { api } from '../../services/api';
import { Results } from './Results';

export function SessionPage() {
  const id = Number(useParams().id);
  const s = useSession(id);
  const cats = useAsync(() => api.errorCategories(), []);
  const [cur, setCur] = useState(0);
  const [confirm, setConfirm] = useState(false);
  const [fresh, setFresh] = useState<number | null>(null); // question just answered, so its explanation scrolls into view
  const { session, shown } = s;
  const q = session?.questions[cur];
  useEffect(() => {
    if (q) shown(q.position);
  }, [q, shown]);

  if (!session) return s.error ? <ErrorBox msg={s.error} retry={s.reload} /> : <Loading what="Loading examination" />;
  if (session.submitted_at) return <Results session={session} categories={cats.data ?? []} onReflect={s.reflect} />;
  if (!q) return <ErrorBox msg="This session has no questions." />;

  const exam = session.deadline_at !== null;
  const unanswered = session.total - session.answered;
  return (
    <div className="runner">
      <div className="qhead">
        <div>
          <h1>{session.label}</h1>
          <p className="muted small">
            Question {cur + 1} of {session.total} · {session.answered} answered
            {exam ? ' · answers are shown after you submit' : ''}
          </p>
        </div>
        <Timer remainingS={session.remaining_s} onExpire={() => void s.reload()} />
      </div>
      {s.error && <ErrorBox msg={s.error} />}
      <div className="card">
        <p className="small muted">{q.leaf.replaceAll('/', ' › ')}</p>
        <Stimulus passage={q.passage} extra={q.extra} stem={q.stem} />
        <p className="stem">{q.stem}</p>
        <Options
          q={q}
          disabled={s.busy}
          onPick={(i) => {
            setFresh(q.position);
            void s.answer(q.position, i);
          }}
        />
      </div>
      <Feedback
        key={q.position + ':' + (q.revealed ? 1 : 0)}
        q={q}
        categories={cats.data ?? []}
        autoScroll={fresh === q.position}
        onReflect={(c, t) => void s.reflect(q.position, c, t)}
      />
      <div className="qbar" role="group" aria-label="Question navigation">
        <button className="btn ghost" disabled={cur === 0} onClick={() => setCur(cur - 1)}>
          Previous
        </button>
        <button className="btn" disabled={cur === session.total - 1} onClick={() => setCur(cur + 1)}>
          Next
        </button>
        <button
          className={'btn ghost' + (q.marked ? ' on' : '')}
          aria-pressed={q.marked}
          onClick={() => void s.mark(q.position, !q.marked)}
        >
          {q.marked ? 'Marked for review' : 'Mark for review'}
        </button>
      </div>
      <div className="card">
        <QuestionNav qs={session.questions} cur={cur} go={setCur} exam={exam} />
        {!confirm ? (
          <button className="btn" onClick={() => setConfirm(true)}>
            {exam ? 'Submit examination' : 'Finish session'}
          </button>
        ) : (
          <div className="confirm">
            <p>
              {unanswered > 0 ? `${unanswered} question${unanswered > 1 ? 's are' : ' is'} unanswered. ` : ''}Submit
              now? You cannot change answers afterwards.
            </p>
            <div className="row">
              <button className="btn" disabled={s.busy} onClick={() => void s.submit()}>
                Yes, submit
              </button>
              <button className="btn ghost" onClick={() => setConfirm(false)}>
                Keep working
              </button>
            </div>
          </div>
        )}
        <p className="small">
          <Link to="/">Leave and continue later</Link>
        </p>
      </div>
    </div>
  );
}
