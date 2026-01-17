# Verifier Test Flows

This document defines the prioritized test scenarios for the Verifier Agent.

## Flow Status Legend
- `[ ]` = Pending
- `[x]` = Passed
- `[!]` = Failed (see notes)

---

## Scenario 01: Authentication Flow
**Priority**: Critical

### Steps
1. Navigate to `http://localhost:8081`
2. Verify login screen renders with form fields
3. Use "Auto-Fill" dev button OR enter: `user@app.com` / `user@app.com`
4. Click "Sign In"
5. Verify redirect to Home/Dashboard

### Expected Results
- [ ] Login form visible with email/password fields
- [ ] Dev shortcuts section visible
- [ ] Successful login redirects to dashboard
- [ ] No console errors

---

## Scenario 02: Tab Navigation
**Priority**: High

### Steps
1. From Dashboard, click each tab (Home, Explore, Pets, Timeline, Settings)
2. Verify each tab loads without page refresh
3. Verify active tab indicator updates

### Expected Results
- [ ] All 5 tabs accessible
- [ ] No full page reloads
- [ ] Active state visually indicated

---

## Scenario 03: Logout Flow
**Priority**: High

### Steps
1. Navigate to Settings tab
2. Click "Logout" button
3. Verify redirect to login screen

### Expected Results
- [ ] Logout button visible
- [ ] Successful logout clears auth state
- [ ] Redirect to login screen

---

## Scenario 04: Pet Health Card
**Priority**: Medium

### Steps
1. From Dashboard, observe Health Card section
2. Verify pet information displays (name, breed, age)
3. Switch between pets using avatar carousel

### Expected Results
- [ ] Health Card renders correctly
- [ ] Pet switcher functional
- [ ] "Verified" badge visible if applicable
