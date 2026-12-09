# Testing Checklist

## Automated checks
- [ ] `python -m compileall -q .`
- [ ] Import all core and module packages.
- [ ] Initialize SQLite and verify required tables exist.
- [ ] Create a temporary test account and verify successful and unsuccessful login.
- [ ] Verify quiz score calculation with a known answer set.

## Manual Streamlit checks
- [ ] Horizontal navigation appears and the sidebar is hidden.
- [ ] Home page calls to action navigate to the expected page.
- [ ] Signup rejects invalid email, short password and mismatched confirmation.
- [ ] Login works with a registered account; logout returns to Home.
- [ ] Profile and dashboard show the signed-in user's stats.
- [ ] Translation accepts text and clearly labels demo fallback if Gemini is unavailable.
- [ ] AI Assistant accepts a prompt, retains session chat history and can clear the conversation.
- [ ] Practice quiz requires all answers, calculates the score and saves authenticated attempts.
- [ ] Check layout at desktop and narrow/mobile browser widths.

Compilation and integration checks do not replace manual browser testing. Browser testing and Render deployment are not claimed by this package build.
