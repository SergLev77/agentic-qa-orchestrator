# Coverage matrix: template

`<KEY>`: YR-XXXXX
Stand: stand-b
Sources: Jira / specs / MR / test-case system section
Date: YYYY-MM-DD

## 1. Scope
- Included:
- Not included:
- Stand constraints:

## 2. Impact from the code (code)
- MR/branch/SHA:
- Changed layers:
- Contracts/migrations/flags:
- Consumers/regression:

## 3. Matrix

| ID | Layer | AC/Behavior | Technique | Data/State | Expected result | Existing case | New case | Priority | stand-b-ready | Comment |
|---|---|---|---|---|---|---|---|---|---|---|
| COV-001 |  |  |  |  |  |  |  | P0 | Y |  |
| COV-002 |  |  |  |  |  |  |  | P1 | N | needed:  |

## 4. Coverage by dimension
| Dimension | Total | Covered | Blocked | Residual gap |
|---|---:|---:|---:|---|
| AC / requirements |  |  |  |  |
| Changed code |  |  |  |  |
| Data states |  |  |  |  |
| Interfaces |  |  |  |  |
| Negative/failures |  |  |  |  |
| Non-functional |  |  |  |  |
| Regression |  |  |  |  |

## 5. Blocked / cannot be verified on stand-b
| ID | What is needed | Who/where | Impact |
|---|---|---|---|
|  |  |  |  |

## 6. Gate
- [ ] Surface inventory: UI/API/jobs/bus/DB/config/localization/rights
- [ ] All AC in the matrix
- [ ] All changed files/branches/contracts reflected
- [ ] P0/P1 have a case or accepted risk
- [ ] Negatives/boundaries present
- [ ] API/UI state matrix applied where applicable
- [ ] States/rights/integrations accounted for
- [ ] Expected results are independent, source specified
- [ ] stand-b-ready set with a reason
- [ ] No duplicates (or update)
- [ ] Residual gaps listed
