import { useEffect, useState } from 'react';
import { Route, Routes } from 'react-router-dom';
import { Shell } from './layouts/Shell';
import { CategoryPage } from './pages/subjects/CategoryPage';
import { Progress } from './pages/progress/Progress';
import { Dashboard } from './pages/dashboard/Dashboard';
import { SessionPage } from './pages/examination/SessionPage';
import { History } from './pages/history/History';
import { Notebook } from './pages/notebook/Notebook';
import { Practice } from './pages/practice/Practice';
import { Settings } from './pages/settings/Settings';
import { SubjectPage, Subjects } from './pages/subjects/Subjects';

const read = () => {
  try {
    return localStorage.getItem('theme') || 'system';
  } catch {
    return 'system';
  }
};

export function App() {
  const [theme, setThemeState] = useState(read);
  useEffect(() => {
    const el = document.documentElement;
    if (theme === 'system') el.removeAttribute('data-theme');
    else el.setAttribute('data-theme', theme);
    try {
      localStorage.setItem('theme', theme);
    } catch {
      /* storage unavailable */
    }
  }, [theme]);
  return (
    <Shell>
      <Routes>
        <Route path="/" element={<Dashboard />} />
        <Route path="/subjects" element={<Subjects />} />
        <Route path="/subjects/:code" element={<SubjectPage />} />
        <Route path="/category" element={<CategoryPage />} />
        <Route path="/progress" element={<Progress />} />
        <Route path="/practice" element={<Practice />} />
        <Route path="/session/:id" element={<SessionPage />} />
        <Route path="/notebook" element={<Notebook />} />
        <Route path="/history" element={<History />} />
        <Route path="/settings" element={<Settings theme={theme} setTheme={setThemeState} />} />
        <Route path="*" element={<p>Page not found.</p>} />
      </Routes>
    </Shell>
  );
}
