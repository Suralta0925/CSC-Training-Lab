import { render, screen } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { MemoryRouter } from 'react-router-dom';
import { describe, expect, it, vi } from 'vitest';
import { answered, question, session } from '../../test/fixtures';
import { Results } from './Results';

const finished = () =>
  session({ submitted_at: '2026-12-23T09:30:00', score: 1, total: 3, answered: 2 }, [
    answered(0, 1, 1),
    answered(1, 0, 2),
    question(2),
  ]);
const show = (s = finished(), onReflect = vi.fn()) =>
  render(
    <MemoryRouter>
      <Results session={s} categories={['Careless mistake']} onReflect={onReflect} />
    </MemoryRouter>,
  );

describe('Results page', () => {
  it('shows score, accuracy and unanswered count', () => {
    show();
    expect(screen.getByText('1 / 3')).toBeInTheDocument();
    expect(screen.getByText('33%')).toBeInTheDocument();
    expect(screen.getByText('Unanswered').previousElementSibling).toHaveTextContent('1');
  });
  it('marks each question correct, incorrect or skipped', () => {
    show();
    expect(screen.getByText('Correct')).toBeInTheDocument();
    expect(screen.getByText('Incorrect')).toBeInTheDocument();
    expect(screen.getByText('Skipped')).toBeInTheDocument();
  });
  it('offers the mistake notebook only when something was missed', () => {
    show();
    expect(screen.getByRole('link', { name: 'Mistake notebook' })).toHaveAttribute('href', '/notebook');
  });
  it('hides the notebook link on a perfect score', () => {
    show(session({ submitted_at: '2026-12-23T09:30:00', score: 1, total: 1, answered: 1 }, [answered(0, 1, 1)]));
    expect(screen.queryByRole('link', { name: 'Mistake notebook' })).toBeNull();
    expect(screen.getByRole('link', { name: 'Practice again' })).toHaveAttribute('href', '/practice');
  });
  it('expands one question at a time to show explanations for every option', async () => {
    show();
    const rows = screen.getAllByRole('button', { name: /Question/ });
    await userEvent.click(rows[1]);
    expect(rows[1]).toHaveAttribute('aria-expanded', 'true');
    expect(screen.getByText('why a')).toBeInTheDocument();
    await userEvent.click(rows[0]);
    expect(rows[1]).toHaveAttribute('aria-expanded', 'false');
    expect(rows[0]).toHaveAttribute('aria-expanded', 'true');
  });
  it('leads with a plain verdict and the next step', () => {
    show();
    expect(screen.getByRole('heading', { name: 'You got 1 of 3' })).toBeInTheDocument();
    expect(screen.getByText(/1 question was left unanswered/)).toBeInTheDocument();
    expect(screen.getByRole('link', { name: 'Past sessions' })).toHaveAttribute('href', '/history');
  });
  it('celebrates a perfect round', () => {
    show(
      session({ submitted_at: '2026-12-23T09:30:00', score: 2, total: 2, answered: 2 }, [
        answered(0, 1, 1),
        answered(1, 1, 1),
      ]),
    );
    expect(screen.getByRole('heading', { name: 'Perfect round' })).toBeInTheDocument();
  });
  it('truncates long stems in the list', () => {
    const long = 'x'.repeat(120);
    show(session({ submitted_at: '2026-12-23T09:30:00', score: 0, total: 1 }, [question(0, { stem: long })]));
    expect(screen.getByText(/x{90}…/)).toBeInTheDocument();
  });
});
