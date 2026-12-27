import type { ReactNode } from 'react';
import { NavLink } from 'react-router-dom';
import { LessonProvider, useLesson } from '../components/Lesson';

const LINKS: [string, string][] = [
  ['/', 'Dashboard'],
  ['/subjects', 'Subjects'],
  ['/practice', 'Practice'],
  ['/notebook', 'Notebook'],
  ['/progress', 'Progress'],
  ['/history', 'Attempts'],
  ['/settings', 'Settings'],
];

function LearnLink() {
  const { open } = useLesson();
  return (
    <button type="button" className="learnlink" onClick={() => open()}>
      Learn and search
    </button>
  );
}

export function Shell({ children }: { children: ReactNode }) {
  return (
    <LessonProvider>
      <div className="shell">
        <nav aria-label="Main">
          <div className="brand">CSC Training Lab</div>
          <div className="links">
            {LINKS.map(([to, label]) => (
              <NavLink
                key={to}
                to={to}
                end={to === '/'}
                className={({ isActive }) => (isActive ? 'on' : '')}
                style={{
                  background: 'none',
                  border: 0,
                  textAlign: 'left',
                  padding: '9px 10px',
                  borderRadius: 6,
                  textDecoration: 'none',
                  color: 'inherit',
                }}
              >
                {label}
              </NavLink>
            ))}
            <LearnLink />
          </div>
          <span className="savestate">Saved on this computer</span>
        </nav>
        <main>
          <div>{children}</div>
        </main>
      </div>
    </LessonProvider>
  );
}
