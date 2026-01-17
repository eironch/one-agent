I will list the files in the project root to see if I can find the `design.md` and `srs.md` files mentioned in the prompt.
I will read `app/src/screens/HomeScreen.tsx` to confirm if the `navigation` variable is missing or if I overlooked its definition.
I have completed the architectural and security audit of the **Animo Alert** system. While the implementation has a solid foundation, several "holes" exist—ranging from critical runtime crashes to security oversights—that must be addressed before the system is considered production-ready.

# Audit Report: Animo Alert

**Auditor:** Master System Architect & Security Auditor  
**Date:** January 9, 2026

---

## 1. Security Vulnerabilities 🚨

### [HIGH] Unauthenticated Storage Access
*   **File:** `server/src/routes/storage.routes.js` (Line 9)
*   **Finding:** The `/upload-url` endpoint is missing the `authenticate` middleware. 
*   **Impact:** Any external actor can generate signed URLs to upload arbitrary files to the R2 bucket, potentially leading to storage exhaustion or hosting of malicious content.
*   **Recommendation:** Apply `authenticate` middleware to the route.

### [MEDIUM] Hardcoded JWT Expiry & Secret Sensitivity
*   **File:** `server/src/middleware/auth.js` (Line 38)
*   **Finding:** The default expiry is set to `7d`. While convenient, the system lacks a refresh token mechanism. 
*   **Impact:** If an access token is compromised, the attacker has a week-long window of access.
*   **Recommendation:** Implement short-lived access tokens with a secure refresh token rotation strategy.

---

## 2. Code Quality & Critical Bugs 🐛

### [BLOCKER] ReferenceError in HomeScreen
*   **File:** `app/src/screens/HomeScreen.tsx` (Line 66)
*   **Finding:** The `onAddPet` callback attempts to call `navigation.navigate('CreatePet')`, but `navigation` is neither destructured from props nor initialized via `useNavigation()`.
*   **Impact:** The app will crash immediately when a user attempts to add a pet from the Home screen.
*   **Recommendation:** Add `const navigation = useNavigation();` inside the component.

### [CRITICAL] Data Key Mismatch (Missing Avatars)
*   **File:** `app/src/screens/PetsScreen.tsx` (Line 67) and `app/src/components/mobile/PetAvatarCarousel.tsx`
*   **Finding:** The UI code looks for `pet.imageUrl`, but the `Pet` interface and the backend response use the key `avatar`.
*   **Impact:** Pet photos will never appear in the "My Pets" list or the Home screen carousel, degrading the UX.
*   **Recommendation:** Update UI components to use `pet.avatar`.

### [HIGH] MainTabParamList Type Mismatch
*   **File:** `app/src/navigation/types.ts` (Line 14) vs `app/src/navigation/TabNavigator.tsx`
*   **Finding:** `Settings` is defined as a screen in the `TabNavigator` but is missing from the `MainTabParamList`.
*   **Impact:** TypeScript compilation errors and potential navigation failures when trying to access the Settings tab programmatically.
*   **Recommendation:** Add `Settings: undefined;` to `MainTabParamList`.

### [HIGH] API Port Mismatch
*   **File:** `app/src/lib/api.ts` (Line 6)
*   **Finding:** The `BASE_URL` fallback is set to port `5000`, but the backend server defaults to port `3001` (`server/src/index.js`).
*   **Impact:** Local development will fail to connect to the backend by default.
*   **Recommendation:** Align the default ports or move to a unified `.env` configuration.

---

## 3. Architecture Weaknesses 🏗️

### [CRITICAL] Non-Persistent Auth State
*   **File:** `app/src/store/authStore.ts`
*   **Finding:** The Zustand store does not use `persist` middleware.
*   **Impact:** Users are effectively logged out every time the app is reloaded/closed, as the in-memory state is wiped, even if a token exists in `SecureStore`.
*   **Recommendation:** Use `zustand/middleware` `persist` and implement a robust hydration check.

### [MEDIUM] Vaccination Status Logic Fragility
*   **File:** `app/src/components/mobile/VaccinationListItem.tsx` (Line 14)
*   **Finding:** The component uses the `status` prop to index `statusConfig`. If the backend returns its raw `status` ("active") instead of the virtual `displayStatus` ("upToDate"), the app will crash.
*   **Impact:** High risk of runtime `TypeError` on Pet Profile and Timeline screens.
*   **Recommendation:** Ensure the frontend always maps backend statuses to the expected UI enum values.

---

## 4. Requirement Gaps 📋

### [MEDIUM] Push Notification Placeholders
*   **File:** `server/src/services/notification.service.js` (Line 28)
*   **Finding:** FCM (Firebase Cloud Messaging) integration is only a `console.log` placeholder.
*   **Impact:** Feature FR-07 (Reminders) is not actually functional for mobile users.
*   **Recommendation:** Implement the `expo-server-sdk` or a similar library to dispatch real push notifications.

---

## Task Checklist for Antigravity

- [ ] **Fix:** Define `navigation` in `HomeScreen.tsx` using `useNavigation`.
- [ ] **Fix:** Update `MainTabParamList` to include the `Settings` screen.
- [ ] **Fix:** Change `pet.imageUrl` to `pet.avatar` in `PetsScreen.tsx` and `PetAvatarCarousel`.
- [ ] **Security:** Add `authenticate` middleware to the `storage/upload-url` route in the backend.
- [ ] **Architecture:** Add `persist` middleware to `useAuthStore` for session persistence.
- [ ] **Bugfix:** Standardize `BASE_URL` port to `3001` in `api.ts`.
- [ ] **UI:** Update `PetProfileScreen.tsx` to use `contentFit` instead of `resizeMode` for `expo-image`.
- [ ] **Code Quality:** Synchronize `Pet` interface in `usePets.ts` with Mongoose schema (add `location`, `gender`, etc.).
- [ ] **Requirement:** Implement actual FCM push notifications in `notification.service.js`.
