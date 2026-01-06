# Interviewer Guide: Full-Stack Engineering Challenge

## 1. Bug Ledger (10 Bugs)

| # | Category | File | Description | Root Cause |
|---|----------|------|-------------|------------|
| 1 | Frontend State | `TaskTable.tsx` | Sorting mutates original array | Using `.sort()` on prop reference |
| 2 | Frontend State | `useTasks.ts` | Search doesn't trigger reload | Missing `search` in `useEffect` deps |
| 3 | Backend Query | `tasks.py` | Pagination returns wrong items | `skip` and `limit` params swapped |
| 4 | Backend Query | `tasks_repo.py` | Unstable pagination | Missing deterministic tie-breaker in SQL |
| 5 | Integration | `client.ts` | Data not showing in UI | Field name mismatch (items vs tasks) |
| 6 | Integration | `tasks.py` | API response shape mismatch | Missing `data` envelope in response |
| 7 | Performance | `suggest_service.py` | Slow suggestions | O(n^2) nested loop implementation |
| 8 | Performance | `stats_service.py` | High CPU usage | Repeated `.lower()` calls in loop |
| 9 | Refactoring | `TasksPage.tsx` | Duplicated fetch logic | Lack of abstraction for API calls |
| 10 | Refactoring | Multiple | Inconsistent error handling | No centralized error boundary or handler |

## 2. Evaluation Rubric

### Technical Skills (1-5)
- **Debugging:** Systematic approach to finding root causes.
- **Code Quality:** Clean, readable, and idiomatic fixes.
- **Testing:** Uses tests to verify fixes and prevent regressions.

### Communication (1-5)
- **Clarity:** Explains technical concepts clearly.
- **Reasoning:** Justifies decisions with sound logic.

## 3. Live Interview Playbook
1. **Introduction (5 min):** Set the stage and expectations.
2. **Bug Hunting (40 min):** Observe the candidate's debugging process.
3. **Feature Request (10 min):** Ask for a small change (e.g., "Add a status filter").
4. **Wrap-up (5 min):** Q&A and next steps.

## 4. Troubleshooting
If services fail to start, try:
```bash
docker compose down -v
docker compose up --build
```
