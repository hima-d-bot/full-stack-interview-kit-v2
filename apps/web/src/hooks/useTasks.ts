import { useState, useEffect } from 'react';
import { fetchTasks } from '../api/client';

export const useTasks = (skip: number, limit: number, search: string) => {
  const [tasks, setTasks] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const load = async () => {
      setLoading(true);
      const data = await fetchTasks(skip, limit);
      // BUG #2: Missing/wrong useEffect dependencies
      // This effect should re-run when 'search' changes, but 'search' is missing from deps.
      // Also, it doesn't actually use 'search' in the API call yet.
      setTasks(data.items || []);
      setLoading(false);
    };
    load();
  }, [skip, limit]); // Missing 'search'

  return { tasks, loading };
};
