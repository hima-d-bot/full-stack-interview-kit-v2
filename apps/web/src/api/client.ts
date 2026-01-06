const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000';

export const fetchTasks = async (skip = 0, limit = 10) => {
  const response = await fetch(`${API_URL}/tasks?skip=${skip}&limit=${limit}`);
  const data = await response.json();
  
  // BUG #5: Field name mismatch
  // Backend returns 'items', but frontend code below (and in components) 
  // might expect 'tasks' or vice versa. 
  // Here we'll simulate a mismatch where we expect 'data.items' but 
  // because of BUG #6, the backend returned 'items' at the top level.
  // The candidate needs to fix either the backend or this client.
  return data; 
};
