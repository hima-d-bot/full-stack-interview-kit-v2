import React, { useState } from 'react';

interface Task {
  id: number;
  title: string;
  status: string;
}

interface Props {
  tasks: Task[];
}

export const TaskTable: React.FC<Props> = ({ tasks }) => {
  const [displayTasks, setDisplayTasks] = useState(tasks);

  const handleSort = () => {
    // BUG #1: Frontend State Mutation
    // Sorting mutates the original 'tasks' prop array in-place
    // because .sort() is destructive and 'tasks' is a reference.
    const sorted = tasks.sort((a, b) => a.title.localeCompare(b.title));
    setDisplayTasks([...sorted]);
  };

  return (
    <table>
      <thead>
        <tr>
          <th onClick={handleSort} style={{ cursor: 'pointer' }}>Title</th>
          <th>Status</th>
        </tr>
      </thead>
      <tbody>
        {displayTasks.map(task => (
          <tr key={task.id}>
            <td>{task.title}</td>
            <td>{task.status}</td>
          </tr>
        ))}
      </tbody>
    </table>
  );
};
