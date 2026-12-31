import type { ReactNode } from 'react';
import { useEffect } from 'react';
import { NavLink, useLocation } from 'react-router-dom';
import { LessonProvider, useLesson } from '../components/Lesson';

type Dest = { to: string; label: string; also: string[]; icon: string };

/** Five destinations named by what the student wants to do. `also` lists other routes that belong to the same place. */
export const DESTINATIONS: Dest[] = [
  { to: '/', label: 'Home', also: [], icon: 'M3 11.5 12 4l9 7.5M5.5 10v9.5h13V10' },
  {
    to: '/subjects',
    label: 'Learn',
    also: ['/category'],
    icon: 'M4 5.5c3-1.2 6-1.2 8 .5 2-1.7 5-1.7 8-.5v13c-3-1.2-6-1.2-8 .5-2-1.7-5-1.7-8-.5z M12 6v13',
  },
  {
    to: '/practice',
    label: 'Practice',
    also: ['/session', '/notebook'],
    icon: 'M12 3l2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1-4.4-4.3 6.1-.9z',
  },
  { to: '/progress', label: 'Progress', also: ['/history'], icon: 'M4 20V10m6 10V4m6 16v-7m4 7H3' },
  { to: '/settings', label: 'Settings', also: [], icon: 'M4 7h10m4 0h2M4 17h2m4 0h10M14 4v6m-4 4v6' },
];

const inside = (d: Dest, path: string) =>
  d.to === '/' ? path === '/' : [d.to, ...d.also].some((p) => path === p || path.startsWith(p + '/'));

function SearchButton({ compact = false }: { compact?: boolean }) {
  const { open } = useLesson();
  useEffect(() => {
    const onKey = (e: KeyboardEvent) => {
      const t = e.target as HTMLElement | null;
      if (e.key !== '/' || e.ctrlKey || e.metaKey || e.altKey) return;
      if (t && (t.isContentEditable || ['INPUT', 'TEXTAREA', 'SELECT'].includes(t.tagName))) return;
      e.preventDefault();
      open();
    };
    window.addEventListener('keydown', onKey);
    return () => window.removeEventListener('keydown', onKey);
  }, [open]);
  return (
    <button type="button" className={'searchbtn' + (compact ? ' compact' : '')} onClick={() => open()}>
      <svg viewBox="0 0 24 24" aria-hidden="true" className="ico">
        <path d="M10.5 18a7.5 7.5 0 1 1 0-15 7.5 7.5 0 0 1 0 15zm5.5-2 5 5" />
      </svg>
      <span>{compact ? <span className="sr-only">Search lessons</span> : 'Search lessons'}</span>
      {!compact && <kbd aria-hidden="true">/</kbd>}
    </button>
  );
}

function Nav() {
  const { pathname } = useLocation();
  return (
    <nav aria-label="Main">
      <div className="brand" translate="no">
        CSC Training Lab
      </div>
      <SearchButton />
      <ul className="links">
        {DESTINATIONS.map((d) => (
          <li key={d.to}>
            <NavLink to={d.to} end={d.to === '/'} className={inside(d, pathname) ? 'on' : ''}>
              <svg viewBox="0 0 24 24" aria-hidden="true" className="ico">
                <path d={d.icon} />
              </svg>
              <span>{d.label}</span>
            </NavLink>
          </li>
        ))}
      </ul>
      <span className="savestate">Saved on this computer</span>
    </nav>
  );
}

export function Shell({ children }: { children: ReactNode }) {
  const { pathname } = useLocation();
  const focus = pathname.startsWith('/session/');
  return (
    <LessonProvider>
      <a className="skip" href="#main">
        Skip to content
      </a>
      <div className={'shell' + (focus ? ' focus' : '')}>
        <header className="topbar">
          <span className="brand" translate="no">
            CSC Training Lab
          </span>
          <SearchButton compact />
        </header>
        <Nav />
        <main id="main" tabIndex={-1}>
          <div>{children}</div>
        </main>
      </div>
    </LessonProvider>
  );
}
