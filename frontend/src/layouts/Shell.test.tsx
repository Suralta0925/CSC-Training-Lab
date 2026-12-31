import { render, screen } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { MemoryRouter } from 'react-router-dom';
import { describe, expect, it } from 'vitest';
import { Shell } from './Shell';

const at = (path: string) =>
  render(
    <MemoryRouter initialEntries={[path]}>
      <Shell>
        <h1>Page</h1>
      </Shell>
    </MemoryRouter>,
  );

describe('Shell', () => {
  it('offers five destinations and a skip link', () => {
    at('/');
    const nav = screen.getByRole('navigation', { name: 'Main' });
    const names = Array.from(nav.querySelectorAll('.links a')).map((a) => a.textContent);
    expect(names).toEqual(['Home', 'Learn', 'Practice', 'Progress', 'Settings']);
    expect(screen.getByRole('link', { name: 'Skip to content' })).toHaveAttribute('href', '#main');
  });

  it.each([
    ['/subjects/V', 'Learn'],
    ['/notebook', 'Practice'],
    ['/session/3', 'Practice'],
    ['/history', 'Progress'],
  ])('marks the section for %s as %s', (path, label) => {
    at(path);
    const on = document.querySelectorAll('.links a.on');
    expect(on).toHaveLength(1);
    expect(on[0].textContent).toBe(label);
  });

  it('hides the bottom bar chrome during a session and opens search with the slash key', async () => {
    at('/session/3');
    expect(document.querySelector('.shell')).toHaveClass('focus');
    await userEvent.keyboard('/');
    expect(await screen.findByRole('searchbox')).toBeInTheDocument();
  });
});
