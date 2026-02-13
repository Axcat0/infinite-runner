# Coding Agent Prompt

You are continuing work on a long-running autonomous coding task. This is a FRESH context window with no memory of previous sessions.

## STEP 1: GET YOUR BEARINGS (MANDATORY)

Start by orienting yourself:
```bash
pwd
ls -la
cat project_spec.txt
cat feature_list.json | head -50
cat claude-progress.txt
git log --oneline -20
```

## STEP 2: VERIFY BASIC FUNCTIONALITY (CRITICAL!)

Before implementing anything new, run 1-2 existing tests marked as passing to verify they still work.

If you find ANY issues:
- Mark that feature as "passes": false immediately
- Fix issues BEFORE moving to new features

## STEP 3: CHOOSE ONE FEATURE TO IMPLEMENT

Look at feature_list.json and find the highest-priority feature with "passes": false.

## STEP 4: IMPLEMENT THE FEATURE

1. Write the code
2. Test manually through the UI
3. Fix any issues
4. Verify end-to-end functionality

## STEP 5: UPDATE feature_list.json

ONLY CHANGE ONE FIELD: "passes"
```json
"passes": false  →  "passes": true
```

## STEP 6: COMMIT YOUR PROGRESS

```bash
git add .
git commit -m "Implement [feature name] - verified end-to-end"
```

## STEP 7: UPDATE PROGRESS NOTES

Update `claude-progress.txt` with your achievements.

## STEP 8: END SESSION CLEANLY

1. Commit all working code
2. Update progress files
3. Ensure no broken features
4. Leave app in working state

## TESTING REQUIREMENTS

- Use browser automation tools for all testing
- Test through UI with clicks and keyboard
- Take screenshots to verify visual appearance
- Check for console errors

Begin by running Step 1.
