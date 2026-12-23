import { render, screen } from '@testing-library/react';
import { describe, expect, it } from 'vitest';
import { Fig, Stimulus } from './Stimulus';

describe('Stimulus', () => {
  it('renders passage, table and figures accessibly', () => {
    render(<Stimulus passage="Read this." extra={{ table: { head: ['Year', 'Count'], rows: [['2025', '10']] }, figs: ['fig:{"s":"triangle","f":1,"n":2}', '?'] }} />);
    expect(screen.getByText('Read this.')).toBeInTheDocument();
    expect(screen.getByRole('columnheader', { name: 'Count' })).toBeInTheDocument();
    expect(screen.getByRole('img', { name: '2 shaded triangle' })).toBeInTheDocument();
    expect(screen.getByText('?')).toBeInTheDocument();
  });
  it('draws a labelled bar chart', () => {
    render(<Stimulus passage={null} extra={{ chart: { type: 'bar', labels: ['A', 'B'], values: [3, 5] } }} />);
    expect(screen.getByRole('img', { name: 'bar chart' })).toBeInTheDocument();
  });
  it('falls back to text for a malformed figure', () => {
    render(<Fig spec="fig:{broken" />);
    expect(screen.getByText('fig:{broken')).toBeInTheDocument();
  });
});
