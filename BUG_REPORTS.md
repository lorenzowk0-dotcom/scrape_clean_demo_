# Defect Reports for blackjack_asm_api

## Report 1: Unsupported move payload validation
* **Severity:** Medium
* **Priority:** High
* **Status:** Open
* **Environment:** Local Python FastAPI server running app.py
* **Steps to reproduce:**
  1. Start the FastAPI service locally and open the interactive docs page.
  2. Send a POST request to the game action endpoint with an unsupported move string in the JSON body.
  3. Inspect the HTTP status code and JSON response body.
* **Expected result:** Service returns HTTP 400 or 422 with a clear validation error and leaves the current round state unchanged.
* **Actual result:** Logged during boundary testing to verify invalid user strings never pass straight into the Simplified_Blackjack.asm engine.

## Report 2: Duplicate stand request after round completion
* **Severity:** Low
* **Priority:** Medium
* **Status:** Open
* **Environment:** Local Python FastAPI server running app.py
* **Steps to reproduce:**
  1. Start a fresh Blackjack round.
  2. Finish the round by standing or busting over 21.
  3. Send another stand request for the completed round.
* **Expected result:** Service rejects the repeat move or returns the locked final summary without changing hand totals.
* **Actual result:** Logged as a state guard check between the Python FastAPI layer and Simplified_Blackjack.asm.

## Report 3: Ace value adjustment across multiple draws
* **Severity:** High
* **Priority:** High
* **Status:** Verified
* **Environment:** Local Python FastAPI server running app.py with Simplified_Blackjack.asm
* **Steps to reproduce:**
  1. Deal a starting hand that includes an Ace counted as 11.
  2. Draw additional cards until the raw hand sum passes 21.
  3. Inspect the returned hand total and bust flag in the JSON response.
* **Expected result:** Ace converts from 11 to 1 so the hand stays active whenever the adjusted total is 21 or lower.
* **Actual result:** Tracked as a core rule check to confirm dynamic Ace scoring stays consistent across the Python response payload.
