import { render, screen, fireEvent } from '@testing-library/react';
import { TaskTable } from '../ui/components/TaskTable';
import { expect, it, describe } from 'vitest';
import React from 'react';

describe('TaskTable', () => {
  it('should preserve original task order after sorting', () => {
    const originalTasks = [
      { id: 1, title: 'Z Task', status: 'open' },
      { id: 2, title: 'A Task', status: 'open' },
      { id: 3, title: 'M Task', status: 'open' }
    ];
    
    // Create a copy to verify mutation
    const tasksCopy = [...originalTasks];
    
    render(<TaskTable tasks={tasksCopy} />);
    
    // Click sort by title
    fireEvent.click(screen.getByText('Title'));
    
    // Original array should be unchanged (This will fail due to BUG #1)
    expect(tasksCopy[0].title).toBe('Z Task');
    expect(tasksCopy[1].title).toBe('A Task');
    expect(tasksCopy[2].title).toBe('M Task');
  });
});
